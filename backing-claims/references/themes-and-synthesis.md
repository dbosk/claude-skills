# Criteria, themes and the analysis by theme

Which kind of review a question asks for, how a review's labels get their
kinds, where themes come from, and how a theme-oriented question is
analysed and reported. An agent that writes the deliverable does the
grouping, the analysis and the synthesis itself, from the session's export
and the papers it reads; `scholar llm themes` and `scholar llm synthesize`
are the user's tools. Every scholar statement here was checked on
2026-12-21 against `--help` of the installed build and the source
(`review.nw`, `llmtools.nw`, `llm_review.nw`, `limit.nw`, `cli.nw`), and
the rules of the kinds by `sessions decide --dry-run` on a scratch copy of
a session.

## Contents

1. Two kinds of review
2. Labels have kinds
3. The order: context, criteria, expected themes, screen
4. The research context says what is of interest
5. Themes: expected and coined
6. A theme-oriented question and its report
7. Who does the analysis
8. The agent's route: export, read, write
9. The user's tools: `llm themes` and `llm synthesize`
10. Checklist

## 1. Two kinds of review

The research question decides the kind (the author's rule, 2026-12-21):

| | Exploratory (qualitative) | Hypothesis-testing |
|---|---|---|
| Question | describes a literature: "What does research show about X?" | tests a statement: "Do newer models write secure code?" |
| Result | the themes; the report is organised by theme | the verdict: the literature supports, refutes or qualifies the statement |
| Screening | keep what bears on the topic: a keep carries an inclusion label, the review's own (`--kind inclusion`) or `supports-claim` given this review's meaning (section 3, step 2); every keep gets a theme for each aspect of interest it shows (section 5) | keep what bears on the statement, by category (`supports-claim`, `qualifies-claim`); themes optional |
| Report | one section per theme or group, then how the themes relate (section 6) | the appendix guide's skeleton: results per sub-question, both sides; themes, when used, explain why studies disagree (by model generation, by kind of flaw) |

A claim-backing chapter is hypothesis-testing; it may hold one exploratory
sub-question (section 6).

## 2. Labels have kinds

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

## 3. The order: context, criteria, expected themes, screen

1. Write the research context (section 4).
2. Declare every inclusion and exclusion criterion with its kind and this
   review's meaning, and give the default categories this review's
   meaning (cookbook, "Labels mean what this review says").
   `sessions labels S --undefined` exits 0.
3. **Check every exclusion criterion against the interests: no criterion
   may swallow a theme.** A criterion that discards papers on an aspect
   the context asks about removes that theme before anyone can coin it.
   The case (2026-12-21): the introllm book's `study-techniques` session
   excluded as `instructor-side` "a teaching method or a tool whose effect
   is not that of one of the seven ways of studying (assessment design,
   feedback alone, …)", and so discarded feedback studies; feedback was
   found to be a missing theme only later, by a word search. Narrow such a criterion or drop it.
4. **A criterion about what a paper reports** (no control group, no
   measured outcome) is never applied from an abstract's silence: the
   study is kept for a full-text check (agent-screening.md, rule 4a), and
   one whose full text cannot be obtained is discarded as `no-fulltext`
   (built-in meaning: the claim is about what a paper reports, the
   abstract does not settle it, and no full text could be obtained), not
   by the criterion.
5. Declare the expected themes, if any (section 5).
6. Screen, **through scholar**: `scholar llm classify`, or agents whose
   verdicts the writer enters with `sessions decide --source agent
   --verdicts-file` (agent-screening.md). A screen outside scholar (a
   script of one's own that calls a model) needs the user's approval; it
   can make sense when its tokens come from another budget. Its verdicts
   still enter the session: `sessions decide --source llm --by <model>
   --verdicts-file F` records the model. Scholar stores no prompt with
   such decisions, so keep the prompt file beside the report and quote it
   in the method. The case: the introllm book's `study-techniques`
   session had its 4,450 tier-1 records with an abstract screened outside
   scholar, with a brief of its own ("Use an existing theme when it fits,
   otherwise coin one"), and the screener coined one theme, for a single
   work (its report and progress file, 2026-12-21).

## 4. The research context says what is of interest

The author's rule (2026-12-21): "Basically the model should define themes
as they discover them. But that that is interesting must come from the
research context for the session."

So the research context carries, besides the question and the criteria
with their tags, a paragraph on **what the review is interested in**: the
aspects of a paper that deserve a theme (for example mechanisms,
mitigations, populations, outcomes measured without the tool).

- **Write the interests as questions** ("Which techniques do students
  use, and which work best for whom?"), not as a list of themes.
- **Neither the question nor the context limits the scope to the
  expected themes** (nor do the queries, section 5). The
  `study-techniques` session's context kept only the seven ways of
  studying it named, and so closed the scope to them. Expected themes are
  declared as labels (section 5), not written into the context.

The author edits the context with `scholar llm context S --edit` (an
editor); an agent sets it as text, since it may open no editor:

```bash
scholar llm context S "$(cat <slug>-context.txt)"   # keep the file beside the report
scholar llm context S                               # print it, e.g. for a screener's brief
```

## 5. Themes: expected and coined

**Expected themes may be declared before the screen, but never as the
whole list.** Declare each with its meaning (`sessions labels S define
TAG "…" --kind theme`); the classifier offers a declared label even
before a decision carries it (`offered_labels` in `llm_review.nw`).
Example: the seven study techniques. Declaring them is good, but the
screen stays open to others: a technique nobody thought of may be the one
that works best.

**An open question needs open queries as well as an open context.**
Rescreening cannot recover what the search never fetched. At least one
query per concept requires only the open subject (any way of studying),
never an expected theme; queries that name the expected themes come in
addition to it. This is the rule "Require the subject, never the finding"
(SKILL.md; appendix guide, "What a query may require": one bare query, no
list of kinds) applied to themes: a required group of expected themes is
a list of kinds. The case (2026-12-21): in the `study-techniques`
session, 15 of the 16 queries named one of the expected techniques or
learners' judgements, and only one (S7, "study strategies" and similar) was
general, so a technique nobody thought of was mostly never fetched.

**The coining rule.** A keep gets a theme for **each aspect of interest it
shows**: an existing theme where one names that aspect, and a new theme
for every aspect that no theme names, even when another theme fits the
paper. From then on the new theme is reused. Themes go on keeps (the agent
brief's "Themes (keeps only)").

**Few coined themes in a large screen is a warning sign**: the screener
treated the list as closed (the `study-techniques` case: one theme coined
in 4,450 records, and dropped). Count the themes coined against the
records screened, after a classifier run too (below), and when they are
few, read a sample of keeps for aspects no theme names.

**The classifier.** The tags already used in the session are the
vocabulary; a tag the model invents is dropped with a warning unless
`--allow-new-tags`. Such a tag has no kind and no meaning: `sessions
labels S` lists it under "Kind not declared" with the kind its use
suggests; define it (`define TAG "…" --kind theme`). With tools (the
default) the model may also propose a label with its kind and meaning
(`define_label`); a proposal is no reason to keep or discard until the
author accepts it. `sessions labels S` lists the proposals; `accept
LABEL`, `define LABEL "…"` to reword, `reject LABEL` (never proposed
again).

**Until scholar #872 is fixed, `--allow-new-tags` makes every listed tag
a closed list.** Its prompt says "Prefer tags from the lists above,
exactly as written; add a new tag only when none of them fits" whenever
any tag is listed (`llm_review.nw`:1482-1491), and "Create new tags only
when existing ones don't fit" (:1614): a new tag only when no listed tag
fits the paper, not one per aspect. The list always has tags: the
categories, the declared labels (`offered_labels`), and the tags already
on visible keeps (`_collect_available_tags`, :4816, passed at :2737), so
themes coined in one run become the closed list of the next. Declaring
no themes does not avoid it. So, until #872:

- an exploratory review prefers agent screeners briefed with the
  per-aspect wording (agent-screening.md, section 4);
- after every classify run, count the themes it coined against the
  records it screened and read a sample of its keeps for aspects no
  theme names (the warning sign above); add what is missing as a late
  theme (below).

**An agent screener.** The brief lists the themes so far, expected and
coined, with their meanings, says they are not the whole list, and gives
the coining rule (agent-screening.md, section 4): a new theme goes in TAGS
after the category, and its meaning in the reply. The writer defines it
`--kind theme` before `decide --strict`, which refuses a label the
glossary lacks.

**Merging themes is the agent's job.** Screeners working in parallel coin
near-duplicates, and so does the classifier with `--allow-new-tags` (the
agent merged the variants in the introllm book's `ai-practice` and
`ai-offloading` sessions, 2026-12-21); merging them is fine.
Merge an agent screener's in the verdicts files before writing. For those
already in the session, no command renames, merges or splits a label yet
(scholar #823, open): record each merge in the session as the meanings,
`sessions labels S define VARIANT "Merged into THEME: …" --kind theme`,
and take the variants together in the analysis.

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
the method which themes were declared before the screen, which were
coined during it, which were merged, and how earlier keeps were revisited.

## 6. A theme-oriented question and its report

An exploratory question (section 1) asks what the literature shows about
a topic and how the parts relate, rather than whether one claim holds:
"What does research show about X, and how do the findings relate?" It is
answered by analysing the themes rather than only by sub-questions
answered one at a time; the themes are declared or coined as section 5
says. A claim-backing chapter may hold one theme-oriented sub-question;
the rest of the appendix guide's skeleton stays. A hypothesis-testing
question with themes keeps the skeleton and uses the themes in its
results and discussion to explain where the studies disagree.

In the chapter (appendix guide, "One chapter per backed claim"):

- **Method**: everything the skeleton asks, plus how the themes arose:
  the research context's sentence on what is of interest (quoted), which
  themes were expected and declared, who coined the others (the
  classifier, which agents) and how many, how near-duplicates were merged
  and late themes revisited, how each exclusion criterion was checked
  against the interests, who screened (scholar's classifier, agents, or a
  screen outside scholar the user approved, with its model and prompt), and who grouped the themes and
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
says, whoever or whatever drafted the prose (section 9). A report beside
the chapter lists the themes with their meanings and paper counts.

## 7. Who does the analysis

**By default the agent that writes the deliverable** (a book chapter, an
appendix, a report) groups the themes, analyses them and writes the
synthesis itself, by the route of section 8, and runs neither `llm themes`
nor `llm synthesize` (the author, 2026-12-21: "in works such as that of the
introagents book session, the agent works to do all the analysis and
synthesis. So it doesn't have to use `llm themes` nor `llm synthesize`.").
`llm synthesize` is a user's quick model synthesis, not the agent's path:
the agent does not run it to draft its own analysis either.

The user may instead do the analysis in scholar with the tools of section
9. **Ask the user only when it is unclear who does the analysis**: whether
they will run `scholar llm themes S` themselves (the agent then works from
the saved grouping, and runs `llm synthesize` only with `--dry-run` until
the user approves the cost), or the agent does the work.

## 8. The agent's route: export, read, write

1. **Export the session** and take each theme's kept papers. No scholar
   command extracts them yet: scholar #865 (`sessions export --limit
   PATTERN`, open on 2026-12-21); when it ships, use it with the TUI's
   pattern, `sessions export S -f csv --limit '~s kept ~Y ^THEME$'`
   (section 9), and update this step. Until then, `sessions export S -f csv -o OUT` writes `OUT.csv`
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
   `scholar pdf fetch --text`, `scholar pdf quote`) as needed, and at
   least a sample of them before writing a word about the theme. Write
   the section from the sources opened, two-sidedly within the theme
   (supports and qualifies), each load-bearing finding verified per the
   protocol's step 4 with a provenance block.
4. **Add every cited work to the session.** A work the deliverable cites
   that the session lacks (met while reading, cited by a paper) goes in
   with how it was found: `scholar sessions add S --doi D --found-via
   "<how>"` (cookbook, "What a search missed"), and is decided like any
   other.
5. **Write how the themes relate** and the conclusion (section 6).

## 9. The user's tools: `llm themes` and `llm synthesize`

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

## 10. Checklist

- [ ] The kind of review settled by the question: exploratory (themes are the result) or hypothesis-testing (the verdict is; themes optional)
- [ ] Research context written, with what the review is interested in as questions; neither it nor the question limits the scope to the expected themes
- [ ] Every criterion declared with its kind and meaning before the screen (`no-abstract` too); `sessions labels S --undefined` exits 0; no exclusion criterion swallows a theme; a criterion about what a paper reports never applied from an abstract's silence (`no-fulltext` when the text cannot be had)
- [ ] Screened through scholar (`llm classify` or agents via `sessions decide`); a screen outside it only with the user's approval, its verdicts in the session and its model and prompt recorded
- [ ] At least one query per concept requires only the open subject, never an expected theme; queries naming expected themes come beside it
- [ ] Expected themes, if declared, never the whole list; a theme coined for each aspect no theme names (not only when none fits); few coined themes in a large screen investigated; until #872 an exploratory review screened by agents briefed per aspect, and after every classify run the coined themes counted and a sample of keeps read
- [ ] Every theme defined `--kind theme` with a meaning (or a model's proposal accepted); near-duplicates merged by the agent, merges recorded as meanings (#823); late themes revisited
- [ ] `sessions check-rules S` lists nothing; no label without a kind on keeps or discards
- [ ] Who does the analysis is settled (by default the agent; ask only when unclear); an agent groups and analyses from the export and the papers it read, without `llm themes` or `llm synthesize`
- [ ] A sample of each theme's papers read before writing about it; every cited work in the session (`sessions add`)
- [ ] The report lists the themes with their meanings and paper counts
- [ ] Results per theme: meaning, papers cited, findings with design, population and measure, agreement and disagreement; a section on how the themes relate; conclusion answers the question
- [ ] If the user ran `llm synthesize`: `--dry-run` cost approved first; its prose treated as a draft, every finding verified and in the bib with provenance
