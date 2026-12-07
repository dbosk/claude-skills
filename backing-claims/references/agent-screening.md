# Agent screening of search records

How AI agents screen the records of a `scholar` session, and how their
work is checked before it counts. The validator
`scripts/validate_screen.py` does the batch checks; this file is the
procedure around it.

## Contents

1. When
2. Before screening
3. Batches
4. The brief (template)
5. Validate every batch
6. Write the decisions
7. Look-ups for bearing records without an abstract
8. Check the screen
9. Change a decided record
10. Say who did what
11. Tool support

## 1. When

Agents screen when `scholar llm classify` is not available, or as a second
screener beside it. They record through the CLI only:

```bash
scholar sessions decide S --source agent --discard -t off-topic-false-hit \
    --by <screener-name> --reasons-file group.tsv   # lines: ID<TAB>REASON[<TAB>CONFIDENCE]
```

- Never edit a session's JSON and never call scholar's Python API.
- One writer per session: screeners only read a batch and write a sheet;
  one agent (the writer) runs every `sessions decide`.
- Name every screener with `--by`, so each decision says which agent
  made it.

## 2. Before screening

- Define the labels before the first batch: every category for this
  review's claim, every exclusion criterion and theme
  (`scholar sessions labels S define TAG "meaning"`, or `--from FILE`);
  `scholar sessions labels S --undefined` must exit 0. A tag a screener
  proposes that the session lacks comes with a meaning in its sheet; the
  writer defines it before deciding the batch.
- When the author must adjudicate or confirm a paper, hand them
  `scholar sessions decide S --doi X -i` (with `--show-machine` to confirm,
  `--grep "…"` for full-text questions), never a question in chat.
- Run `scholar enrich S --fields abstract` first (`--pending-only` to
  leave decided records alone). For a large session enrich the tier
  only, with the options of the screen sheet: `scholar enrich S
  --pending-only --top K --min-providers N --fields abstract`. A record
  without a DOI is looked up by its title (unasked for up to 50 such
  records in a run; `--title-lookup` above that). What is still without
  an abstract in the exported sheets is looked up by hand as in
  section 7, except records whose title places them in another field
  (appendix guide, "Screening in tiers", "Tier 1 has its abstracts").
- `sessions decide --source agent` and `sessions screen --as agent`
  refuse a batch that holds a record with no abstract and no completed
  lookup (a failed lookup is not one), and print the `scholar enrich`
  line for those records: run it, do not reach for
  `--without-abstract` unless the review's rule is to decide such
  records on their titles.
