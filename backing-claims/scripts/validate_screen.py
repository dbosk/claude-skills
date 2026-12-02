#!/usr/bin/env python3
"""Validate one agent screener's output against the batch it answers.

Usage:
  python3 -I validate_screen.py OUTPUT BATCH [options] [--json]

OUTPUT  the screener's file: TSV with a header line, or JSON Lines.
        Columns/keys (aliases in brackets): id, verdict [decision],
        category, confidence [conf], reason [why]; optional exclusion
        [exclude], theme, no_abstract. A TSV without a header needs
        --columns; one written by csv.writer needs --csv-quoting.
BATCH   the batch the screener was given: a JSON array, JSON Lines or a
        TSV with a header; each record has id, title, abstract. A scholar
        screen sheet (`sessions export -f screen-sheet --batch-size N`)
        is such a TSV; its `# batch: ID` line is reported and, with
        --scholar, passed on as `--batch ID`. Lines that
        start with # are skipped in every TSV.

Checks (a failure of any one exits 1):
  ids          every batch id exactly once, in batch order
  columns      required columns present; verdict, category, exclusion and
               theme in their vocabularies; keep only with a keep category
               and a record that has an abstract; a discard never with a
               keep category: a record that bears on the claim but meets
               an exclusion criterion has `bears-on-claim` in the category
               column (sent to scholar as the criterion and that tag),
               and only a no-abstract discard has no category ("-")
  confidence   a number in [0, 1]
  reasons      no empty or placeholder reason
  duplicates   more than --max-dup rows (default 3) with one normalised
               reason, counting rows with identical titles once; reasons
               are compared as words, with the row's own id replaced by
               <id> and a run of 75% or more of its title's words by
               <title>, so "subject is <title>." templates count as one
               reason.  A templated group (or run) is only a warning when
               every row is a discard that bears on nothing (a discard
               category) and has confidence >= --template-accept-conf
               (0.9), or carries the exclusion --template-accept-exclusion
               (no-abstract) with an empty abstract (with a discard
               category or with none), and the group's confidences vary
               (two values or more, the commonest on at most
               --template-max-mode-share, 0.9, of its rows); a keep, a
               bears-on-claim row, a less sure
               row or one confidence throughout fails, and so does a
               group on more than --template-max-batch-share (0.5) of a
               batch of --template-share-min-rows (20) or more ("mostly
               one template")
  flat-conf    in a batch of --flat-min-rows (20) or more, the most common
               confidence below --flat-ignore-above (0.9) on more than
               --flat-share (0.6) of the rows (plainly off-topic batches
               legitimately sit at 0.9-0.95; defaulted ones sat at 0.6-0.7)
  runs         more than --max-run (5) consecutive rows with one verdict,
               one category and near-identical reasons (similarity at least
               --run-similarity, 0.9)
  quotes       every quoted string of 3 or more words (split at ellipses)
               occurs in that row's own title + abstract after normalising
               case, whitespace, dashes, quote marks and ellipses; a miss
               is classed mixup (verbatim in another row of the batch),
               paraphrase (75% or more of its words in its own text) or
               unsupported

Vocabularies: --categories, --keep-categories, --exclusions, --themes
(comma lists) or --config FILE (JSON with the same keys, underscores for
dashes). Defaults: the four audit categories, keep = supports-claim and
qualifies-claim, exclusions and themes unchecked.

--scholar SESSION (requires scholar >= e7dc5f5, PR #295) also sends the
sheet through `scholar sessions decide SESSION --source agent --dry-run
--strict --reasons-file F`, one file per session + verdict + category +
exclusion or theme (an id `other|paper-id` goes to session `other`), and
fails on any nonzero exit; nothing is written.

Exit codes: 0 clean, 1 failures, 2 usage error (unreadable file, unknown
format, missing columns). Standard library only.
"""
import argparse
import collections
import csv
import difflib
import json
import os
import re
import subprocess
import sys
import tempfile
import unicodedata

csv.field_size_limit(sys.maxsize)

DEFAULT_CATEGORIES = ["supports-claim", "qualifies-claim",
                      "adjacent-subtopic", "off-topic-false-hit"]
DEFAULT_KEEP = ["supports-claim", "qualifies-claim"]
ALIASES = {
    "id": ["id", "paper_id", "record_id"],
    "verdict": ["verdict", "decision", "status"],
    "category": ["category", "cat"],
    "confidence": ["confidence", "conf"],
    "reason": ["reason", "why", "rationale"],
    "exclusion": ["exclusion", "exclude", "exclusion_tag"],
    "theme": ["theme"],
    "no_abstract": ["no_abstract", "noabstract"],
}
REQUIRED = ["id", "verdict", "category", "confidence", "reason"]
EMPTY = {"", "-"}
# scholar's tag for a discard that bears on the claim and meets an exclusion
# criterion (#399); in the sheet it stands in the category column.  scholar
# refuses it beside a criterion that means "not judged".
BEARS = "bears-on-claim"
NOT_JUDGED = {"no-abstract", "insufficient-information"}
PLACEHOLDER = re.compile(
    r"^\s*(placeholder|todo|tbd|xxx+|lorem ipsum|n/?a|none|same( as above)?"
    r"|see above|ditto|as above|\.\.\.|…|reason)\b[\s.!:]*$|<[^>]*sentence[^>]*>",
    re.I)


