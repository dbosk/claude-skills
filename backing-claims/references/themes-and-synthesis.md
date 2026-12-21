# Criteria, themes and the analysis by theme

How a review's labels get their kinds, where themes come from, and how a
theme-oriented question is analysed and reported with `scholar llm themes`
and `scholar llm synthesize`. Every scholar statement here was checked on
2026-12-21 against `--help` of the installed build and the source
(`review.nw`, `llmtools.nw`, `limit.nw`), and the rules of the kinds by
`sessions decide --dry-run` on a scratch copy of a session.

## Contents

1. Labels have kinds
2. The order: context, criteria, screen
3. The research context says what is of interest
4. Coin themes while screening
5. A theme-oriented question and its report
6. Group the themes: `llm themes`
7. Write the analysis: `llm synthesize`
8. One theme's papers
9. Checklist

## 1. Labels have kinds

Since scholar #793 every screening label has one declared kind:

| Kind | What it is | Defaults (built-in meanings) |
|------|------------|------------------------------|
| inclusion | a reason to keep | `supports-claim`, `qualifies-claim`, `computable-data` |
| exclusion | a reason to discard | `adjacent-subtopic`, `off-topic-false-hit`, `no-fulltext`, `no-abstract-nor-fulltext`, `insufficient-information` |
| theme | a topic, never a reason | `dataset-record` |

The rules, checked on every new decision (`sessions decide` of every
source, `decide -i`, the TUI, `sessions screen`):