- An abstract that is only disclosure, funding or keyword text (scholar
  #287) counts as no abstract: blank it in the batch.
- Screen in tiers, not every pending record (appendix guide,
  "Screening in tiers"). Build the batches from tier 1 as scholar
  screen sheets:

  ```bash
  scholar sessions export S -f screen-sheet --pending --top 100 \
      --batch-size 100 -o <base>           # add --min-providers N only when tier 1 is thin
  scholar sessions export S -f screen-sheet --pending --top 100 \
      --rest-sample 60 --seed <seed> --batch-size 100 -o <base>-rest
  ```

  The first writes `<base>-001.tsv`, … (id, title, year, venue,
  abstract; each sheet opens with `# batch: ID`), `<base>-manifest.tsv`
  and the tier counts in `<base>-tier.json`. The second lists a seeded
  sample of the pending records the tier leaves out, screened like
  tier 1; it records the draw in the session (`--dry-run` first prints
  the counts and writes nothing). Once the sample is screened, `scholar
  sessions tier-sample S --report` gives the share of the sampled
  records that bear on the question, with an interval. Keep every sheet:
  the validator needs it.

## 3. Batches

- **At most 100 records per screener.** Observed in this skill's runs
  (2026-11): in one run, three of four batches of about 365 rows came back
  with defaulted rows (one verdict, one shared reason, a flat
  confidence), and none of about 125 batches of 100 or fewer did; in
  another run, eight consecutive batches of 100, out of 194, still came
  back with one generic reason on 53 to 93 rows each. Smaller batches
  helped there; only the validator tells.
- The screener writes its sheet to a named file and replies in one line:
  agent replies are cut at about 4 KB.
- Give the batch file, the output path and the brief; nothing else to
  read.

## 4. The brief (template)

Fill the angle brackets; quote the session's research context verbatim
(`scholar llm context S` prints it) and the label meanings verbatim
(`scholar sessions labels S`; define any missing one first, `--undefined`
must pass). Keep the rules as written.

```
You screen literature-search records for one claim. You only read and
judge: never run `scholar`, never touch a session file, never search the
web. Read the batch file, write exactly one output file.

Research context (verbatim from the session):
> <research context>

Label meanings (verbatim from the session):
> <glossary>

Category -> verdict: supports-claim, qualifies-claim -> keep;
adjacent-subtopic, off-topic-false-hit -> discard. A record that bears on
the claim and meets an exclusion criterion -> discard, with bears-on-claim
in the category column (rule 4). No category ("-") only under rule 3.
Exclusion tags (every discard gets exactly one): <tags>, no-abstract.
Themes (keeps only): <theme = meaning, ...>.

Rules
1. Judge only from the record's title, year, venue and abstract. Nothing
   from memory: if the abstract does not say it, the paper does not.
2. Read every record yourself. No title rules, no keyword filters, no
   script that sorts or decides records; a script may only read the batch
   and check your file.
3. A record without an abstract: decide from the title only where the
   title places it in another field (off-topic-false-hit, exclusion
   no-abstract). Otherwise discard it with exclusion no-abstract and no
   category (category "-"); such records go on a look-up list. A title
   on the claim's subject is never called adjacent-subtopic: a venue or
   a title that "gives no sign" of evidence is no finding. Never keep a
   record without an abstract. Its reason starts "no abstract; title:
   ..." and then says why the title places it in another field or on
   the subject; the title alone is not a reason.
4. A record that bears on the claim but meets an exclusion criterion is
   discarded with that criterion as its exclusion and bears-on-claim in
   the category column; its reason says what it bears on, in which
   direction, and why it is excluded. Never write supports-claim or
   qualifies-claim on a discard, and never bears-on-claim on a record
   without an abstract (rule 3).
4a. These criteria are about what the paper reports: <tags>. Apply one
   only when the abstract says so, never because the abstract does not
   mention it. A study on the claim's subject whose abstract is silent
   is kept, exclusion "-", its reason starting "full text needed: ..."
   and naming the criterion that the full text must settle.
5. Every row gets its own reason, and every reason says why: the title
   alone is not a reason. One sentence, at most about 300
   characters, naming what decides it and quoting the deciding words.
   A quote is copied verbatim in double quotes; anything not verbatim
   carries no quote marks. No tabs or newlines.
6. Every row gets its own confidence (0-1, steps of 0.05) for verdict and
   category together: 0.5-0.7 when the abstract is thin or the call
   close, 0.9 or more only when it leaves no doubt.
7. No defaults and no shared reasons: never give unread rows one verdict,
   one reason or one confidence. Return fewer rows rather than defaulted
   ones; say which ids you left out.

Output: <output path>, a TSV with the header
id  verdict  category  exclusion  theme  confidence  reason
and one line per record in batch order (exclusion "-" for a keep, theme
"-" for a discard, category "-" for a discard under rule 3,
bears-on-claim for one under rule 4). Check that every id appears once.
Batch: <batch path> (a screen sheet: # lines, then a tab-separated
header id, title, year, venue, abstract and one record per line).
Reply with one line: the output path, the row count, the counts per
verdict and category, and any id you left out or found hard to call.
```

## 5. Validate every batch

Before anything is written to the session:

```bash
python3 -I ~/.claude/skills/backing-claims/scripts/validate_screen.py \
    <sheet> <batch> --exclusions <tags>,no-abstract --themes <themes>
```

It checks ids (each once, in order), vocabulary and keep/discard
consistency, confidence range, empty or placeholder reasons, duplicate
reasons, flat confidence, long runs of near-identical rows, and every
quote of three or more words against that row's own title and abstract
(`--help` lists the thresholds; `--json` for scripts; exit 0 clean, 1
failures, 2 usage). Reasons are compared word by word, after the row's
own id and any run of 75% or more of its title's words are replaced, so
a template such as "subject is <title>." or "no abstract; title:
<title>" counts as one shared reason, while a subject named in a few of
the title's words ("About blockchain consensus protocols, not
programming education") stays the screener's own. A flat confidence at 0.9 or above is not counted (a batch of
plainly off-topic records sits there). A sheet is read as written; a TSV
written by `csv.writer` (doubled quotes) needs `--csv-quoting`, one
without a header `--columns`. Then:

