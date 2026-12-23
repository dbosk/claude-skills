# Agent screening of search records

How AI agents screen the records of a `scholar` session, and how their
work is checked before it counts. Scholar's own checks (`sessions decide
--dry-run --strict`, scholar #562) do the batch checks; this file is the
procedure around them.

## Contents

1. When
2. Before screening
3. Batches
4. The brief (template)
5. Check every batch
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
scholar sessions decide S --source agent --by <screener-name> \
    --verdicts-file <base>-001.verdicts.tsv --sheet <base>-001.tsv --strict
    # lines: ID<TAB>kept|discarded<TAB>TAGS<TAB>REASON<TAB>CONFIDENCE (section 4)
```

- Never edit a session's JSON and never call scholar's Python API.
- **By default agents screen through `scholar mcp --decide`**
  (`agents-with-tools.md`), which gives them the labels, examples and full
  texts and checks every verdict as below. The context, labels, enriching,
  rules, second screen and spot checks of this file hold there too; the
  sheets, the verdicts files and the writer are the other way, for the cases
  named there.
- With sheets, one writer per session: screeners only read a batch and write a sheet;
  one agent (the writer) runs every `sessions decide`.
- Name every screener with `--by`, so each decision says which agent
  made it.

## 2. Before screening

- Set the research context, then define the labels before the first
  batch, each with its kind (`themes-and-synthesis.md`, sections 2-5):
  every category for this review's claim and every exclusion criterion
  (`scholar sessions labels S define TAG "meaning" --kind
  inclusion|exclusion`, or `--from FILE --kind …`); `scholar sessions
  labels S --undefined` must exit 0. Declare `no-abstract` too (`--kind
  exclusion`): a former default without a kind, a discard resting on it
  alone is refused. Check every exclusion criterion against what the
  review is interested in: none may swallow a theme. Expected themes may
  be defined (`--kind theme`), but they are never the whole list:
  screeners coin a theme for each aspect no theme names (brief,
  "Themes"). `--strict` refuses a batch with a label the
  session's glossary lacks (exit 2), and every decision is refused that
  breaks the rules of the kinds (a keep needs an inclusion label and no
  exclusion label, a discard an exclusion label). A tag a screener
  proposes that the session lacks comes with a meaning in its reply; the
  writer defines it with its kind (a new theme `--kind theme`) before
  deciding the batch, merging near-duplicates from parallel screeners
  first. After the batches, `scholar sessions check-rules S` lists
  nothing.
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
  `--sheet` needs it.

## 3. Batches

- **At most 100 records per screener.** Observed in this skill's runs
  (2026-11): in one run, three of four batches of about 365 rows came back
  with defaulted rows (one verdict, one shared reason, a flat
  confidence), and none of about 125 batches of 100 or fewer did; in
  another run, eight consecutive batches of 100, out of 194, still came
  back with one generic reason on 53 to 93 rows each. Smaller batches
  helped there; only the checks of section 5 tell.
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

Category -> verdict: supports-claim, qualifies-claim -> kept;
adjacent-subtopic, off-topic-false-hit -> discarded. A record that bears
on the claim and meets an exclusion criterion -> discarded, with
bears-on-claim in place of a category (rule 4). No category only under
rules 3 and 4.
Exclusion tags (every discard gets exactly one): <tags>, no-abstract.
Themes (keeps only): <theme = meaning, ...; "none yet" at the start>.
These themes are not the whole list.
What the review is interested in (from the research context): <sentence>.
A kept record gets a theme for each aspect of that interest it shows: an
existing theme where one names that aspect, and a new one you name (two
or three words, lower case, hyphens) and define in your reply for every
aspect no theme names, even when another theme fits the record. No theme
is fine.

Rules
1. Judge only from the record's title, year, venue and abstract. Nothing
   from memory: if the abstract does not say it, the paper does not.
2. Read every record yourself. No title rules, no keyword filters, no
   script that sorts or decides records; a script may only read the batch
   and check your file.
3. A record without an abstract: decide from the title only where the
   title places it in another field (tags off-topic-false-hit,no-abstract).
   Otherwise discard it with the tag no-abstract alone, no category;
   such records go on a look-up list. A title
   on the claim's subject is never called adjacent-subtopic: a venue or
   a title that "gives no sign" of evidence is no finding. Never keep a
   record without an abstract. Its reason starts "no abstract; title:
   ..." and then says why the title places it in another field or on
   the subject; the title alone is not a reason.
4. A record that bears on the claim but meets an exclusion criterion is
   discarded with the tags CRITERION,bears-on-claim and no category;
   its reason says what it bears on, in which
   direction, and why it is excluded. Never write supports-claim or
   qualifies-claim on a discard, and never bears-on-claim on a record
   without an abstract (rule 3).
4a. These criteria are about what the paper reports: <tags>. Apply one
   only when the abstract says so, never because the abstract does not
   mention it. A study on the claim's subject whose abstract is silent
   is kept, with no exclusion, its reason starting "full text needed: ..."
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