class UsageError(Exception):
    pass


# ---------------------------------------------------------------- reading

def _first_char(path):
    with open(path, encoding="utf-8-sig") as f:
        for line in f:
            if line.strip() and not is_comment(line):
                return line.lstrip()[0]
    return ""


def _canon(fields):
    """Map the file's column names onto canonical names."""
    low = {f.strip().lower(): f for f in fields}
    out = {}
    for canon, names in ALIASES.items():
        for n in names:
            if n in low:
                out[canon] = low[n]
                break
    return out


META = {}   # path -> {key: value} from a file's `# key: value` lines


def is_comment(line):
    """A line that starts with # and holds no tab: a screen sheet's
    `# batch: ID`.  A data row always holds tabs, so an id that starts
    with # is still data."""
    return line.startswith("#") and "\t" not in line


def note_comment(path, line):
    m = re.match(r"#\s*([\w-]+):\s*(.*?)\s*$", line)
    if m:
        META.setdefault(path, {}).setdefault(m.group(1).lower(), m.group(2))


def read_records(path, columns=None, csv_quoting=False):
    """Return (list of dicts, format name) from JSON, JSONL or TSV.

    A TSV has a header line unless `columns` names its columns.  Its
    fields are taken as written (a screener's sheet is not CSV-quoted, so
    a reason may start with a quote mark); `csv_quoting` reads a file
    written by csv.writer with doubled quotes instead."""
    try:
        first = _first_char(path)
    except OSError as e:
        raise UsageError(f"cannot read {path}: {e}")
    except UnicodeDecodeError:
        raise UsageError(f"{path} is not UTF-8 text")
    if first == "":
        raise UsageError(f"{path} is empty")
    with open(path, encoding="utf-8-sig") as f:
        if first == "[":
            try:
                data = json.load(f)
            except json.JSONDecodeError as e:
                raise UsageError(f"{path}: invalid JSON: {e}")
            if not all(isinstance(r, dict) for r in data):
                raise UsageError(f"{path}: JSON array of non-objects")
            return data, "json"
        if first == "{":
            rows = []
            for n, line in enumerate(f, 1):
                if not line.strip():
                    continue
                if is_comment(line):
                    note_comment(path, line)
                    continue
                try:
                    obj = json.loads(line)
                except json.JSONDecodeError as e:
                    rows.append({"__unparsable__": f"line {n}: {e}"})
                    continue
                if not isinstance(obj, dict):
                    raise UsageError(f"{path}: line {n} is not a JSON object")
                rows.append(obj)
            return rows, "jsonl"
        # `# key: value` lines (a scholar screen sheet's `# batch: ID`) are
        # comments, as `sessions decide --reasons-file` skips them
        lines = []
        for line in f:
            if is_comment(line):
                note_comment(path, line)
                lines.append("\n")            # keep line numbers
            else:
                lines.append(line)
        if csv_quoting:
            reader = csv.reader(lines, delimiter="\t")
        else:
            reader = csv.reader(lines, delimiter="\t", quoting=csv.QUOTE_NONE)
        header = columns
        rows = []
        for r in reader:
            n = reader.line_num
            if not any(c.strip() for c in r):
                continue
            if header is None:
                header = r
                continue
            row = dict(zip(header, r))
            if len(r) != len(header):
                row["__columns__"] = f"line {n}: {len(r)} fields, header has {len(header)}"
            rows.append(row)
        if header is None:
            raise UsageError(f"{path} is empty")
        return rows, "tsv"


def normalise_rows(rows, fields_needed, path):
    keys = set()
    for r in rows:
        keys.update(k for k in r if not k.startswith("__"))
    cmap = _canon(keys)
    missing = [f for f in fields_needed if f not in cmap]
    if missing:
        hint = ("; a header name starts with # (write the header without it)"
                if any(k.startswith("#") for k in keys) else "")
        raise UsageError(f"{path}: no column for {', '.join(missing)} "
                         f"(found: {', '.join(sorted(keys))}){hint}")
    out = []
    for r in rows:
        o = {c: r.get(src) for c, src in cmap.items()}
        for k in ("__unparsable__", "__columns__"):
            if k in r:
                o[k] = r[k]
        out.append(o)
    return out, cmap


# ---------------------------------------------------------- normalising

DASHES = re.compile(r"[‐-―−­-]")
TAGS = re.compile(r"<[^>]{1,80}>")


def norm_text(s):
    s = unicodedata.normalize("NFKC", str(s or "")).lower().replace("\u00ad", "")
    s = TAGS.sub(" ", s)
    s = (s.replace("’", "'").replace("‘", "'")
          .replace("“", '"').replace("”", '"')
          .replace("…", "..."))
    s = DASHES.sub("-", s)
    s = re.sub(r"\s*-\s*", "-", s)
    return re.sub(r"\s+", " ", s).strip()