- **Duplicates, flat confidence, runs, missing rows:** re-screen the
  batch (or the rows named) with a fresh screener. Never patch the
  defaulted rows by hand.
- **Quote `paraphrase`:** drop the quote marks (the reason stays,
  unquoted); never keep an inexact quote.
- **Quote `mixup`** (the words are another row's): re-screen those rows.
- **Quote `unsupported`:** re-screen the row.
- Validate the repaired sheet again; log every repair (row, what, why).

**Templated reasons, the proportionate rule** (the author, 2026-11-20).
A templated group, rows whose reasons are one reason once their own
titles and ids are taken out, is a WARN line with its counts, not a
failure, when every row in it is either a discard with category
adjacent-subtopic or off-topic-false-hit and confidence 0.9 or more
(`--template-accept-conf`), or a no-abstract discard of that kind
whose record has no abstract (`--template-accept-exclusion`, default
`no-abstract`; a `no_abstract: true` field counts too), **and** the
group's confidences vary: two values or more, the commonest on at most
90% of its rows (`--template-max-mode-share`), **and** the group covers
at most half of a batch of 20 rows or more (`--template-max-batch-share`,
`--template-share-min-rows`). A no-abstract discard without a category
(rule 3: a title on the subject) is accepted in the same way. A
templated row with lower confidence, a bears-on-claim row or a keep
fails, and so does a group with one
confidence throughout or one that is "mostly one template"; the failure
lists the rows to re-screen (`unaccepted` in `--json`).
The rule exists for batches already screened: the review samples of
this project's screens found almost no misses among confident
off-topic discards (book chapters: 3 of 258 of the model's discards;
B and D's high-confidence strata: 0 of 50 and 0 of 33). New briefs still
require every reason to say why (section 4, rules 3 and 5). The spread
condition is there because a defaulted batch types one confidence on
every row, so a threshold on the screener's own confidence vouches for
nothing: in this project's batches every templated group of the book
chapters (38 groups, 5 to 86 rows) held a single confidence value,
while 19 of the 21 no-abstract groups of B and D held two to seven,
the commonest on at most 86% of the rows. The share limit is there
because a batch that is mostly one template was not read row by row,
whatever its confidences say (the author, 2026-11-27). Read every WARN
line too: it gives the group's share of the batch.

**Which check runs where.** The validator runs on each screener batch
of about 100 rows, before the writer, with a low threshold (more than 3
rows sharing a reason). Scholar (from commit e7dc5f5, #291, #293) runs
its batch check at 10 records on what the writer loads (`sessions
decide --reasons-file`, `sessions screen --verdicts-file`) and on what a
session stores (`scholar sessions check-batches S`, read-only), where
batches are already merged. There it lists findings and saves unless
`--strict` refuses (exit 2); `sessions decide --dry-run` runs every check
and writes nothing. Scholar compares reasons only after collapsing white
space and case, so a trailing full stop or a templated id or title
defeats it, and its flat check has no exception for high values: it
fires only when every row of a file of 20 or more has the same
confidence. Run both. With scholar e7dc5f5 or later installed,
`validate_screen.py <sheet> <base>-001.tsv … --scholar S --by
<screener>` also sends the sheet through `sessions decide S --source
agent --dry-run --strict --batch <the sheet's # batch: id>
--reasons-file …`, one file per verdict and tags (an id
`other-session|paper-id` goes to that session), and fails on any
nonzero exit. It was run on 2026-11-27 against a copy of a session
under a scratch `SCHOLAR_DATA_DIR`: a clean sheet passed every group,
and one invented quote made scholar refuse its group (exit 2); the copy
was unchanged.

## 6. Write the decisions

After the validator passes, the sheet's answer goes in with one command:
convert the validator's file to a verdicts file and give it with its
sheet, `--dry-run` first:

```bash
scholar sessions decide S --source agent --by <screener-name> \
    --verdicts-file <base>-001.verdicts.tsv --sheet <base>-001.tsv --strict --dry-run
```

The verdicts file has the lines
`ID<TAB>kept|discarded<TAB>TAGS<TAB>REASON<TAB>CONFIDENCE`. From the
validator's columns (checked with `--dry-run` on an invented sheet,
2026-11-27):

| Validator's file | Verdicts file |
|---|---|
| `id` | ID |
| `verdict`: `keep` / `discard` | `kept` / `discarded` (scholar refuses `keep`) |
| `category`, then `exclusion` (discard) or `theme` (keep) | TAGS, comma-separated, category first, an empty one left out |
| `reason` | REASON |
| `confidence` | CONFIDENCE |

Put the sheet's `# batch: ID` line at the top: scholar stores the batch
id with each decision, and `sessions reset --batch ID` selects a bad
batch's decisions. With `--sheet … --strict` the file answers its whole
sheet: a missing row, a row given twice or a row not on the sheet refuses
it. A category that does not fit its verdict is refused in every
session; where the session or the file uses categories, every row needs
exactly one. Rows with an id `other-session|paper-id` go, without
the prefix, into that session's own verdicts file. The author confirms
or changes a whole sheet the same way with `--source human --by NAME`: a
row without a reason (empty or `-`) on an unreviewed agent decision
confirms it and keeps the agent's reason; a reason given is stored with
the review (`human_reason`).

Without a verdicts file, `decide` applies status, tags and `-c` to a
whole reasons file, so split each validated sheet into one file per
verdict + category + exclusion (or theme), with the per-line confidence
as third column:

```bash
scholar sessions decide S --source agent --keep -t supports-claim -t <theme> \
    --by <screener-name> --reasons-file keep-supports-<theme>.tsv
scholar sessions decide S --source agent --discard -t <criterion> -t bears-on-claim \
    --by <screener-name> --reasons-file discard-bears-<criterion>.tsv
```

Give each call the screen sheet's batch id (`--batch ID`, or keep the
sheet's `# batch: ID` line at the top of each reasons file): scholar
stores it with each decision, and `sessions reset --batch ID` selects a
bad batch's decisions for re-screening. `--sheet <base>-NNN.tsv`
compares the ids with the sheet (`--strict` refuses ids not on it).
Run every call with `--dry-run` first. A bad line, an id not in the
session, or one id with two reasons aborts the whole file unsaved;
reasons hold 1 to 2000 characters and are stored as written. An agent decision never replaces a human one: never pass
`--force` over the author.

**One category per record, and none on an excluded record that bears on
the claim.** `sessions decide` refuses supports-claim or qualifies-claim
on a discard (the author's decision, scholar #349), for every source.
Such a record is stored with its exclusion criterion and the tag
`bears-on-claim` (scholar #399): `sessions decide --discard -t
<criterion> -t bears-on-claim`. scholar refuses that tag on a keep,
beside a category, without a criterion, and beside a criterion that
means "not judged" (`no-abstract`, `insufficient-information`). The
sheet says the same with `bears-on-claim` in its category column (rule
4), the validator checks it, and `--scholar` sends the two tags.
`sessions show` then gives "Excluded although bearing on the claim: N",
and the audit table, `--bearing-only` and the tier-sample counts include
those records. Records stored under the earlier rule (a bearing category
beside an exclusion on a discard) stay as they are and are counted with
them.

**What scholar does not enforce.** scholar lets `adjacent-subtopic` stand
on a keep as well as on a discard (a neighbouring work kept as context).
The brief's mapping is stricter (adjacent-subtopic is a discard), so
`validate_screen.py` is what catches such a row from an agent; run it on
every batch. A classifier (`llm classify`) is checked against scholar's
table only: after a run, list its keeps under `adjacent-subtopic` and
decide them by hand. It leaves a record with no abstract and no
completed lookup pending and prints the `scholar enrich` line for it; a
record whose lookup was completed without an abstract it still judges,
on the title, so list those verdicts and decide them by hand too.

## 7. Look-ups for bearing records without an abstract

For each record on the look-up list (discarded as no-abstract with no
category; the off-topic ones carry theirs):

- Do a known-item lookup by DOI or exact title: Crossref, OpenAlex,
  PubMed or Europe PMC, the publisher's page.
- Stop at a bot challenge or a served login form.
- Read the full text only when the record would be cited or the call
  stays open on the abstract.
- Record an abstract found this way with `scholar sessions set-abstract
  S --doi … --file abstract.txt --from "<where, date>"` (or
  `--abstracts-file`), then screen the record like any other.
- A record without a DOI (Scopus returns such) is looked up by its exact
  title. `enrich` does that in OpenAlex and takes a work only when
  nothing is in doubt; what it leaves as `title-ambiguous` or
  `title-not-found` is looked up by hand.

The list is every no-abstract discard that is not off-topic, so its
length is known before the screen is reported: the method gives it, and
how many look-ups found an abstract.

**Keeps marked "full text needed:"** (rule 4a) are a second list. Fetch
each text (`scholar pdf fetch --text`), search it for the words of the
criterion, then `sessions reset` and decide with a reason that quotes
the text. Too many to read: appendix guide, "Exclusion criteria", "A
criterion about what a paper reports needs the paper".

## 8. Check the screen

- **Blind second screen.** A second screener gets the same brief and the
  same records, without the first verdicts. Say only that: a sample drawn
  from the discards tells the screener the likely verdict by
  construction, so the second screen is blind to the first verdicts, not
  to the selection.
- **Coverage:** every keep and every discard below confidence 0.7.
- **Disagreements** go to a reading agent (reads the abstract or full
  text) or to adjudicators (given both categories and reasons, decide
  from the abstract). A seeded 10% of the resolutions is spot-checked by
  another agent.
- **Report** the agreement and Cohen's κ between the two screens
  (category, and bearing vs not bearing), with the strata.
- **Report the bearing counts in two parts:** firm, and borderline (a
  ruling below 0.6 that nobody re-read). Records that bear on the claim
  but are excluded carry `bears-on-claim`: give their count by
  criterion, apart from the keeps (`sessions show`: "Excluded although
  bearing on the claim"). The agreement between two screens does not
  read that tag: compare those rows by hand.
- **Model decisions** (`llm classify`): draw stratified seeded samples of
  keeps and discards, `scholar llm sample S --kept -n N --seed X` and
  `--discarded`, and report them with `scholar llm sample S --report`.

## 9. Change a decided record

- Reset, then decide again, so the old decision stays in the record's
  reset history:
  `scholar sessions reset S --paper-id <id> --note "<why>" --by <who>`
  (`--dry-run` first), then `sessions decide` as in section 6. Reset
  clears the classifier's trace into that history.
- To correct a classifier decision in place instead, `sessions decide
  --source agent -c <conf> --keep-trace` keeps the trace of the call it
  corrects.
- Only unreviewed decisions (agent, llm) can be reset or replaced.
- Rehearse a bulk change on a copy (the session file in
  `<scratch>/review_sessions/`, commands run with
  `SCHOLAR_DATA_DIR=<scratch>`), then run it for real and verify record
  by record: export (`sessions export S -f csv` or `sessions show S -f
  json`) and compare status, tags, source, confidence and reason with the
  sheet.

## 10. Say who did what

The appendix's Method states exactly who read what: which screener agents
read which records (batch size, how many screeners), who wrote the
decisions, who did the second screen, the adjudication and the spot
check, which model classified, and that the author has not reviewed the
screen (until the author has, and then what the author reviewed).

## 11. Tool support

Installed (scholar main 9329fb4, checked with `--help` on 2026-11-27):
the quote check in `sessions decide` (#256), `sessions set-abstract`
(#258), doubtful abstracts flagged by enrich (#287), the batch checks
with `--strict` and `--dry-run` (#291; section 5 says how they divide
the work with the validator), the count of decisions made without an
abstract (#293), and screen sheets in batches with batch ids
(`--batch-size`, `# batch:`, `decide --batch`, `reset --batch`) and the
screening tiers (`--top`, `--min-providers`, `--rest-sample`,
`sessions tier-sample`), and `decide --verdicts-file` with
`--source human --reason` (#347). An older install lacks some of these: check its
`--help`; until a check is installed, `validate_screen.py` does it.