Output: <output path>, tab-separated, no header line. First the
batch's own line, copied: # batch: <batch id>
Then one line per record, in batch order, five columns:
ID  VERDICT  TAGS  REASON  CONFIDENCE
VERDICT is kept or discarded. TAGS are comma-separated, no spaces: the
category first, then the exclusion (discarded) or the themes (kept),
each its own tag;
rule 3 gives no-abstract alone or off-topic-false-hit,no-abstract;
rule 4 gives CRITERION,bears-on-claim. Check that every id appears once.
Batch: <batch path> (a screen sheet: # lines, then a tab-separated
header id, title, year, venue, abstract and one record per line).
Reply with one line: the output path, the row count, the counts per
verdict and category, any id you left out or found hard to call, and
any tag you used that is not listed above, with its meaning.
```

An output file then reads (columns separated by tabs):

```
# batch: e5146393-001
doi:10.5555/t-1	kept	supports-claim,retention	The abstract reports that "pair programming improved course retention" among novices.	0.9
doi:10.5555/t-2	discarded	off-topic-false-hit	About "consensus protocols for permissioned blockchains", not programming education.	0.95
doi:10.5555/t-3	discarded	not-students,bears-on-claim	Bears on pairing, but "students were not studied", so it meets the student-population criterion.	0.8
```

This is the layout `sessions decide --verdicts-file` reads (and
`sessions screen --verdicts-file`): no header line (scholar refuses one
as a bad line), `kept`/`discarded` (not keep/discard), the confidence
in the fifth column. The example passed `--dry-run --strict` against
its sheet in a scratch session (scholar 7c5e520, 2026-12-09).

## 5. Check every batch

Before anything is written to the session, the writer runs scholar's
checks on the screener's file against its sheet, writing nothing:

```bash
scholar sessions decide S --source agent --by <screener-name> \
    --verdicts-file <base>-001.verdicts.tsv --sheet <base>-001.tsv --dry-run --strict
```

`--dry-run` runs every check with the exit code the real run would give;
`--strict` turns every finding into a refusal (exit 2, nothing saved).
Checked (`sessions decide --help`, scholar 7c5e520):

- **The file:** `kept`/`discarded`, a confidence in 0-1, a reason with
  a letter or digit that is no placeholder (TODO, TBD, N/A, ...) and no
  shifted column. A bad line aborts the file (exit 2) before the
  other checks.
- **The sheet:** every row answered once, in the sheet's order, no id
  that is not on the sheet.
- **Categories:** one per line once the session or the file uses them;
  it must fit the verdict (a discard never supports-claim or
  qualifies-claim, a keep never off-topic-false-hit); `bears-on-claim`
  only on a discard, beside a criterion, without a category, and not
  beside `no-abstract` or `insufficient-information`.
- **Labels:** every tag defined in the session's glossary (section 2).
- **Quotes:** every quote of three or more words is in that record's
  own title or abstract; a miss is classed `mixup`, `paraphrase` or
  `unsupported`.
- **The batch as a whole:** a reason shared by 10 or more records with
  different titles, also once each row's own id and a run of 75% or
  more of its title's words are taken out (so "subject is <title>."
  counts as one reason); more than 5 consecutive rows with one verdict
  and near-identical reasons; one confidence on every row of 20 or
  more.
- **Abstracts:** a verdict on a record with no abstract and no
  completed lookup refuses the batch (exit 1, also on a dry run) and
  prints the `scholar enrich` line to run.

Then:

- **Shared or templated reasons, runs, flat confidence, missing rows:**
  re-screen the batch (or the rows named) with a fresh screener. Never
  patch the defaulted rows by hand.
- **Quote `paraphrase`:** drop the quote marks (the reason stays,
  unquoted); never keep an inexact quote.
- **Quote `mixup`** (the words are another row's): re-screen those rows.
- **Quote `unsupported`:** re-screen the row.
- **Undefined label:** define it (section 2) or ask the screener to use
  a defined one.
- Check the repaired file again; log every repair (row, what, why).

**What scholar checks less strictly than the brief.** Run this line on
each file as well:

```bash
F=<base>-001.verdicts.tsv
awk -F'\t' '$2=="kept" && $3 ~ /(^|,)adjacent-subtopic(,|$)/' "$F"
```

It must print nothing: scholar lets `adjacent-subtopic` stand on a keep
(a neighbouring work kept as context), while the brief's mapping makes
it a discard. Since scholar #595 the batch check itself reports a keep
labelled `off-topic-false-hit`, `no-abstract`,
`insufficient-information` or `bears-on-claim`
(`exclusion-label-on-keep`), and a batch of 20 rated rows or more whose
commonest confidence is below 0.9 on more than 60% of them
(`dominant-confidence`; the defaulted batches of this skill's runs sat
at 0.6-0.7 on most rows, while plainly off-topic batches legitimately
sit at 0.9-0.95). Re-screen what either finding names. Scholar's
limit for a shared reason is 10 records (calibrated on copies of nine
sessions: honest reasons were shared by at most 7 records, defaulted
ones by 13 or more; `doc/agents/decision-checks.md` in scholar).

**Templated reasons, the proportionate rule** (the author, 2026-11-20;
scholar applies it since #562). A templated group, rows whose reasons
are one reason once their own titles and ids are taken out, is noted,
not refused, when every row in it is either a discard with category
adjacent-subtopic or off-topic-false-hit and confidence 0.9 or more,
or a `no-abstract` discard of a record that has no abstract, **and**
the group's confidences vary: two values or more, the commonest on at
most 90% of its rows, **and** the group covers at most half of a batch
of 20 rows or more. A templated row with lower confidence, a
bears-on-claim row or a keep is refused, and so is a group with one
confidence throughout or one that is "mostly one template"; the
refusal names the rows to re-screen.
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
whatever its confidences say (the author, 2026-11-27). Read every
"Noted" line too: it gives the group's counts.

**What is stored is checked too.** `scholar sessions check-batches S`
(read-only) looks for shared reasons across what a session already
holds, where many batches are merged, and for flat confidence per
stored batch id.

## 6. Write the decisions

Once the dry run passes, run the same command without `--dry-run`:

```bash
scholar sessions decide S --source agent --by <screener-name> \
    --verdicts-file <base>-001.verdicts.tsv --sheet <base>-001.tsv --strict