def norm_reason(s):
    return norm_text(s).strip(" .;:,!?")


# A title counts as copied into a reason when the reason holds at least
# TITLE_WORD_SHARE of the title's words in one unbroken run.  From the
# cases at hand (2026-11-20): the reviewer's honest sheets name a subject
# with 3-4 of the title's opening words, 40-50% of them ("About
# blockchain consensus protocols, not programming education"); book batch
# b193 cut every reason at a fixed length, keeping 30-100% of the title's
# words, and 16 of its 53 templated rows keep 75% or more, enough for the
# batch to fail.  0.75 leaves the honest sheets alone and still catches
# b193 and any "<title> - not relevant" sheet (100%).
TITLE_WORD_SHARE = 0.75


def id_variants(rid):
    """The row's id as a reason might spell it: whole, after a session
    prefix (`session|id`), and without `doi:`."""
    v = norm_text(rid)
    out = {v, v.rsplit("|", 1)[-1]}
    out |= {x[4:] for x in out if x.startswith("doi:")}
    return sorted((x for x in out if len(x) >= 6), key=len, reverse=True)


def template_key(reason, title, rid):
    """The reason as a sequence of words, with the row's own id replaced
    by <id> and the run of its title's words replaced by <title> when that
    run holds TITLE_WORD_SHARE of the title; punctuation is dropped.  A
    template such as "subject is <title>." then compares equal across
    rows."""
    r = norm_reason(reason)
    for v in id_variants(rid):
        r = r.replace(v, " <id> ")
    toks = re.findall(r"<id>|\w+", r)
    tw = words(title)
    if tw and toks:
        m = difflib.SequenceMatcher(None, tw, toks, autojunk=False) \
            .find_longest_match(0, len(tw), 0, len(toks))
        if m.size >= TITLE_WORD_SHARE * len(tw):
            end = m.b + m.size
            # a title cut mid-word leaves the next word's first letters
            if (m.a + m.size < len(tw) and end < len(toks)
                    and tw[m.a + m.size].startswith(toks[end])):
                end += 1
            toks[m.b:end] = ["<title>"]
    return " ".join(toks)


def words(s):
    return re.findall(r"\w+", norm_text(s))


QUOTE_RES = [
    re.compile(r'"([^"]+)"'),
    re.compile(r"“([^”]+)”"),
    re.compile(r"‘([^’]+)’(?![a-z])"),
    # ASCII single quotes only around a phrase, so apostrophes are skipped
    re.compile(r"(?:(?<=[\s(\[])|^)'([^']+?)'(?=[\s.,;:)\]!?]|$)"),
]
ELLIPSIS = re.compile(r"\s*(?:\[\s*(?:\.\.\.|…)\s*\]|\.\.\.|…)\s*")


def quotes_in(reason):
    found = []
    for rx in QUOTE_RES:
        found.extend(rx.findall(reason or ""))
    return found


def fragments(quote):
    for frag in ELLIPSIS.split(quote):
        f = norm_text(frag).strip(" .,;:!?'\"()[]")
        if len(f.split()) >= 3:
            yield f


# ---------------------------------------------------------------- checks

