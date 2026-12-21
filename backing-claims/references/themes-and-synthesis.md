# Criteria, themes and the analysis by theme

How a review's labels get their kinds, where themes come from, and how a
theme-oriented question is analysed and reported. An agent that writes the
deliverable does the grouping, the analysis and the synthesis itself, from
the session's export and the papers it reads; `scholar llm themes` and
`scholar llm synthesize` are the user's tools. Every scholar statement here
was checked on 2026-12-21 against `--help` of the installed build and the
source (`review.nw`, `llmtools.nw`, `limit.nw`, `cli.nw`), and the rules of
the kinds by `sessions decide --dry-run` on a scratch copy of a session.

## Contents

1. Labels have kinds
2. The order: context, criteria, screen
3. The research context says what is of interest
4. Coin themes while screening
5. A theme-oriented question and its report
6. Who does the analysis
7. The agent's route: export, read, write
8. The user's tools: `llm themes` and `llm synthesize`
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
an export. Labels without a kind are guessed at, so declare them. The
audit table guesses one only on a discard with no category, no note and
no declared exclusion label: its last undeclared tag (not the mark) is
taken as the exclusion criterion, and the export warns, naming such
labels (`audit_guessed_criterion` in `review.nw`). Elsewhere an
undeclared label goes into the Themes column (which the table has only
with `--themes` or `--theme`), and nothing warns about the label (a row that breaks the rules is warned of apart; tried on a scratch
copy, 2026-12-21).
`llm synthesize` reads undeclared labels on keeps as themes, with a
warning naming them.

## 2. The order: context, criteria, screen

1. Write the research context (section 3).
2. Declare every inclusion and exclusion criterion with its kind and this
   review's meaning, and give the default categories this review's
   meaning (cookbook, "Labels mean what this review says").
   `sessions labels S --undefined` exits 0.
3. Screen. Themes are **not** declared up front: they are coined during
   the screen (section 4).

## 3. The research context says what is of interest

The author's rule (2026-12-21): "Basically the model should define themes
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
sessions grep S "<the theme's words>" --status kept --no-fetch`, or read
the keeps' reasons in the CSV) and add it by deciding the keep again with
the theme tag, naming it by the CSV's `paper_id` (`--doi` takes a bare DOI,
not `doi:…`); the stored tags stay and the tag is added:

```bash
scholar sessions decide S --source agent --by NAME --keep --paper-id ID -t THEME \
    -c <confidence> --keep-trace --reason "<the keep's reason, restated>"