```

Keep the sheet's `# batch: ID` line at the top of the file: scholar
stores the batch id with each decision, and `sessions reset --batch ID`
selects a bad batch's decisions. The author confirms
or changes a whole sheet the same way with `--source human --by NAME`: a
row without a reason (empty or `-`) on an unreviewed agent decision
confirms it and keeps the agent's reason; a reason given is stored with
the review (`human_reason`).

Without a verdicts file, `decide` applies status, tags and `-c` to a
whole reasons file, so split each checked file into one file per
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
screener's file says the same with the tags `<criterion>,bears-on-claim`
(rule 4).
`sessions show` then gives "Excluded although bearing on the claim: N",
and the audit table, `--bearing-only` and the tier-sample counts include
those records. Records stored under the earlier rule (a bearing category
beside an exclusion on a discard) stay as they are and are counted with
them.

**What scholar does not enforce.** scholar lets `adjacent-subtopic` stand
on a keep as well as on a discard (a neighbouring work kept as context).
The brief's mapping is stricter (adjacent-subtopic is a discard), so
the `awk` line of section 5 is what catches such a row from an agent
(scholar #595 reports the other exclusion labels on a keep itself);
run it on every batch. A classifier (`llm classify`) is checked against scholar's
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
the text. One whose full text cannot be obtained is discarded as
`no-fulltext`, never by the criterion. Too many to read: appendix guide,
"Exclusion criteria", "A criterion about what a paper reports needs the
paper".

## 8. Check the screen

- **Blind second screen.** A second screener gets the same brief and the
  same records, without the first verdicts. Say only that: a sample drawn
  from the discards tells the screener the likely verdict by
  construction, so the second screen is blind to the first verdicts, not
  to the selection. Its file goes in with `scholar sessions screen S --as
  agent --by NAME --blind --verdicts-file F --sheet SHEET --dry-run
  --strict` (then without `--dry-run`), stored beside the decisions.
- **A blind screener reading with `scholar llm ask`** passes `--by NAME`
  (its own screener name: the hiding rule of `sessions decide -i --by
  NAME`, so an unreviewed machine verdict is told only once NAME has
  screened the paper or seen its verdicts) or `--without-decision` (the
  stored decision left out entirely: the choice for a blind screen).
  Without either, `llm ask` puts a decided paper's verdict, reason and
  the classifier's passages in the prompt. Add `--read-only` when the
  screener must not write into the session: by default the model's label
  proposals and notes for the author are saved there (`scholar sessions
  labels S` lists them; `accept`, `reject`, `dismiss`).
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

Installed (scholar main 7c5e520, checked with `--help` on 2026-12-09):
the quote check in `sessions decide` (#256), `sessions set-abstract`
(#258), doubtful abstracts flagged by enrich (#287), the batch checks
with `--strict` and `--dry-run` (#291), the count of decisions made
without an abstract (#293), and screen sheets in batches with batch ids
(`--batch-size`, `# batch:`, `decide --batch`, `reset --batch`) and the
screening tiers (`--top`, `--min-providers`, `--rest-sample`,
`sessions tier-sample`), `decide --verdicts-file` with
`--source human --reason` (#347), and the checks that replaced the
skill's former batch validator (#562: templated reasons, runs,
quote-miss classes, labels against the glossary, the sheet's order).
`llm ask --by`/`--without-decision` (#582) and `--read-only` (#583)
serve the blind screen of section 8. An older install lacks some of
these: check its `--help`.