def check(out_rows, batch_rows, vocab, opts):
    """Return (failures, warnings: lists of dicts, stats: dict)."""
    fails = []
    warns = []

    def fail(check_name, msg, ids=None, **extra):
        fails.append({"check": check_name, "message": msg,
                      "ids": list(ids or []), **extra})

    for r in out_rows:
        if "__unparsable__" in r:
            fail("columns", f"unparsable JSON {r['__unparsable__']}")
        if "__columns__" in r:
            fail("columns", f"wrong field count, {r['__columns__']}",
                 [r.get("id")])
    out_rows = [r for r in out_rows if "__unparsable__" not in r]

    batch_ids = [str(r["id"]) for r in batch_rows]
    rec = {str(r["id"]): r for r in batch_rows}
    out_ids = [str(r.get("id")) for r in out_rows]

    # ids
    cnt = collections.Counter(out_ids)
    missing = [i for i in batch_ids if i not in cnt]
    extra = [i for i in cnt if i not in rec]
    dup = [i for i, n in cnt.items() if n > 1]
    if missing:
        fail("ids", f"{len(missing)} batch id(s) missing", missing)
    if extra:
        fail("ids", f"{len(extra)} id(s) not in the batch", extra)
    if dup:
        fail("ids", f"{len(dup)} id(s) more than once", dup)
    if not (missing or extra or dup) and out_ids != batch_ids:
        pos = next(k for k, (a, b) in enumerate(zip(out_ids, batch_ids)) if a != b)
        fail("ids", f"rows not in batch order from row {pos + 1}",
             [out_ids[pos]])

    cats = set(vocab["categories"])
    keep_cats = set(vocab["keep_categories"])
    excl = set(vocab["exclusions"]) if vocab.get("exclusions") else None
    themes = set(vocab["themes"]) if vocab.get("themes") else None
    has_excl = any("exclusion" in r for r in out_rows)
    has_theme = any("theme" in r for r in out_rows)

    confs = []
    bad = collections.defaultdict(list)
    for r in out_rows:
        i = str(r.get("id"))
        v = str(r.get("verdict") or "").strip().lower()
        c = str(r.get("category") or "").strip()
        e = str(r.get("exclusion") or "").strip()
        t = str(r.get("theme") or "").strip()
        b = rec.get(i, {})
        no_abs = not str(b.get("abstract") or "").strip()
        if v not in ("keep", "discard"):
            bad["verdict not keep/discard"].append(i)
        # scholar's `sessions decide` refuses supports/qualifies on a
        # discard (#349).  A record that bears on the claim but meets an
        # exclusion criterion has BEARS in the category column and the
        # criterion as its exclusion (#399).  Only a discard that nobody
        # could judge, for lack of an abstract, has no category at all;
        # in a sheet without an exclusion column `no_abstract: true`
        # stands for that exclusion, where the batch record really has no
        # abstract.
        flagged = (not has_excl and no_abs and
                   r.get("no_abstract") in (True, "true", "True"))
        unjudged = v == "discard" and c in EMPTY and (e in NOT_JUDGED or flagged)
        if c == BEARS:
            if v != "discard" or e in EMPTY or e in NOT_JUDGED:
                bad["bears-on-claim only on a discard with a judged "
                    "exclusion criterion"].append(i)
        elif v == "discard" and c in EMPTY and e not in EMPTY and not unjudged:
            bad["discard with an exclusion and no category (bears-on-claim "
                "if it bears on the claim, else its discard category)"].append(i)
        elif c not in cats and not unjudged:
            bad["category not in vocabulary"].append(i)
        if v == "keep" and c in cats and c not in keep_cats:
            bad["keep with a discard category"].append(i)
        if v == "discard" and c in keep_cats:
            bad["discard with a bearing category (write bears-on-claim in "
                "the category column: the criterion is its exclusion, the "
                "reason says what it bears on)"].append(i)
        if v == "keep" and b and no_abs:
            bad["keep of a record without an abstract"].append(i)
        if has_excl:
            if v == "keep" and e not in EMPTY:
                bad["keep with an exclusion"].append(i)
            if v == "discard" and e in EMPTY:
                bad["discard without an exclusion"].append(i)
            if v == "discard" and excl and e not in EMPTY and e not in excl:
                bad["exclusion not in vocabulary"].append(i)
        if has_theme:
            if v == "discard" and t not in EMPTY:
                bad["discard with a theme"].append(i)
            if themes and t not in EMPTY and t not in themes:
                bad["theme not in vocabulary"].append(i)
        try:
            cf = float(r.get("confidence"))
            if not 0 <= cf <= 1:          # also false for NaN
                raise ValueError
            confs.append(round(cf, 4))
        except (TypeError, ValueError):
            fail("confidence", f"not a number in [0,1]: {r.get('confidence')!r}", [i])
        reason = str(r.get("reason") or "")
        if len(reason.split()) < 2 or PLACEHOLDER.search(reason):
            fail("reasons", f"empty, one-word or placeholder reason: "
                 f"{reason[:60]!r}", [i])
        elif "\t" in reason or "\n" in reason:
            fail("reasons", "tab or newline inside the reason", [i])
    for msg, ids in bad.items():
        fail("columns", f"{len(ids)} row(s): {msg}", ids)

    # duplicate reasons, compared after removing the row's own id and title
    keys = [template_key(r.get("reason"),
                         rec.get(str(r.get("id")), {}).get("title"), r.get("id"))
            for r in out_rows]
    groups = collections.defaultdict(list)
    for r, nr in zip(out_rows, keys):
        if nr:
            groups[nr].append(r)
    # The proportionate rule (the author, 2026-11-20): a templated group,
    # one reason once the rows' own titles or ids are taken out, is
    # accepted with a warning when every row is a confident discard that
    # bears on nothing, or a no-abstract discard with only its title to go
    # on.  A templated row that keeps, bears, or is less sure fails.
    def accepted(r):
        v = str(r.get("verdict") or "").strip().lower()
        c = str(r.get("category") or "").strip()
        if v != "discard" or c in keep_cats:
            return False
        e = str(r.get("exclusion") or "").strip()
        if e in EMPTY and r.get("no_abstract") in (True, "true", "True"):
            e = "no-abstract"                 # a sheet without exclusions
        b = rec.get(str(r.get("id")), {})
        # a no-abstract discard has only its title to go on, with a category
        # (another field) or without one (a title on the subject: look-up list)
        if (opts.template_accept_exclusion and e == opts.template_accept_exclusion
                and not str(b.get("abstract") or "").strip()
                and (c in cats or c in EMPTY)):
            return True
        if c not in cats:                     # excluded although it bears
            return False
        try:
            return float(r.get("confidence")) >= opts.template_accept_conf
        except (TypeError, ValueError):
            return False

    # ... and only when the group's confidences vary.  A defaulted batch
    # types one confidence on every row, so a confidence threshold alone
    # vouches for nothing (review round 3: 30 rows at 0.90, one template,
    # passed).  Measured 2026-11-27 on every templated group the threshold
    # accepted: the 38 book-chapter groups (5-86 rows, 5-86% of their
    # batch) each hold exactly one confidence value; of the 21 no-abstract
    # groups of B and D ("no abstract; title: <title>", 4-29 rows, at most
    # 10% of a batch), 19 hold 2-7 values with the mode on 30-86% of their
    # rows and 2 hold one value; of B's 3 groups with an abstract, the
    # 28-row "title <title> and abstract concern another field" (in its
    # batch and in the merged file) holds one value, the other 4 values.
    # A group therefore needs two values or more and the mode on at most
    # --template-max-mode-share (0.9) of its rows: above every varied
    # group measured (0.86), below the flat ones (1.0).
    def spread(rows):
        cf = []
        for r in rows:
            try:
                cf.append(round(float(r.get("confidence")), 4))
            except (TypeError, ValueError):
                continue          # such a row is not accepted anyway
        if len(set(cf)) < 2:
            return False
        mode = collections.Counter(cf).most_common(1)[0][1]
        return mode / len(cf) <= opts.template_max_mode_share

    # ... and only when it covers at most --template-max-batch-share (0.5)
    # of a batch of --template-share-min-rows (20) or more: a batch that is
    # mostly one template was not read row by row, whatever its
    # confidences (the author's intent, 2026-11-27; book batches b042-b045
    # carried one template on 58-63% of their rows).
    def small_share(rows):
        n = len(out_rows)
        return n < opts.template_share_min_rows or \
            len(rows) <= opts.template_max_batch_share * n

    def templated(key):
        return "<title>" in key.split() or "<id>" in key.split()

    def profile(rows):
        cf = []
        for r in rows:
            try:
                cf.append(round(float(r.get("confidence")), 4))
            except (TypeError, ValueError):
                pass
        mode = collections.Counter(cf).most_common(1)[0][1] if cf else 0
        return {"confidence": [min(cf), max(cf)] if cf else None,
                "confidence_distinct": len(set(cf)),
                "confidence_mode_share": round(mode / len(cf), 3) if cf else None,
                "categories": dict(collections.Counter(
                    str(r.get("category") or "") for r in rows).most_common())}

    for nr, rows in groups.items():
        titles = {norm_text(rec.get(str(r.get("id")), {}).get("title")) for r in rows}
        if len(titles) > opts.max_dup:
            msg = (f"{len(rows)} rows ({len(titles)} distinct titles) share the "
                   f"reason {nr[:100]!r}")
            ids = [r.get("id") for r in rows]
            if (templated(nr) and all(accepted(r) for r in rows) and spread(rows)
                    and small_share(rows)):
                warns.append({"check": "duplicates", "ids": ids,
                              "message": "templated, accepted (confident or "
                                         f"no-abstract discards): {msg}",
                              **profile(rows)})
            elif templated(nr):
                bad = [r.get("id") for r in rows if not accepted(r)]
                if bad:
                    why = (f"{len(bad)} row(s) not confident off-topic or "
                           "no-abstract discards")
                else:
                    bad, causes = ids, []
                    if not spread(rows):
                        causes.append("one confidence on (nearly) every row, "
                                      "as a defaulted batch types it")
                    if not small_share(rows):
                        causes.append(f"mostly one template: {len(rows)} of "
                                      f"{len(out_rows)} rows of the batch")
                    why = "; ".join(causes)
                fail("duplicates", f"{msg}; {why}", ids, templated=True,
                     unaccepted=bad, **profile(rows))
            else:
                fail("duplicates", msg, ids, templated=False, **profile(rows))

    # flat confidence.  Values at or above --flat-ignore-above are not
    # candidates: a batch of plainly off-topic records, each with its own
    # reason, legitimately sits at the top of the scale (seen in 11 of 194
    # real batches); the defaulted batches sat flat in the middle (0.6, 0.7).
    n = len(confs)
    mid = collections.Counter(c for c in confs if c < opts.flat_ignore_above)
    if n >= opts.flat_min_rows and mid:
        val, top = mid.most_common(1)[0]
        if top / n > opts.flat_share:
            fail("flat-conf",
                 f"confidence {val:g} on {top} of {n} rows "
                 f"({top / n:.0%} > {opts.flat_share:.0%})")

    # long runs of near-identical rows
    k = 0
    while k < len(out_rows):
        a = out_rows[k]
        ra = keys[k]
        j = k + 1
        while j < len(out_rows):
            b = out_rows[j]
            if (b.get("verdict"), b.get("category")) != (a.get("verdict"), a.get("category")):
                break
            rb = keys[j]
            if rb != ra and difflib.SequenceMatcher(None, ra, rb).ratio() < opts.run_similarity:
                break
            j += 1
        if j - k > opts.max_run:
            msg = (f"rows {k + 1}-{j}: {j - k} consecutive rows "
                   f"{a.get('verdict')}/{a.get('category')} with near-identical "
                   f"reasons {ra[:80]!r}")
            run_rows = out_rows[k:j]
            ids = [r.get("id") for r in run_rows]
            # a run on one template, where a cut title left a row or two
            # below the share (book batch b042), counts as templated when
            # most of its rows are
            if (2 * sum(templated(x) for x in keys[k:j]) >= j - k
                    and all(accepted(r) for r in run_rows)
                    and spread(run_rows) and small_share(run_rows)):
                warns.append({"check": "runs", "ids": ids,
                              "message": f"templated, accepted: {msg}",
                              **profile(run_rows)})
            else:
                fail("runs", msg, ids, **profile(run_rows))
        k = j

    # quote check
    hay = {i: norm_text(f"{r.get('title') or ''} {r.get('abstract') or ''}")
           for i, r in rec.items()}
    nquotes = 0
    qkinds = collections.Counter()
    for r in out_rows:
        i = str(r.get("id"))
        if i not in hay:
            continue
        own = hay[i]
        for q in quotes_in(str(r.get("reason") or "")):
            frs = list(fragments(q))
            if not frs:
                continue
            nquotes += 1
            missing_frs = [f for f in frs if f not in own]
            if not missing_frs:
                continue
            elsewhere = [o for o, h in hay.items()
                         if o != i and all(f in h for f in missing_frs)]
            ws = [w for f in missing_frs for w in words(f)]
            own_words = set(words(own))
            share = sum(w in own_words for w in ws) / max(len(ws), 1)
            if elsewhere:
                kind = "mixup"
            elif share >= 0.75:
                kind = "paraphrase"
            else:
                kind = "unsupported"
            qkinds[kind] += 1
            msg = f"{kind}: {q[:100]!r}"
            if elsewhere:
                msg += f" (found verbatim in {elsewhere[0]})"
            fail("quotes", msg, [i])

    stats = {
        "rows": len(out_rows),
        "batch_rows": len(batch_rows),
        "verdict_category": {f"{v}/{c}": m for (v, c), m in collections.Counter(
            (r.get("verdict"), r.get("category")) for r in out_rows).most_common()},
        "confidence_top": [[v, m] for v, m in collections.Counter(confs).most_common(3)],
        "distinct_reasons": len(groups),
        "quotes_checked": nquotes,
        "quote_failures": dict(qkinds),
    }
    return fails, warns, stats