```

Such a decision is the agent's: the source becomes `agent` (a classifier's
keep stops being `llm`), the replaced verdict goes into the decision's
history, and the reason given replaces an earlier agent reason, so
restate it. Without `--keep-trace` the classifier's model, prompt version,
time and reason are cleared; with it they stay (tried on a scratch copy of
a session, 2026-12-21). A keep the author made or confirmed is refused
without `--force`: list those for the author. Say in
the method that themes were coined during the screen and how earlier keeps
were revisited.

## 5. A theme-oriented question and its report

Some review questions ask what the literature shows about a topic and how
the parts relate, rather than whether one claim holds: "What does research
show about X, and how do the findings relate?" The author's rule
(2026-12-21): some review questions are theme-oriented, answered by
analysing the themes rather than only by sub-questions answered one at a
time; the themes are defined as they are discovered (section 3). A claim-backing
chapter may hold one theme-oriented sub-question; the rest of the
appendix guide's skeleton stays.

In the chapter (appendix guide, "One chapter per backed claim"):

- **Method**: everything the skeleton asks, plus how the themes arose:
  the research context's sentence on what is of interest (quoted), who
  coined the themes (the classifier, which agents), how near-duplicates
  were merged and late themes revisited, and who grouped the themes and
  why (the agent's grouping and reasons, or the user's saved grouping).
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
says, whoever or whatever drafted the prose (section 8). A report beside
the chapter lists the themes with their meanings and paper counts.

## 6. Who does the analysis

**By default the agent that writes the deliverable** (a book chapter, an
appendix, a report) groups the themes, analyses them and writes the
synthesis itself, by the route of section 7, and runs neither `llm themes`
nor `llm synthesize` (the author, 2026-12-21: "in works such as that of the
introagents book session, the agent works to do all the analysis and
synthesis. So it doesn't have to use `llm themes` nor `llm synthesize`.").

The user may instead do the analysis in scholar with the tools of section
8. **Ask the user only when it is unclear who does the analysis**: whether
they will run `scholar llm themes S` themselves (the agent then works from
the saved grouping, and runs `llm synthesize` only with `--dry-run` until
the user approves the cost), or the agent does the work.

## 7. The agent's route: export, read, write

1. **Export the session** and take each theme's kept papers. No scholar
   command extracts them yet: scholar #865 (`sessions export --limit
   PATTERN`, open on 2026-12-21); when it ships, use it and update this
   step. Until then, `sessions export S -f csv -o OUT` writes `OUT.csv`
   with `status`, `tags` (joined by `; `), the abstract and the reasons
   (`llm_reason`, `agent_reason`, `human_reason`). Keep the kept rows
   whose tags hold the theme (tested on a scratch session, 2026-12-21):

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

   The kept papers without a theme are the kept rows that hold none of
   the themes `sessions labels S` lists; take them by inclusion label.
2. **Group the themes** by reading their meanings and papers: which
   belong in one section, in what order, and why. Write the grouping and
   its reasons into the method; it is the agent's, not a grouping saved
   in the session.
3. **Read each theme's papers** (abstracts from the CSV, full texts with
   `scholar pdf fetch --text`, `scholar pdf quote`) and write the section
   from the sources opened, two-sidedly within the theme (supports and
   qualifies), each load-bearing finding verified per the protocol's step
   4 with a provenance block.
4. **Write how the themes relate** and the conclusion (section 5).

## 8. The user's tools: `llm themes` and `llm synthesize`

For a user who does the analysis in scholar. An agent names them to the
user; it does not run them unasked.

**`scholar llm themes S`** holds a conversation with a model in a
terminal screen (paid model calls): the model reads the kept papers'
themes, meanings and papers and proposes sections, each a name, the themes
it gathers, its place in the order and why; the user answers in turns,
`ctrl+y` saves the grouping in the session. A grouping only gathers
themes; a paper's labels stay as decided. Without a terminal on standard
input and output the command stops with status 2 before a model is looked
up, saying that a human must run it (`cli.nw`, "Without a terminal", and
its test). `--forget` removes a saved grouping after a yes/no question on
the console, asks no model and runs without a terminal. `scholar llm
synthesize S --suggest-groups` holds the same conversation first and also
needs a terminal; its `-i` offers the sections in a checklist.

**`scholar llm synthesize S`** writes a prose synthesis with paid model
calls. It needs a research context and at least one kept paper. Its
sections: the saved grouping's sections in order (or one per theme), then
one per inclusion label that a kept paper without a theme holds (#860),
and last the papers with neither. Themes are the labels of kind theme,
plus labels on keeps without a declared kind (with a warning naming
them). `--dry-run` prints the warnings, sections, prompts and a cost
range without a model call, from every conversation submitting at once to
every conversation reading until told to submit. Run it only with
`--dry-run` until the user approves the cost.

```bash
scholar llm synthesize S --dry-run --no-fetch           # sections, prompts, cost range
scholar llm synthesize S -t THEME [-t THEME2] --dry-run # selected themes only
scholar llm synthesize S --without-theme                # the kept papers without a theme
scholar llm synthesize S --ignore-grouping              # a section per theme, this run
scholar llm synthesize S -f latex --no-standalone -o analysis.tex   # fragment, .bib and evidence record beside
```

`--max-read` and `--max-tool-calls` set a budget per section; `--prices
IN,OUT` prices a model without measured prices; `--no-tools` writes each
section in one request from the abstracts. Scholar checks only that every
citation names a paper of its section and every quotation is in a text
the model read: the prose is a draft, and each finding taken from it into
a deliverable is verified like any other.

The TUI's limit (key `l`, the user's) shows one theme's papers:
`~s kept ~Y ^THEME$` (`~Y` is a regular expression over a decision's
tags, so anchor it).

## 9. Checklist

- [ ] Research context written, with what the review is interested in; no themes listed in it
- [ ] Every criterion declared with its kind and meaning before the screen (`no-abstract` too); `sessions labels S --undefined` exits 0
- [ ] Themes coined while screening, each defined `--kind theme` with a meaning (or a model's proposal accepted); near-duplicates merged; late themes revisited
- [ ] `sessions check-rules S` lists nothing; no label without a kind on keeps or discards
- [ ] Who does the analysis is settled (by default the agent; ask only when unclear); an agent groups and analyses from the export and the papers it read, without `llm themes` or `llm synthesize`
- [ ] The report lists the themes with their meanings and paper counts
- [ ] Results per theme: meaning, papers cited, findings with design, population and measure, agreement and disagreement; a section on how the themes relate; conclusion answers the question
- [ ] If the user ran `llm synthesize`: `--dry-run` cost approved first; its prose treated as a draft, every finding verified and in the bib with provenance