- a keep carries at least one inclusion label and no exclusion label;
- a discard carries at least one exclusion label, and may carry inclusion
  labels beside it (the audit table reads "discarded: no full text
  (supports the claim)");
- themes, scholar's notes and the mark `bears-on-claim` count for
  neither, and **nor does a label whose kind was never declared**: a
  discard resting on an undeclared `ec-pop`, or a keep holding only a
  theme, is refused (exit 2) with the labels it could add and the command
  that declares a kind.

`no-abstract`, which this skill's rules use, is a *former* default: it
keeps a built-in meaning but has no kind, so a discard tagged with it
alone is refused. Declare it before the first such discard, or use the
built-in `no-abstract-nor-fulltext` when the full text was sought and not
obtained either:

```bash
scholar sessions labels S define no-abstract \
    "Exclusion criterion: the record has no abstract to judge by." --kind exclusion
```

Labels are folded to lower case (#815). At least one inclusion and one
exclusion label must remain (`drop` and `restore` a default).

```bash
scholar sessions labels S                          # by kind, with counts and meanings
scholar sessions labels S define new-scheme "Proposes a scheme; only its own security argument." --kind exclusion
scholar sessions labels S kind loops theme         # declare or change a kind alone
scholar sessions labels S --from meanings.tsv --kind exclusion   # LABEL<TAB>MEANING lines
scholar sessions labels S --undefined              # exit 1 while a label in use has no meaning
scholar sessions check-rules S                     # stored decisions that break the rules (read-only)
scholar sessions rescreen S                        # what to screen again under the kinds (read-only without --mark)
```

`check-rules` lists stored decisions made before the kinds or before a
label's kind changed; run it after every classification run and before
an export. The audit table and `llm synthesize` both warn about labels
without a kind: the table takes them for exclusion criteria, the synthesis
for themes. Declare them rather than leave either guess standing.

## 2. The order: context, criteria, screen

1. Write the research context (section 3).
2. Declare every inclusion and exclusion criterion with its kind and this
   review's meaning, and give the default categories this review's
   meaning (cookbook, "Labels mean what this review says").
   `sessions labels S --undefined` exits 0.
3. Screen. Themes are **not** declared up front: they are coined during
   the screen (section 4).

## 3. The research context says what is of interest

The user's rule (2026-12-21): "Basically the model should define themes
as they discover them. But that that is interesting must come from the
research context for the session."

So the research context carries, besides the question and the criteria
with their tags, a paragraph on **what the review is interested in**: the
aspects of a paper that deserve a theme (for example mechanisms,
mitigations, populations, outcomes measured without the tool). It names
no themes. The author edits it with `scholar llm context S --edit` (an
editor); an agent sets it as text, since it may open no editor:

```bash
scholar llm context S "$(cat <slug>-context.txt)"   # keep the file beside the report
scholar llm context S                               # print it, e.g. for a screener's brief
```

## 4. Coin themes while screening

A theme is coined when a paper shows something the research context says
is of interest and no existing theme fits; from then on it is reused. It
goes on keeps (the agent brief's "Themes (keeps only)").

**The classifier.** The tags already used in the session are the
vocabulary; a tag the model invents is dropped with a warning unless
`--allow-new-tags`, which lets it add one when none fits. Such a tag has
no kind and no meaning: `sessions labels S` lists it under "Kind not
declared" with the kind its use suggests; define it (`define TAG "…"
--kind theme`). With tools (the default) the model may also propose a
label with its kind and meaning (`define_label`); a proposal is no reason
to keep or discard until the author accepts it. `sessions labels S` lists
the proposals; `accept LABEL`, `define LABEL "…"` to reword, `reject LABEL`
(never proposed again).

**An agent screener.** The brief lists the themes so far with their
meanings and lets the screener coin one (agent-screening.md, section 4):
the new theme goes in TAGS after the category, and its meaning in the
reply. The writer defines it `--kind theme` before `decide --strict`,
which refuses a label the glossary lacks. Screeners working in parallel
coin near-duplicates: merge them in the verdicts files before writing,
since no command renames, merges or splits a label across a session yet
(scholar #823, open).

**A theme coined late** was not offered for the papers screened before
it. After the screen, look for earlier keeps that belong to it (`scholar
sessions grep S "<the theme's words>" --status kept`, or read the keeps'
reasons in the CSV) and add it: re-deciding a keep with only a theme tag
adds the tag (`sessions decide S --source agent --by NAME --keep --doi X
-t THEME -c <confidence> --reason "…"`; check with `--dry-run`; a keep
the author made or confirmed is refused, so list those for the author). Say in
the method that themes were coined during the screen and how earlier keeps
were revisited.

## 5. A theme-oriented question and its report

Some review questions ask what the literature shows about a topic and how
the parts relate, rather than whether one claim holds: "What does research
show about X, and how do the findings relate?" Such a question is answered
by the themes, not by sub-questions fixed beforehand. A claim-backing
chapter may hold one theme-oriented sub-question; the rest of the
appendix guide's skeleton stays.

In the chapter (appendix guide, "One chapter per backed claim"):

- **Method**: everything the skeleton asks, plus how the themes arose:
  the research context's sentence on what is of interest (quoted), who
  coined the themes (the classifier, which agents), how near-duplicates
  were merged and late themes revisited, and how the themes were grouped
  (the saved grouping, who accepted it).
- **Results, one section per theme or theme group** (in the grouping's
  order): the theme's name and meaning; its papers, each cited, with
  their number; what they show, each finding with its design, population
  and measure, and the load-bearing ones with a verified quote; where the
  papers of the theme agree and where they disagree (supports and
  qualifies).
- **How the themes relate**: papers that hold several themes, findings in
  one theme that qualify another, a theme resting on a single paper; then
  the kept papers without a theme, by inclusion label.
- **Conclusion**: the first sentence answers the question; then what the
  themes together show and what none of them covers.
- **Hit list**: `sessions export S -f table --bearing-only --themes`
  (`--theme TAG=NAME` names and orders the themes in the Themes column;
  without either the table has no Themes column).

Every finding stated in the chapter is verified as the protocol's step 4
says, whichever tool drafted the prose (section 7).

## 6. Group the themes: `llm themes`

`scholar llm themes S` is a conversation with a model in a terminal
screen (paid model calls): it reads the kept papers' themes, meanings and
papers and proposes sections, each a name, the themes it gathers, its
place in the order and why; the author answers in turns, `ctrl+y` saves
the grouping in the session, Escape ends. A grouping only gathers themes;
a paper's labels stay as decided. `--forget` removes it, after asking.
`scholar llm synthesize S --suggest-groups` holds the same conversation
first.

Both need a terminal, so the **author** runs them; an agent does not
drive them (like every TUI of scholar). Without a saved grouping the
synthesis writes a section per theme.

## 7. Write the analysis: `llm synthesize`

`scholar llm synthesize S` needs a research context and at least one kept
paper. Its sections: the saved grouping's sections in order (or one per
theme), then one per inclusion label that a kept paper without a theme
holds, comparing every kept paper with that label (#860), and last the
papers with neither. Themes are the labels of kind theme, plus labels on
keeps without a declared kind (with a warning naming them).

**Always `--dry-run` first.** It prints the warnings, the sections, the
prompts and a cost range without a model call: from every conversation
submitting at once to every conversation reading until told to submit. A
dry run on a scratch session of 21 keeps (one theme, one inclusion label)
estimated US$0.09 to US$12.71 for two sections and the conclusion with
`anthropic/claude-sonnet-5-5` (2026-12-21): give the author the range,
and run the paid synthesis only when they say so. `--max-read` and
`--max-tool-calls` set a budget per section's conversation; `--prices
IN,OUT` prices a model without measured prices.

```bash
scholar llm synthesize S --dry-run --no-fetch           # sections, prompts, cost range
scholar llm synthesize S -t THEME [-t THEME2] --dry-run # selected themes only
scholar llm synthesize S --without-theme                # the kept papers without a theme (alone, or beside -t)
scholar llm synthesize S --ignore-grouping              # a section per theme, this run
scholar llm synthesize S -f latex --no-standalone -o analysis.tex   # fragment, .bib and evidence record beside
```

`-i` offers the sections (or themes) in an interactive checklist: the
author's. `--no-tools` writes each section in one request from the
abstracts. Sections are cached when accepted and reused while the texts
are unchanged.

**What the output is.** Model prose, checked by scholar only so far that
every citation names a paper of its section and every quotation is in a
text the model read (`--help`). Treat it as a draft of the Results: each
finding that goes into the deliverable is verified (step 4), carried by a
provenance block, and rests on papers whose screening the method accounts
for ("Who screened" in the appendix guide). The evidence record
(`NAME.evidence.json`, written with `--output`) says what each section
read.

## 8. One theme's papers

No scholar command extracts them yet: scholar #865 (`sessions export
--limit PATTERN`, open on 2026-12-21). When it ships, use it and update
this section. Until then:

- **CSV and a filter.** `sessions export S -f csv -o OUT` writes `OUT.csv`
  with `status`, `tags` (joined by `; `), the abstract and the reasons
  (`llm_reason`, `agent_reason`, `human_reason`). Keep the kept rows whose
  tags hold the theme (tested on a scratch session, 2026-12-21):

  ```bash
  python3 -I - OUT.csv THEME > THEME.csv <<'EOF'
  import csv, sys
  path, theme = sys.argv[1], sys.argv[2].strip().casefold()
  with open(path, encoding="utf-8", newline="") as f:
      rows = csv.DictReader(f)
      out = csv.DictWriter(sys.stdout, fieldnames=rows.fieldnames)
      out.writeheader()
      for row in rows:
          tags = {t.strip().casefold() for t in row["tags"].split(";")}
          if row["status"] == "kept" and theme in tags:
              out.writerow(row)
  EOF
  ```

- **The TUI's limit** (key `l`, the author's): `~s kept ~Y ^THEME$`
  (`~Y` is a regular expression over a decision's tags, so anchor it).
- **`llm synthesize S -t THEME`**: the theme's section as prose (paid),
  not the list of papers.

## 9. Checklist

- [ ] Research context written, with what the review is interested in; no themes listed in it
- [ ] Every criterion declared with its kind and meaning before the screen (`no-abstract` too); `sessions labels S --undefined` exits 0
- [ ] Themes coined while screening, each defined `--kind theme` with a meaning (or a model's proposal accepted); near-duplicates merged; late themes revisited
- [ ] `sessions check-rules S` lists nothing; no label without a kind on keeps or discards
- [ ] For a theme-oriented question: grouping by the author (`llm themes`), `llm synthesize --dry-run` cost range reported before a paid run
- [ ] Results per theme: meaning, papers cited, findings with design, population and measure, agreement and disagreement; a section on how the themes relate; conclusion answers the question
- [ ] Synthesis prose treated as a draft: every finding verified and in the bib with provenance