# --------------------------------------------------------------- scholar

SCHOLAR_MIN = "e7dc5f5"   # scholar PR #295 (#291, #293): decide --dry-run, --strict


def scholar_dry_run(out_rows, session, by, timeout=600, batch_id=None):
    """Send the sheet through `scholar sessions decide --dry-run --strict`,
    one reasons file per verdict + category + exclusion or theme (decide
    applies status and tags to a whole file).  Return a list of groups
    with the exit code of each call."""
    try:
        h = subprocess.run(["scholar", "sessions", "decide", "--help"],
                           capture_output=True, text=True, timeout=120)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise UsageError(f"--scholar: cannot run scholar ({e}); it requires "
                         f"scholar >= {SCHOLAR_MIN}")
    if "--dry-run" not in h.stdout:
        raise UsageError(f"--scholar requires scholar >= {SCHOLAR_MIN} "
                         "(sessions decide --dry-run, #291); the installed "
                         "scholar has no --dry-run: reinstall it")
    groups = collections.OrderedDict()
    for r in out_rows:
        v = str(r.get("verdict") or "").strip().lower()
        if v not in ("keep", "discard"):
            continue
        second = str(r.get("exclusion" if v == "discard" else "theme") or "").strip()
        if (v == "discard" and second in EMPTY
                and r.get("no_abstract") in (True, "true", "True")):
            second = "no-abstract"            # scholar wants a tag on a discard
        # an id `other-session|paper-id` belongs to that session
        rid = str(r.get("id"))
        sess, pid = rid.rsplit("|", 1) if "|" in rid else (session, rid)
        cat = str(r.get("category") or "").strip()
        if cat == BEARS:                      # criterion first, then the tag
            cat, second = second, BEARS
        key = (sess, v, "" if cat in EMPTY else cat,
               "" if second in EMPTY else second)
        groups.setdefault(key, []).append((pid, r))
    results = []
    with tempfile.TemporaryDirectory(prefix="validate_screen-") as tmp:
        for n, ((sess, v, cat, second), rows) in enumerate(groups.items(), 1):
            f = os.path.join(tmp, f"group{n}.tsv")
            with open(f, "w", encoding="utf-8") as g:
                for pid, r in rows:
                    why = re.sub(r"[\t\r\n]+", " ", str(r.get("reason") or "")).strip()
                    g.write(f"{pid}\t{why}\t{str(r.get('confidence')).strip()}\n")
            tags = [t for t in (cat, second) if t]
            cmd = ["scholar", "sessions", "decide", sess, "--source", "agent",
                   f"--{v}"]
            for t in tags:
                cmd += ["-t", t]
            if by:
                cmd += ["--by", by]
            # the screen sheet's `# batch:` id; not --sheet: one group holds
            # part of the batch, so scholar would list the rest as missing
            # (this script has already compared the ids with the sheet)
            if batch_id:
                cmd += ["--batch", batch_id]
            cmd += ["--reasons-file", f, "--dry-run", "--strict"]
            try:
                p = subprocess.run(cmd, capture_output=True, text=True,
                                   timeout=timeout, stdin=subprocess.DEVNULL)
                code, err = p.returncode, (p.stderr or "").strip()
            except subprocess.TimeoutExpired:
                code, err = -1, f"timed out after {timeout:g} s"
            except OSError as e:
                code, err = -1, f"could not start scholar: {e}"
            results.append({"session": sess, "verdict": v, "tags": tags,
                            "rows": len(rows), "exit": code,
                            "ids": [r.get("id") for _, r in rows],
                            "stderr": err[-2000:]})
    return results


# ------------------------------------------------------------------ main

def load_vocab(args):
    vocab = {"categories": DEFAULT_CATEGORIES, "keep_categories": DEFAULT_KEEP,
             "exclusions": None, "themes": None}
    if args.config:
        try:
            with open(args.config, encoding="utf-8") as f:
                cfg = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            raise UsageError(f"cannot read config {args.config}: {e}")
        for k, v in cfg.items():
            k = k.replace("-", "_")
            if k not in vocab:
                raise UsageError(f"config: unknown key {k!r}")
            vocab[k] = list(v)
    for k in vocab:
        v = getattr(args, k)
        if v:
            vocab[k] = [x.strip() for x in v.split(",") if x.strip()]
    if not set(vocab["keep_categories"]) <= set(vocab["categories"]):
        raise UsageError("keep categories must be among the categories")
    return vocab


def parse_args(argv):
    p = argparse.ArgumentParser(
        description="Validate an agent screener's output against its batch.",
        epilog="Exit codes: 0 clean, 1 failures, 2 usage error.")
    p.add_argument("output", help="screener output (TSV with header, or JSONL)")
    p.add_argument("batch", help="batch input (JSON array, JSONL or TSV)")
    p.add_argument("--json", action="store_true", help="print a JSON report")
    p.add_argument("--config", help="JSON file with vocabularies")
    p.add_argument("--columns",
                   help="comma list naming the columns of a header-less "
                        "OUTPUT TSV, e.g. id,verdict,category,exclusion,"
                        "theme,confidence,reason")
    p.add_argument("--csv-quoting", action="store_true",
                   help="the TSVs were written by csv.writer (fields in "
                        "doubled quotes); default: fields as written")
    p.add_argument("--categories", help="comma list of categories")
    p.add_argument("--keep-categories", dest="keep_categories",
                   help="comma list of categories a keep may have")
    p.add_argument("--exclusions", help="comma list of exclusion tags")
    p.add_argument("--themes", help="comma list of themes")
    p.add_argument("--max-dup", type=int, default=3,
                   help="rows (distinct titles) that may share a reason (3)")
    p.add_argument("--flat-share", type=float, default=0.6,
                   help="largest share of one confidence value (0.6)")
    p.add_argument("--flat-min-rows", type=int, default=20,
                   help="batch size from which flat confidence is checked (20)")
    p.add_argument("--flat-ignore-above", type=float, default=0.9,
                   help="confidences at or above this are not checked for "
                        "flatness (0.9; 1.01 checks all)")
    p.add_argument("--template-accept-conf", type=float, default=0.9,
                   help="a templated group of discards that bear on nothing "
                        "is a warning, not a failure, when every row has at "
                        "least this confidence (0.9)")
    p.add_argument("--template-accept-exclusion", default="no-abstract",
                   help="discards with this exclusion and an empty abstract "
                        "are accepted in a templated group at any confidence "
                        "(no-abstract; '' turns it off)")
    p.add_argument("--template-max-mode-share", type=float, default=0.9,
                   help="an accepted templated group needs two confidence "
                        "values or more, the commonest on at most this share "
                        "of its rows (0.9)")
    p.add_argument("--template-max-batch-share", type=float, default=0.5,
                   help="an accepted templated group may cover at most this "
                        "share of a batch (0.5); above it the batch fails as "
                        "mostly one template")
    p.add_argument("--template-share-min-rows", type=int, default=20,
                   help="batch size from which the share limit applies (20)")
    p.add_argument("--max-run", type=int, default=5,
                   help="longest allowed run of near-identical rows (5)")
    p.add_argument("--run-similarity", type=float, default=0.9,
                   help="reason similarity that counts as near-identical (0.9)")
    p.add_argument("--scholar", metavar="SESSION",
                   help="also run `scholar sessions decide SESSION --dry-run "
                        "--strict --reasons-file ...` per verdict and tags "
                        f"and report its exit codes (requires scholar >= "
                        f"{SCHOLAR_MIN}); writes nothing")
    p.add_argument("--by", help="screener name passed to scholar with --scholar")
    p.add_argument("--scholar-timeout", type=float, default=600,
                   help="seconds per scholar call with --scholar (600); a "
                        "call that times out or cannot start fails")
    p.add_argument("--max-print", type=int, default=20,
                   help="failures listed in the human summary (20)")
    return p.parse_args(argv)


def main(argv=None):
    try:
        args = parse_args(argv)
    except SystemExit as e:
        return 0 if e.code == 0 else 2
    try:
        vocab = load_vocab(args)
        cols = [c.strip() for c in args.columns.split(",")] if args.columns else None
        out_raw, out_fmt = read_records(args.output, cols, args.csv_quoting)
        batch_raw, batch_fmt = read_records(args.batch, None, args.csv_quoting)
        broken = [r.get("__unparsable__") or r.get("__columns__")
                  for r in batch_raw if "__unparsable__" in r or "__columns__" in r]
        if broken:
            raise UsageError(f"{args.batch}: unreadable record, {broken[0]}")
        out_rows, _ = normalise_rows(out_raw, REQUIRED, args.output)
        batch_rows, _ = normalise_rows(batch_raw, ["id"], args.batch)
        bkeys = set().union(*(r.keys() for r in batch_raw)) if batch_raw else set()
        for need in ("title", "abstract"):
            if need not in {k.lower() for k in bkeys}:
                raise UsageError(f"{args.batch}: no {need} field")
        lower = [{k.lower(): v for k, v in r.items()} for r in batch_raw]
        for b, raw in zip(batch_rows, lower):
            b["title"] = raw.get("title")
            b["abstract"] = raw.get("abstract")
    except UsageError as e:
        print(f"validate_screen: {e}", file=sys.stderr)
        return 2
    fails, warns, stats = check(out_rows, batch_rows, vocab, args)
    batch_id = META.get(args.batch, {}).get("batch")
    stats["batch_id"] = batch_id
    sch = None
    if args.scholar:
        try:
            groups = scholar_dry_run(out_rows, args.scholar, args.by,
                                     args.scholar_timeout, batch_id)
        except UsageError as e:
            print(f"validate_screen: {e}", file=sys.stderr)
            return 2
        sch = {"session": args.scholar, "groups": groups}
        for g in groups:
            if g["exit"] != 0:
                lines = [x for x in g["stderr"].splitlines() if x.strip()]
                last = lines[0] if lines else ""    # scholar's headline
                fails.append({"check": "scholar", "ids": g["ids"],
                              "message": f"sessions decide {g['session']} --dry-run --strict "
                                         f"--{g['verdict']} -t {' -t '.join(g['tags'])} "
                                         f"({g['rows']} rows) exited {g['exit']}: {last}"})
    if args.json:
        report = {"output": args.output, "batch": args.batch,
                  "formats": [out_fmt, batch_fmt], "ok": not fails,
                  "stats": stats, "failures": fails, "warnings": warns}
        if sch:
            report["scholar"] = sch
        json.dump(report,
                  sys.stdout, ensure_ascii=False, indent=1)
        print()
    else:
        status = "OK" if not fails else f"FAIL ({len(fails)} failures)"
        print(f"{args.output}: {stats['rows']} rows for {stats['batch_rows']} "
              f"batch records; {status}")
        print(f"  verdict/category: {stats['verdict_category']}")
        print(f"  top confidences: {stats['confidence_top']}; distinct reasons: "
              f"{stats['distinct_reasons']}; quotes checked: {stats['quotes_checked']}")
        if sch:
            print(f"  scholar dry run on {sch['session']}: exit codes "
                  + ", ".join(f"{g['verdict']}/{'+'.join(g['tags'])}={g['exit']}"
                              for g in sch["groups"]))
        by = collections.Counter(f["check"] for f in fails)
        if by:
            print(f"  failures by check: {dict(by)}")
        for f in fails[:args.max_print]:
            ids = f["ids"]
            shown = ", ".join(str(x) for x in ids[:3]) + (f" (+{len(ids) - 3})" if len(ids) > 3 else "")
            print(f"  [{f['check']}] {f['message']}" + (f" -- {shown}" if ids else ""))
        if len(fails) > args.max_print:
            print(f"  ... {len(fails) - args.max_print} more (use --json)")
        for w in warns[:args.max_print]:
            print(f"  WARN [{w['check']}] {len(w['ids'])} of {stats['rows']} "
                  f"rows of the batch: {w['message']} "
                  f"(confidence {w['confidence']}, {w['categories']})")
        if len(warns) > args.max_print:
            print(f"  ... {len(warns) - args.max_print} more warnings (use --json)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
