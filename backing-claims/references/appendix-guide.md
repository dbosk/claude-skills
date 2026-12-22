# The backing appendix as a short, reproducible paper

The appendix is read by people who do not have the repository: students,
reviewers, colleagues, the author in five years. Everything they need to
judge the claim and to redo the search must be **in the compiled text**.
Everything only the author needs — file paths, session exports, bib
provenance fields — goes into **source comments**, never into the PDF.

The appendix is written in the document's language: its headings,
captions and the hit-list table (`--lang`) follow the text around it.
Many quoted examples below come from Swedish course decks, where the
author's review comments were made; they illustrate the rule, not the
language. The templates are English. A didactic deck's house style
gives the headings and the caption per language (`didactic-decks`,
`references/house-style-sv.md` and `house-style-en.md`). File and
directory names are English in a new document (`literature-search/`;
older decks keep `litteratursokning/`).

## One chapter per backed claim, each a mini-paper

1. **Intro** — point (`\cref`) to the main-text passage that makes the
   claim; state the claim **with its attribution cited at first mention**
   ("… principen DRY, efter Hunt och Thomas\autocite{HuntThomas1999}");
   pose the research question as a question about the *fact*, not about a
   reference; say what strength is being tested ("en risk, inte alltid
   fel"). Split mixed claims: origin (known-item) vs establishment
   (two-sided review).
2. **Method** — reproducible from the text alone: search date, tool,
   databases and their health that day, and a **query × database × hits
   table** (template below), its cells copied from `scholar sessions
   show`, where a failed search reads `failed (reason)`: such a cell is
   *failed*, never 0. Say which items were retrieved as known
   documents, why that is the right method for them (a pre-DOI journal,
   DOI-less proceedings, a book) and how each was verified (full text;
   OCR of a scan; abstract only). Session names, export paths and bib
   details are for the author: `%` comments, never the compiled text.
   The method also states, each in a sentence or two:
   - **when** each database answered: the search dates from `sessions
     show` (a cache hit carries its original fetch date), as the caption's
     "Searched A to B." gives them. PRISMA-S item 13: "For each search
     strategy, provide the date when the last search occurred."
   - **which search** a database ran when it has several: Semantic
     Scholar's bulk search (title and abstract, stemmed) or its relevance
     search (`s2 (via bulk)` in `sessions show`; cookbook, "Providers and
     keys").
   - **deduplication** (PRISMA-S item 16: "Describe the processes and any
     software used to deduplicate records from multiple database
     searches and other information sources."): scholar deduplicates a
     search's results (`search --dedup`, the default): copies with one
     id (DOI, else a title-and-author hash) merge, the richest copy as
     base, DOI-less copies only when their years are at most one apart;
     a DOI-less copy folds into the DOI copy of the same work; a
     preprint and its published version collapse onto the published
     one when the match is unambiguous. Copies that reach a session from different searches are listed
     by `sessions show` and folded by `sessions reconcile`; copies
     decided differently are settled by hand (say how many). Cite
     PRISMA-S (Rethlefsen et al., *Systematic Reviews* 10:39, 2021,
     doi:10.1186/s13643-020-01542-z) where the method follows it.
   - **who screened** (see "Who screened" below).
3. **Results**, one paragraph per sub-question — origin, establishment,
   criticism — or, for a theme-oriented question, one section per theme
   and one on how the themes relate, which the agent writing the chapter
   groups and analyses itself from the session's export and the papers it
   reads (`themes-and-synthesis.md`, sections 6-8) — every source cited with a full reference (footnote
   citation in verbose styles) and a verbatim quote with locator for the
   load-bearing ones. **Corroborating sources are cited here with a
   one-clause finding each**, not summarised as "six further studies
   agree, see the export".
4. **Discussion and limitations** — facts about the data and the tools: a
   dead provider, hit caps, a database's implicit AND, a phrase that is
   unindexed, a source available only in abstract, an inferred page
   number, an edition that could not be obtained. Not the author's earlier
   attempts (see "Redo, don't narrate"). Written plainly; a limitation
   stated is not a weakness of the appendix.
5. **Conclusion** — first sentence answers the research question ("Ja på
   båda frågorna, med ett förbehåll: …"); then the caveats and what they
   mean for how the claim is used in the main text.
6. **Future work** (Swedish decks: `\section{Fortsatt arbete}`) — two
   halves, one to three short paragraphs, no new searches: (a) what *this*
   search left undone — providers that were down or quota-limited, sources
   read only at abstract level (cite them), sources found but not obtained
   (name them, DOI in a footnote), queries that could not be run; and (b)
   what the *field* lacks for a surer answer — the population never
   studied (e.g. Python novices), the sub-claim nobody tested, the kind of
   study that would settle it (controlled experiment, replication,
   longitudinal), and one sentence on how the main text would change if
   that study came out either way. This is the chapter's to-do list; it
   turns "with reservations" into work someone can pick up.
7. **Hit list** — the classified session as a `longtable` at the end of
   the chapter (`\input{…-full}`), so the reader can audit the screening,
   not only the winners. When a topic-driven search returns thousands of
   records, list the rows that *bear on the claim* — kept (cited, with
   `--cited-from`), supporting, qualifying/contradicting — and give the adjacent and off-topic
   records as counts in the caption (`scholar sessions export … -f table
   --bearing-only`);
   the per-query totals are in the query table and the full record is in
   the session export named in the author block. When even the bearing rows
   would fill tens of pages, print only the works read and give the URL of
   the full list ("A very large session: the list as a file"). The
   chapter's argument ends at the conclusion; the table is audit data
   after it.

A short chapter (known-item verification plus a light counter-search)
keeps the same skeleton as `\paragraph`s; a long one uses `\section`s.

## Pointing at the appendix from the text

The appendix is only reachable if the main text points at it, and the pointer
is part of the claim, not an afterthought.

- **At the claim, once, as a footnote** (author, 2026-09-20: "Make it a
  rule to put those statements in a footnote"). The claim itself stays in
  the running text, stated at the strength the appendix supports; the
  sentence saying where the backing lives and what it answers ("Det
  vetenskapliga underlaget finns i \cref{app:dry} …" or, across decks,
  "… i föreläsningen \emph{Funktioner}, bilaga B") is a `\footnote`
  anchored right after the claim — never a sentence of the body, and never
  a trailing sentence further down, which reads as a note about the
  document rather than a warrant. One footnote per appendix per
  paragraph. (Before 2026-09-20 the pointer stood in the body as a
  parenthesis or clause; decks written that way are converted when next
  revised.)

- **A qualification goes in the pointer footnote.** When a backed claim
  comes with a qualification (the guide as a whole is not backed, the
  attribution cannot be verified), the running text keeps the claim at
  the strength the appendix supports, and the qualification moves into
  the appendix-pointer footnote, which follows the citation directly
  (author, 2026-09-23, first for PEP 8 — "Move to footnote 8, let
  footnote 8 follow immediately on 7" — then for KISS: "should follow the
  same pattern").

- **Say what the appendix answers.** "Se \cref{app:dry}" tells the reader
  nothing about whether to go there. Name the question the chapter settles:

  ```latex
  % vague
  Följ DRY-principen.\autocite{HuntThomas1999}  Underlaget finns i \cref{app:dry}.
  % says what is there
  Principen kommer från Hunt och Thomas\autocite{HuntThomas1999}, och risken
  den varnar för är verklig när kopior ändras olika --- \cref{app:dry} redovisar
  både var principen kommer ifrån och om den håller, med sina förbehåll.
  ```

- **Name the claim the pointer serves** when a paragraph carries several
  ("det vetenskapliga underlaget för DRY … finns i …"), and **cite a
  measured claim where it stands** — "erfarna utvecklare är mätbart oense
  om den\autocite{…}" keeps its sources in the sentence even though the
  appendix pointer follows a sentence later (the author's "Ref!" beside
  the clause, 2026-09-15).

- **State the claim at the strength the appendix supports.** The pointer makes
  the two checkable against each other: if the conclusion was "a risk, not an
  absolute rule", the sentence carrying the pointer may not say "always".
  Weakening the prose is the fix, not weakening the appendix.

- **`\cref` cannot cross documents.** When the backing lives in a *different*
  document (the claim was backed there and is reused here — see
  `provenance-format.md`), name the document and the appendix letter in words:
  "det vetenskapliga underlaget finns i föreläsningen \emph{Funktioner},
  bilaga~B". A dangling `\cref` to another document's label prints `??`.

- **A reused pointer states the finding, not the reuse.** When the
  backing lives in another document, the footnote says what that
  appendix found, same as "Say what the appendix answers" above — never
  that this material chose not to repeat the search: the author struck
  "Vi återanvänder svaret här i stället för att pröva det på nytt."
  (2026-09-29).

- **Point only backwards** (author, 2026-09-22: "We should only refer to
  appendices in previous notes or the current one"). In a series read in
  order (a course's lecture and tutorial notes), a pointer may name the
  current document or one the reader has already met, never one that
  comes later. When a later document holds the backing, **move the
  chapter to the first document that makes the claim** (with its
  provenance blocks, bibliography entries and hit-list tables), and let
  the document it came from point back to it. The order is the reading
  order the course's `CLAUDE.md` defines; check it for every cross-document
  pointer, including those in tables of Bilaga A.

## Rules the appendix must satisfy

### Self-contained

- Every work the text relies on is cited; a name in the prose ("efter Hunt
  och Thomas") carries a citation the first time it appears.
- URLs of sources go into bib entries or footnotes, never inline in prose
  as `\texttt{…}`. A publisher excerpt or an author's copy that was
  actually read gets a bib entry (edition, URL, urldate) and is cited.
- **No export paths, no bib file names, no CSV column names, no session
  names in the text.** The one exception is the public URL of the full
  list of records of a very large session, in a footnote ("A very large
  session: the list as a file"). Everything the *author* needs to verify and
  reproduce the chapter goes in one `%` block per chapter, placed above
  the query table (and repeated in short above the `\input` of the
  hit-list table) and in the bib provenance blocks. The block is
  complete when a future author can redo the search and rebuild the
  tables from it alone:

  ```latex
  % Author's note (verification and reproduction):
  %   scholar session : dry-principle
  %   exports         : literature-search/dry-principle.{csv,bib,tex}
  %   searched        : 2026-09-02; providers openalex dblp wos scopus ieee
  %                     (s2: key rejected, HTTP 403 -- absent; dblp:
  %                     failed, anti-bot page, every query)
  %   classification  : scholar llm context + llm classify --no-examples,
  %                     model github_copilot/gpt-5.4; 53 human overrides via
  %                     scholar sessions decide --source human (read: every
  %                     qualifies row, every row < 0.7)
  %   sample          : scholar llm sample dry-principle --discarded -n 50
  %                     --seed 20260902; --report: 3 of 50 changed
  %   hit-list table  : scholar sessions export dry-principle -f table
  %                     --bearing-only --lang en --label search-dry
  %                     --track "The DRY principle"
  %                     --theme clones-faults="..." ...
  %                     -o literature-search/dry-principle-full
  %   provenance      : ltnotes.bib, keys HuntThomas1999 ThomasHunt2019
  %                     Juergens2009Clones ... (CLAIM/FOUND-VIA/QUOTE/VERIFIED)
  \input{literature-search/dry-principle-full}
  ```

  The compiled text may say, once, in the general method chapter, that
  each source's provenance is recorded in the bibliography's source file
  with fixed fields — and explain the fields there.

### One method chapter across a collection

In a collection of decks (a course, a book), Chapter A's generic
description — turning the claim into a question, choosing the right kind
of source, searching so you can be wrong, reading in full text, drawing
the hedged conclusion — is written in full once, in the first deck in
reading order. Every later deck's Chapter A keeps its opening, its
summary of that deck's claims as questions with answers and where each is
answered, and anything specific to the deck, and replaces the generic
sections with one paragraph pointing at the first deck's Chapter A and
saying what it describes (author, 2026-09-28: "shorten appendix A: I like
that it summarizes the questions and answers for that chapter (the other
appendices), so we can keep that part").

### The method names its sources

A method section that says the sources come from an earlier review ("hämtade
ur en systematisk genomgång … som kursens lärare gjort") cites that review
(`\parencite{<key>}` with its own provenance block), or the appendix's whole
method rests on a work the reader cannot reach (the author's "Ref to that
study.", 2026-09-16).

### Same queries, all providers

Run **every** query — support and counter — on the **same full set of
live providers** (`scholar providers check` first). When a provider needs
field syntax (WoS `TS=`, Scopus `TITLE-ABS-KEY`), translate the *same*
keywords into it; never one keyword set on WoS and a different one on
Scopus. The query table makes this auditable: a row is a query, the
columns are providers, the cells are hit counts — or a mark for a search
that failed or was not run there, which the caption explains. A failed
search is never written as 0: scholar records it as `failed (reason)`
(`sessions show`, the CSV's `# Results:` line), and that is what the cell
reports.

**Failed and incomplete cells are run again before the screen**, not
only reported after it: a quota resets, a provider that refused a long
query takes it in two halves, a tunnel comes back. Read `sessions show`
when the last query has run and repeat every cell marked `failed`,
`skipped` or `incomplete` that is not a dead provider: `scholar sessions
retry <s> --dry-run` lists them, `scholar sessions retry <s>
[--incomplete]` runs them again from their stored lines; retire a dead
provider's cells (`sessions retire-search`). A cell that stays
failed is then a fact about the provider, stated in the limitations.
Observed 2026-12-01: of 54 cells of one search, 12 had failed (one
provider dead for all nine queries, one out of quota for three) and two
were incomplete, one of them holding 4,925 of 6,132 records; the screen
was run on what there was, and none was repeated. scholar now says so
on stderr when a screen starts with such cells left.

### Provider quirks that fake a negative

- **Test a zero before recording it.** A cell of 0 is only a negative if
  the provider can answer that kind of query at all: send that same
  provider one query known to match (a known study's title words in the
  same syntax and filters) and record its count beside the zero. A provider
  that returns nothing for the known query too has failed, whatever it
  reported; the cell is *failed*, not 0. Practice in the MFA review
  (2026-11-18); the quirks below are the reasons a zero can lie.
- **DBLP** has answered every API request with an anti-bot (Anubis)
  page since September 2026; scholar records each such search as
  `failed (non-JSON response (HTTP 200, text/html))` and `providers check`
  fails on it. Record DBLP as unavailable — in the method, the query
  table's DBLP column and the limitations — never as a column of zeros.
  When it answers, it indexes titles only and applies an implicit AND
  (keep queries to two or three terms), and a throttled DBLP answers *zero
  with no error*: scholar paces it and repeats empty multi-term answers
  itself, recording `N after k retries`, so a recorded DBLP 0 is one that
  survived the repeats.
- **OpenAlex** is metered ($0.001 per request against a daily free
  budget shared by everything run that day, reset at midnight UTC) and
  answers HTTP 429 with a JSON body (`dailyRemainingUsd`, `retryAfter`)
  when the budget is spent; a cell left unanswered is provider-limited,
  not zero. `SCHOLAR_EMAIL` (the polite pool) raises the *rate* limit but
  draws on the same budget — verified by sending the same request with
  and without `mailto` while the budget was spent — so the lever against
  a budget outage is an API key, not the address: a free OpenAlex key
  raises the daily budget tenfold
  (https://help.openalex.org/api/authentication/; set it as
  `OPENALEX_API_KEY` in `~/.credentials`, never in a prompt or a report).
  Without one, plan a thorough chapter (a hundred-odd queries) against
  the free budget, or run it across two days. `scholar providers check`
  shows the daily budget left and any prepaid or one-time credit; a spent
  daily allowance does not block searches while such credit remains.
- **OpenAlex's abstracts are incomplete.** It held one sentence of a CCS
  paper's abstract (2026-11-13), so a query whose word came later in the
  abstract matched in Web of Science, Scopus and arXiv and not in OpenAlex;
  of 44 records compared, 9 had no abstract there and 5 a shortened one
  (a small, selected sample). A title-and-abstract search in OpenAlex
  (`scholar search … -p openalex --in title-abstract`) is therefore not the
  same search as in Web of Science: say so in the limitations, and do not count on
  OpenAlex alone for a negative.
- **Semantic Scholar's paper search is a keyword search** with a trained
  ranking (its API tutorial says so); only its snippet search matches by
  meaning. A plain-language question sent to `-p s2` is not a search by
  meaning. Its relevance search takes no operators and stops at 1 000; a
  Boolean query sent there answered 0 with HTTP 200 in the MFA review
  (2026-11-18), where the bulk search matched 780. Scholar now sends
  Boolean queries and `-l 0` to the bulk search and records which one
  answered; a record from before that (no `via bulk`) with an operator
  query and 0 hits is not a negative: rerun it.
- **IEEE Xplore** has a daily quota; **Scopus** may reject every query
  (HTTP 400) on a bad day; an unkeyed **Semantic Scholar** shares a public
  pool and answers 429 when it is busy. Scholar records these searches as
  `failed (reason)`; report them as failed with the reason and rerun them
  when the provider is back — never as 0. (An empty Scopus answer is now
  0 papers; no placeholder record appears in the session.)
- **Relevance ranking buries old papers.** For a bare-concept query whose
  subject *is* the classic paper ("stepwise refinement", "literate
  programming"), take the full result set rather than the top 40, and say
  so in the query table.

### No caps on searches

Every query is run without a limit (`-l 0`), so a cell of the query table
is the number of records the database holds for the query, not "at least
40". A search that was run with a limit is redone without one (see "Redo,
don't narrate"). Searching costs requests, not reading; what is read is
decided next.

### Screening in tiers

Not everything a search returns is screened. The author's rule (decided
2026-11-23, revised the same day after a look at the literature): screen
a first tier, count the rest, **sample the rest**, and say all three.
The evidence, for and against, is in `screening-tiers-evidence.md` (keys
below refer to `screening-tiers.bib`).

**The tier is not a stopping rule.** Stopping a ranked screen at a fixed
place or by a simple heuristic often misses its recall target, and how
well any rule does depends on the dataset [Callaghan2020,
doi:10.1186/s13643-020-01521-4; Repke2026, doi:10.1002/cesm.70068;
Kempny2026, doi:10.1186/s12874-026-02866-5]; ranked sources hold
relevant records deep [Bramer2016, doi:10.1186/s13643-016-0215-7]. So
the tier decides what is read first, never what exists: no statement
about completeness is made from it.

**Tier 1, always screened** (one session per claim, so a work returned by
several queries is screened once):

1. the first 100 results of **each query in each source** that returns
   by relevance. The count is per list, not per question, because a
   place exists only within one source's answer to one query; the lists
   of a question are united in its session. With a scholar that stores
   places (`scholar sessions show` prints "order: relevance" on the
   search lines): `scholar sessions export <claim> -f screen-sheet
   --pending --top 100 -o <base>`, which reads every relevance-ordered
   answer, Scopus and Web of Science included. With an older scholar:
   run each query again with `-l 100 -p openalex -p arxiv` into a
   companion session `<claim>-top` (its Scopus and Web of Science
   answers come newest first, so their first 100 are no relevance tier);
2. **what the check by meaning returns** (`scholar sessions check`, at
   least one question per claim and one for its counter-claim), and a
   repair query by concept for every relevant work it returns that no
   session holds. This is the densest part of the tier: in the measured
   search its hits were bearing in 48 to 73 % of cases against 5 to 15 %
   for the first 100, and its repair queries brought back the key
   studies the keyword queries had missed;
3. the named studies that the queries must return.

**Tier 1 has its abstracts before anyone screens it.** A record without
one cannot be judged, and a judgement made anyway looks in the session
like any other. In order:

1. Search through the tunnel, so that Scopus returns abstracts; a Scopus
   answer taken without it is a cell to run again, like a failed one.
2. `scholar enrich <claim> --pending-only --top K --min-providers N
   --fields abstract`, with the tier's own options: it takes the tier
   only, and looks a record without a DOI up by its title.
3. Export the tier and count its records without an abstract. Each one
   whose title does not place it in another field is looked up by hand,
   by DOI or exact title (`agent-screening.md`, section 7), **before**
   the screen, and its abstract stored with `sessions set-abstract`.
4. What still has none is discarded as `no-abstract` and counted. A
   title sorts such a record into two kinds only, another field or not:
   "adjacent" and "no evidence" are not read off a title, since that
   guess is what keeps a record off the look-up list. scholar refuses
   an agent's verdict on a record nobody looked up (scholar #374).

The method gives the four numbers: in the tier, without an abstract,
looked up, left without.

Observed 2026-12-01: a search made while the tunnel was down held Scopus
records without abstracts; `enrich` was not run because it would have
taken all 25,000 pending records; 114 of 1,854 decisions were made on a
record without an abstract. Twenty with a promising title were looked up
by hand. A randomised trial of AI assistance for law students was not
among them: its record had a title and no DOI, and the screener,
discarding it for lack of an abstract, guessed "adjacent" because the
title, "in a law review, … gives no sign of empirical evidence or a
skill split". Its abstract says "the lowest-skilled participants saw the
largest improvements".

Not part of the tier: records that several databases returned. Measured
twice, it found nothing that was cited. In the literature search, beyond
the first 100, 2 of 49 such records bore on the question and 0 of 120
sampled ones did; in the author's chapter 9.8 % of 3,891 did (against
21 % inside the first 100), none of them cited. Use it
(`--min-providers N`, which counts databases) only when the first 100
are thin.

**Tier 2, the rest:** counted per query and database, and **sampled**:
a seeded random sample of the unscreened records (60 per question in the
measured search) is screened like tier 1, and its bearing rate is
reported with an interval. That is the only statement the literature
supports about the part not screened [Callaghan2020 samples "from the
remaining unseen documents"]. For a claim's counter-queries the sample
is drawn and reported separately, since "no work against the claim was
found" rests on it.

**A sample cannot find what is rare.** It estimates a share of the
rest; a kind of work that is a few records in tens of thousands is
expected in it a hundredth of a time or less, so a sample with none
bearing says nothing about that kind. When a sub-question concerns such
a kind (named models or products, one population, one country), it is
not answered from the tier and the sample of the broad question: it gets
a query that requires its own words ("What a query may require"), whose
answer is short enough to screen whole. Until scholar warns of it,
count such records by hand: a word match of the sub-question's names
over the pending records outside the tier, reported beside the sample's
estimate (in the case below, 131 records named a model of the list).
Measured 2026-12-04: four
relevant studies among 39,786 unscreened records, expected 0.006 times
in a sample of 60, ranked 116 to 525 in the broad answers and 23 to 97
in the answers of the named query. A second case the same day (who gains
from AI assistance; 92,551 records): 130 records named a model of the
list, 5 of them in the tier; a sample of 500 of the 45,264 recent
records was expected to hold 1.38 of them and held none. The one study
the named query kept was not in the broad session at all: its abstract
says "accuracy", which no broad output group held.

**Forward chaining checks without a list of names.** A cited-by step
from the keeps (`scholar sessions chain <s> --direction citations -p
openalex --paper-id ...`, the keeps of the last year as seeds) finds
recent work that cites what was kept, whatever words its abstract uses.
Measured 2026-12-04 (scholarcli #440): from 153 seeds, 487 new records
classified, 40 bearing studies confirmed by a reviewing agent, among
them 2 of the 5 studies the tier had missed, and 5 studies of the named
models that no title-abstract query returned. It cannot reach a work
whose references the index has not parsed (two preprints had none in
OpenAlex), and Semantic Scholar added no target.

**Tier 1 and the sample are the default; the rest is asked about.**
Screening or classifying all of tier 2 is the author's decision, never
an agent's (author, 2026-11-27, after an agent had started a 17-hour
classification of 25,600 records unasked: "default to tier-1 and ask
about the rest"). The agent reports the counts and the sample, stops,
and asks, giving the author what the decision needs:

- the sample's bearing rate with its interval, per question;
- what the rest would cost: the records left, times the tokens per
  record that the tier-1 run measured ("What a classifier run cost" in
  the cookbook), at a price that was looked up, and the running time;
- three options: stop there (the default, and the recommendation when
  the sample holds next to nothing); a **larger seeded sample** of a
  few hundred records, when the first sample's rate is not near zero
  (in one search 13 of 60 bore on the claim, and 300 more for about a
  dollar confirmed 22 %); or the whole rest.

A larger sample is read like the first: every bearing record in it is
read by the agent, and one that changes a statement is reported at
once. It estimates what the rest holds; it does not screen it. Until
the author has answered, nothing beyond tier 1 and the sample is
classified, and a subagent's brief says so (SKILL.md, "Delegating
research to subagents"). Until scholar draws
and stores the sample itself, draw it with
`random.Random(<seed>).sample(sorted(ids), 60)` over the pending paper
ids outside tier 1, keep the ids and the seed, and compute the interval
with `scholar.llm_review.modified_wilson_interval`.

**What the method then says**, per question: retrieved; distinct; the
tier's definition and size; screened; bearing; read in full; the number
left unscreened; the sample's size, seed, bearing count, rate and
interval. PRISMA-S asks a search report to "describe any limits or
restrictions applied to a search ... and provide justification" (item
9), and says of web sources: "If review teams choose to review a limited
set of results, it should be noted in the text, along with the
rationale" [Rethlefsen2021, doi:10.5195/jmla.2021.962, p. 180]; no
reporting guideline asks for a rationale for a stopping decision, so
this is the author's own standard. A negative result is worded to
match: "none among the 679 screened of 4,123 returned; a random sample
of 60 of the rest held none (95 % interval 0 to 6 %)", never "none
found".

**Limits to state.** The evidence on abbreviated searches is mostly from
health research, where conclusions usually but not always held
[Ewald2020, doi:10.1016/j.jclinepi.2020.08.002] and, in one
public-health case, the rapid reviews found under half of the included
studies [Affengruber2020, doi:10.1186/s13643-020-01413-7]; a broad or
interdisciplinary claim deserves a larger sample of tier 2. In education the discipline's own
databases outperformed the multidisciplinary ones [Heck2024,
doi:10.1007/s00799-023-00364-3], and scholar searches none of them: say
so when the claim is about education. One screener, human or machine,
misses records; the review sample and the second screen
(`agent-screening.md`) apply to tier 1 as to any screen.

**Why** (measured 2026-11-23; two of the author's own texts and one
literature search, so grounds for a default, not a general result):

- A review whose queries were run with a limit of 40 per query and
  database and then without one: 6,394 further records, 2.2 % of them
  bearing against 7 to 12 % of the first ones; four cited sources that
  the limit had hidden; no result overturned. One of the four was the
  only review against a hypothesis, returned by a counter-query (the
  bibliography's record names Scopus, the session's export OpenAlex).
- A chapter whose 36,808 records were all screened: the screen added no
  cited work to the 16 that a keyword pass and the repair queries after
  the check by meaning had found; 14 of the 16 stood within the first 40
  of some list, 15 within the first 100, the last at place 512. Two
  questions with 12 queries (33 relevance-ordered lists) gave 1,991
  distinct works at 100 per list and 897 at 40. A fixed number per
  question, taken in order of each work's best place, is the same
  selection at another depth: 100 per question reached only place 10 of
  each list and held 4 of the 16; 500 per question held 14, as 40 per
  list did. Over a third of the screening was of a work already
  screened in another session of the same claim (one session per query
  had been used).
- The literature search itself (four questions, 35 queries, six
  databases, 68,976 distinct records): tier 1 was 2,788 records, 254 of
  them bearing (9.1 %); seeded samples of 60 per question from the
  66,045 unscreened held, by question, 3 bearing records of 60 (95 %
  interval 1.4 to 13.7 %) and then 0 of 60 three times (each 0 to
  6 %). The four samples are not pooled into one rate: they are equal in
  size, the rests they were drawn from differ a hundredfold, and an
  interval over the 240 would describe no share of the unscreened
  records. None of the three changed a conclusion. All three were returned
  only by Scopus or Web of Science, whose answers were then not ordered
  by relevance and so not in the tier.
- Share of bearing records by place in the list, in the chapter (places
  1 to 40 against beyond 500): OpenAlex 42 % against 11 %, arXiv 38 %
  against 3 %, IEEE 23 % against 2 %; Scopus and Web of Science about
  the same throughout (their lists were by date).

What changed the two texts came from elsewhere: other wordings, the check
by meaning with its repair queries, and reading the cited works in full.
Spend the effort there.

### Exclusion criteria

The criteria for leaving a record out are a **labelled list** in the
method, and the labels are the reasons recorded in the session. Each is
declared in the session as an exclusion label, with this review's
meaning, **before the screen** (`scholar sessions labels S define
new-scheme "…" --kind exclusion`): scholar refuses a discard that carries
no declared exclusion label, and a keep that carries one (rules of the
kinds, `themes-and-synthesis.md`, section 2). Inclusion criteria are
declared the same way (`--kind inclusion`); themes are not criteria, and
no criterion may swallow a theme: a criterion that discards an aspect the
research context asks about removes that theme before it can be coined
(`themes-and-synthesis.md`, section 3).

**The labels are mnemonic** (author, 2026-11-13: "they should be mnemonic,
even two-three short, representative words should work as a label"): two or
three short words that say what the criterion is, and the same words as the
tag. A count then reads without a key ("212 new scheme, 31 usability
only"), which "212 under X1" does not. Numbered labels are for a document
that already has them.

```latex
A record is excluded if it is one of the following.
\begin{description}
  \item[New scheme] It proposes a new scheme and offers only its own
    security argument for it.
  \item[Machines only] It concerns authentication between machines, with
    no human user.
  \item[Usability only] It studies usability or adoption and reports
    nothing about security.
  \item[No evidence] It gives an opinion or an overview without evidence
    of its own or a stated method.
\end{description}
```

```bash
scholar llm classify <session> --no-examples \
  -t supports-claim -t qualifies-claim -t adjacent-subtopic -t off-topic-false-hit \
  -t new-scheme -t machines-only -t usability-only -t no-evidence
scholar sessions decide <session> --source agent --discard --doi <doi> -t new-scheme
```

**One criterion is always on the list: No abstract.** A title and an
author list cannot be screened against the claim. Declare `no-abstract`
an exclusion label (a former default of scholar, it has no kind), or use
the built-in `no-abstract-nor-fulltext` where the full text was sought
too. Before classifying, run
`scholar enrich <session> --pending-only --fields abstract
--enrich-providers openalex,s2,arxiv,ieee,wos,scopus` (OpenAlex first:
batched lookups; through the tunnel, for Scopus; recipe in
`scholar-cookbook.md`, "Reading the source") so every record with a DOI or
another identifier gets its abstract where a provider has one; a record that gains
one stays in. A DOI or URL saves a record only if it leads to an abstract
or the full text: a landing page with nothing more than the title adds
nothing to screen (author, 2026-11-18: "if the link adds nothing, we
discard it"). The rest are discarded with the tag `no-abstract` before the
classification, not left to the model (an agent: `sessions decide
--source agent --discard -t no-abstract`). The audit caption counts
discards by criterion, apart from duplicates of cited sources: "…, 31
excluded for lack of an abstract", "…, 12 excluded by the criterion
new-scheme". A discard is counted by its criterion only when it carries no
category tag and no note tag (the criterion is its last other tag); one
with a category tag counts under the category. A record that bears on
the claim and meets a criterion is discarded with the criterion and the
tag `bears-on-claim`, no category (`sessions decide` refuses
supports-claim or qualifies-claim on a discard); the caption counts
these as "excluded although judged to bear on the claim", together with
records stored before that rule. The flow counts give the records
without an abstract, the ones enrichment rescued and the ones removed, and
the limitations paragraph says that older or grey-literature work indexed
without an abstract can be missed this way. A known item that comes back
without an abstract is not discarded: it is read in full instead.

```latex
  \item[No abstract] The record has no abstract, and none could be added
    from its DOI or other identifier.
```

**A criterion about what a paper reports needs the paper.** Criteria are
of two kinds. One is about the subject (another field, machines only):
an abstract settles it. The other is about what the study did or reports
(no split by subgroup, no control group, no measured outcome): an
abstract that is silent on it settles nothing, because abstracts leave
out secondary analyses. Mark each criterion of the second kind in the
list, and apply it from the abstract only when the abstract says so
("we did not …", a design that cannot have it). Otherwise a study on the
claim's subject is **kept for a full-text check**, its reason beginning
"full text needed:", and decided when its text has been fetched and
searched for the thing (the words for the split, the group, the
measure): `sessions reset`, then decide. One whose full text cannot be
obtained is discarded as `no-fulltext` (a built-in exclusion), never by
the criterion. When they are too many to read,
the experiments on the claim's own population are read and a seeded
sample of the others, and the method gives the share that the full text
overturned. That share has not been measured yet: report it.

Observed 2026-12-01: 383 of 1,750 discards of one search carried the
criterion "no split by skill", applied from abstracts. One of them, a
field experiment discarded twice (preprint and published version),
reports the split by experience in its text.

The research context given to `llm context` states each criterion with its
tag, and asks for the criterion tag on every record that is not kept. The
flow counts in the results are then given per criterion, the session
export carries the reason for every discard, and a reader who doubts a
decision can see which rule made it. A record discarded for a reason
outside the list means the list is incomplete: add the criterion, do not
invent a tag. Check the tags after a classification run
(`sessions labels S` lists labels without a kind, with the kind their use
suggests): a new theme the model added (`--allow-new-tags`) is declared
`--kind theme` with a meaning; an invented criterion is either declared
`--kind exclusion` and added to the method's list, or removed and the
record decided under a listed one (`themes-and-synthesis.md`: section 2
for kinds, section 5 for themes). Until scholar #872, `--allow-new-tags`
treats every listed tag as a closed list: count the themes a run coined
and read a sample of its keeps (section 5).

### Vocabulary symmetry

The counter-search uses every concept term the support search used, plus
the field's indexed names for the concept (the practitioner name — "DRY"
— is often unindexed; the academic name — "code clones", "code
duplication" — is where the literature is). Never write "the concept is
indexed as X and Y" unless both X and Y were searched in both directions.

### A concept is several wordings

A keyword search returns what shares its words. List the concepts the
claim rests on (each threat of a threat model, each sub-claim, each
population) and give **every one** the words an author might use for it:
synonyms, the noun and the verb, singular and plural, and the bare word
beside the phrase. One exact phrase per concept is the fault to look for,
and a query that strings several concepts together as one phrase each
(`"SIM swap" OR "push fatigue" OR "account recovery"`) has it for all of
them at once.

Observed 2026-11-13: a review searched the threat "account recovery or a
weaker fallback login" with the phrase `"account recovery"`. The largest
study of that threat says "recovery procedures" and "recover from losing
access" in its abstract and was returned by none of 20 queries on five
databases; Web of Science held the whole abstract, so the wording was the
cause and not a database. `recovery OR recover OR fallback OR reset OR
lockout OR "backup codes"` returned it, with three further sources.

**Fix the wordings before the queries.** Before writing a concept's query,
put the concept as a plain question to a search that returns passages
(the cookbook's "Search by meaning" table lists the tools and their
limits) and read the first passages for the words authors use for it.
Those words, read by a person, go into the query. One way that was used
(2026-12-21, two reviews of a course's literature searches):
before any query, put one plain-language question per concept and per
direction, counter-directions included ("offloading to AI is beneficial
because it frees capacity"), to `scholar search "<question>" -p
openalex-semantic -f csv > words/N.csv` (no session), keep the
questions in a file, read the 50 answers' titles and abstracts for the
words, and name that directory in the query script's header. Observed in the MFA
review (2026-11-18): the passages held the bare word "recovery" in 84 of
677 papers and "reset" in 48, while the query had only the phrase
"account recovery"; the phrase "prompt bombing" occurred in none of them.
Counting words by program, without a reader, found nothing usable there.

Before running, tick each concept off against the queries. A concept
with no term at all is named in the limitations; a concept with one
phrase is reworded now.

### What a query may require

Every group joined with AND is a word that the title or abstract must
hold, so every such group is a way to lose a study that is on the
subject. A query requires what **defines the subject** (what is studied,
with what, in whom) and nothing about what the study **found**.

`scholar lint "<query>"` shows the groups a query requires and how many
there are; what each group means is still read by a person.

- **No required group for the finding.** Not its direction ("larger
  gains", "narrows the gap", "amplifies"), not its size, not its verdict.
  An abstract tells its result in its own words, or leaves it to the
  paper. The support and the counter direction are then told apart in
  the screen, not by the query. Where a direction group is wanted (it
  ranks the claim's own literature first), it is one query beside the
  bare one, never part of all of them.
- **At least one bare query per claim:** the two or three groups that
  define the subject and no other. It returns more records. Tier 1 reads
  the first 100 of each of its answers like any other list, the rest is
  counted and sampled, so what it costs to read is bounded; what it gives
  is that an on-subject study is *in the session*, where the check by
  meaning can meet it. The sample meets it only if such studies are
  common (Screening in tiers, "A sample cannot find what is rare").
- **A sub-question about named things gets its own query that requires
  the names.** When the claim turns on particular models, versions,
  products, laws or events ("the newest models", "since the 2026
  rules"), write the names out (every version and the spellings authors
  use, from a source opened for the list) and require them, beside the
  bare query of the broad question, with the outcome words and nothing
  else. In a broad query's answer such works can rank better than
  average and still below the first 100, since the cut is at a place,
  not at relevance to the sub-question; the named query puts them at the
  top of a short answer. Run it first when the author's interest is the named things:
  it may answer the question at a fraction of the screening.
  Many studies name the models only in the method or a figure: their
  abstract says "current models" or names the tool. So also send the
  narrowest named query (the names and the outcome words, nothing else)
  to OpenAlex without `--in title-abstract` (it then matches full text);
  screen its answer whole when it is a few hundred records, else its
  tier and a sample of the rest. A wider full-text query is noisy, and
  **send none whose groups are single common words**: OpenAlex stems
  them, and in a whole paper `code`, `software` or `security` (or
  `exploit` for `exploitable`) is nearly always there, so such a group
  filters nothing (cookbook, "OpenAlex searches the full text"). Write
  the outcome group of a full-text query as phrases (`"secure code"`,
  `"vulnerable code"`) or rare terms (`CWE`). Measured 6 December 2026 on
  the case below: the narrowest full-text query, of such phrases, gave
  203 records and held all six keeps that lay beyond place 100 of the
  widest; the wider ones, of single words or document phrases, left
  about 11,500 records unscreened, and of the 5,180 of these whose arXiv
  texts were fetched only 935 named a model and held a specific topic
  term. Before
  fetching the unscreened rest of a wide answer, fetch and grep a sample
  of it (cookbook, "Refine a full-text search locally"). The sample
  estimates what the fetch costs and how many records it would send to
  the classifier, and the method reports that estimate; it cannot show
  that the rest holds no rare keep (Screening in tiers, "A sample cannot
  find what is rare").
  Never exclude a record for lacking the names on its abstract alone:
  give the classifier no exclusion criterion that names things an
  abstract may omit (`no-recent-model`). Exclude for missing names only
  by a search of the full text, not by reading it: fetch the PDFs, then
  `scholar sessions grep <session> "<names>" -L --no-fetch` lists the records whose
  usable full text lacks every name; exclude those and cite the command
  line and scholar's version (until scholarcli #461 records the run).
  Read only the matches (their passages, `-C 1` or `--json`) and the
  `--unknown` list: a record without a usable cached full text is
  unknown, never absent. Start with the plain names; narrow with `-E`
  only where the passages show false matches, since a narrow expression
  turns matches into absents. Discards already made from abstracts are
  checked the same way: `--status discarded -l` lists those that do name
  them (scholarcli #444 tracks listing them by label). Run on the case
  below (2026-12-05, the full-text session and its `RECENT` group): all
  16 keeps matched; of 11,455 pending records 988 matched, 1 was absent
  and 10,466 unknown, nearly all for want of a cached PDF, so the saving
  comes only after the fetch. The full text is also needed because a stored title
  or abstract can belong to another work (two records in the case
  below). Measured 2026-12-04: 5 such studies, found by forward chaining
  from the broad keeps, were in no title-abstract answer. The narrowest
  full-text query (204 records) held all 5, at places 12 to 92; a wider
  one (9,551 records, against 236 for the whole title-abstract run) held
  them at 11 to 816, only 2 in its first 100; the language model had
  discarded 4 of the 5 from their abstracts as naming no listed model.
- **Abstracts in other languages.** Groups of English words miss a work
  whose indexed abstract is in another language. When the check by
  meaning returns such a work, add a repair query with the subject's
  words in that language, and say in the limitations which languages the
  queries cover.
- **A list of kinds is not required.** A group that names the population
  by its members (`worker OR employee OR developer OR consultant OR …`)
  loses the member nobody listed. Use the general words, or leave the
  group out of the bare query. The same holds for a group of study
  designs (`"randomized controlled trial" OR "field experiment" OR …`)
  and of outcome words: narrower queries beside the bare one.
- **An open question gets an open query.** When the review expects
  themes (study techniques it can name), at least one query per concept
  requires only the open subject (any way of studying) and names no
  expected theme; queries naming the themes come beside it. A
  technique nobody named is otherwise never fetched, and no rescreen
  brings it back (`themes-and-synthesis.md`, section 5: 15 of the 16 queries
  of the introllm book's `study-techniques` session named an expected
  theme).
- **Count the required groups.** More than three is a query that needs a
  reason in the method. A repair query is held to the same count: a
  repair that swaps one extra group for another has the fault it repairs.
- **Stemming is not relied on.** Write the variants: hyphenated and
  open, comparative and plain (`"low-skilled" OR "lower-skilled" OR "less
  skilled"`), the noun beside the adjective (`senior OR seniority`).

Observed 2026-12-01 (a search on who gains from AI assistance, nine
queries, each a subject of four groups AND a fifth group of direction
words; found by asking OpenAlex group by group, "When a study turns out
to have been missed"): an experiment whose abstract says "gains were four
times larger for lower-skilled workers" matched all four subject groups
and none of the seven direction groups, so no query returned it. The two
repair queries missed it too: both on `"low-skilled"` against
"lower-skilled", one also on its list of study designs, which lacked the
abstract's "preregistered online experiment". A study of clinicians
failed the population list, and one whose abstract says "seniority"
failed `senior` on a provider that stems. All three bore on the claim
and surfaced only in a later search. The six studies named beforehand
had all come back: they were the well-known ones, whose words the
queries had been written from.

Observed 2026-12-04 (how secure is the code of the models of late 2026;
a broad run of 15 queries, 42,141 records, tier 1 of 2,354 screened, a
rest sample of 60 of 39,786; then, at the author's request, a run
requiring the names of the models, 236 records, all screened): of the 9
studies of those models that the named run kept, 4 were in the broad
tier, 4 were in the broad session at places 116 to 525 of answers of
740 to 2,801 records, never screened (in the named run: places 23 to
97), and 1 was not in it. The expected number of the 4 in the rest
sample was 0.006; its "0 of 59 bearing, at most 6.1 %" was a fair
estimate of the share and said
nothing about them. Of the 107 named-run records missing from the broad
session, none had the words of every group of any broad query (97 had no
word of the security group; 70 none of a verb-of-writing group that two
queries required); 6 had abstracts in Portuguese or Spanish, among them
the one kept study, which the check by meaning found. No database fault
(cap, quota, failed cells) caused any of these misses, and the ranking
did not penalise the model names: the 148 broad records naming a model
of the list had a median best place of 630 against 1,571 for all
records, and 11.5 % of them were in the tier against 5.6 %, but the
tier's keeps stood at a median of 23.5. The broad run's
chapter had said that no paper tests the newest model; one in its own
tier did. The full case, with its scripts, is scholar's methods section
"What a tier and its sample did not find" (`doc/methods/tier-miss.tex`, dbosk/scholarcli
8dfd01f); the data are in the deck's report (dbosk/introagents 68034d8,
`security/literature-search/insecure-code-newer-report.md`).

### Studies that the queries must return

Write into the method, before the search is relied on, a few studies
known to bear on the claim: the ones the user names, the claim's own
citations, what a first run found. After the search, look each one up in
the session by DOI or title: `scholar sessions known <s> --add <doi>
--why "<why>"` stores the list in the session, and `scholar sessions
known <s>` reports, per study, which query and database returned it. A query for a concept that returns none of
the known studies on that concept is reworded (by concept, as in "A redo
must not do worse") and run again on every provider. The list and the
outcome go in the method, one sentence. Without such a list a gap cannot
show: the query table and the counts of a search that missed a study look
exactly like those of one that did not.

The well-known studies are the easy test, because the queries were
written with their words in mind. Put on the list at least one study
that was found another way (a citing work, a hit of the check by
meaning, a study from another field of the same population), and look
the list up **per query and database, before the screen**: a study that
only one of nine queries returns shows which groups the others require
in vain.

### Check the keyword search with a search by meaning

The record of a search shows what was found, never what was missed. So
when the keyword searches are done, and always before a conclusion leans
on "the search found none", ask a search by meaning one question in plain
words **per concept** and look each returned work up in the sessions:

```bash
scholar sessions check <session> [<session> ...] -o <dir> \
  -s "an attacker uses account recovery or a weaker fallback login to get
      around multi-factor authentication"
```

(OpenAlex `search.semantic`; its buckets, tally line and the other tools
and their limits: `scholar-cookbook.md`, "Search by meaning".) Write the questions down
before running. Then:

- A work that bears on the claim and is **not in any session** is a gap
  in the queries. Find why (which word of its title or abstract no query
  has), add the wording to the *concept* query, and rerun on every
  provider. The work then enters through our own search.
- Works that name the concept and not the claim's subject (studies of
  fallback authentication that never say "two-factor") cannot be returned
  by a query built on the subject's term block. Say so in the
  limitations, or search the concept alone.
- Be as precise as for keywords: a general question ("is MFA necessary or
  sufficient") returned mostly surveys and overviews (all 29 works already
  screened were excluded ones); one concept as a sentence returned 7
  bearing works among 27 already screened.

It is a documented complement, never the search: record the tool, the
questions verbatim, the date and the list returned. It gives at most 50
works and no count of what matched, because nothing matches or fails to
match, so it cannot fill a flow table and "the search found none" cannot
rest on it; its order also depends on citation counts and on a model the
provider can replace.

**A ranked list has no honest stopping point.** Wherever it is cut, relevant
work lies below the cut. Observed in the MFA review (2026-11-18): for one
question, 13 of 37 known relevant papers were in the first 100 places of
the ranked list, and their median place was 171. So a list from a search
by meaning informs the queries and checks them; it is never the source of
a count, of a flow-table number, or of "none found". A report by another tool (Asta, Elicit, a
deep-research run) on the same question is the same kind of check: list
its sources and look each one up in the sessions.

### When a study turns out to have been missed

A reviewer, another tool's report or a search by meaning names a study
that bears on the claim and is not cited. In order:

1. **Look, do not answer from memory.** Is it in a session, and how was
   it classified? In the full-text matches that were kept and not
   screened (which queries, which place)? Does a database that searches
   whole abstracts (Web of Science) hold it, and did it return it?
2. **Name the cause**: the wording of a query, a database that lacks the
   record or its abstract, a cap, a wrong exclusion by the classifier.
   They have different repairs. `scholar sessions explain-miss <s>
   --doi <doi>` names the cause per query for OpenAlex (not in the
   index, returned now, the filters, or which group); for the other
   databases, for the wording, **ask the database, group by group**:
   each AND-group of each query, joined to a phrase of the study's
   title, and then the whole query the same way:

   ```bash
   scholar search '(<one AND-group>) AND "<title phrase>"' \
       -p openalex --in title-abstract -l 0 -f json   # returned: the group matches
   ```

   The groups that return nothing are the cause, and they are often not
   the ones a reader of the abstract would guess (stemming, a hyphen, a
   list that lacks one member). Keep the table of answers with the
   deviation. Several dozen small searches take minutes through scholar:
   run them in the background.

   When a whole later run is held against an earlier one (many works,
   not one), sort each of its works first into: screened in the earlier
   tier; in the earlier session but outside the tier (with its best
   place); only in unordered answers; not in the earlier session (then
   the group test above, or a word match of the stored title and abstract
   against each group, said to be an approximation). **Merge the copies
   of a work** (a DOI and a title hash, a preprint and its version)
   before sorting: counted apart, one work lands in two classes (on
   2026-12-04 a first pass without the merge put two kept studies in the
   wrong class).
3. **Repair by concept** (see "A redo must not do worse"): reword the
   concept's query from the claim's own statement of the concept, not from
   the study. A word taken from the missed study may be added, as a query
   of its own, and is reported as **fitted to that study**.
4. **Look for the same fault elsewhere.** The repair shows that the
   queries now return this study and nothing about what else is missing:
   check every other concept that was searched in the same way.
5. **Report it**: a deviation, dated, with what prompted it. If the
   prompt was another tool's report that the paper compares itself with,
   the comparison keeps describing the review as it stood before the
   repair, and the repair is told separately.

### A claim about something that changes: date the evidence

Some claims are about a thing that is replaced every year: a piece of
software, a language model, a price, a law, how common something is. For
such a claim **when the data were collected and with which version** is
part of the scope (SKILL.md, step 1), and the search asks it of every
source, because no source is asked a question the method never wrote
down.

- **State it in the question.** "Who gains from AI assistance?" becomes
  "…, and does the answer hold for the AI of today?". One sub-question,
  one check question for the search by meaning and one line of the
  research context given to the screeners carry the words for version,
  generation, repeat and follow-up.
- **A "when, with what" entry per source**, read from the full text: the
  period of the data and the product or version used. Where a paper
  gives no version, give the period and what was available to the public
  then, from the vendor's own dated pages (known items, verified like
  any other). The entries form a table in the chapter; a claim on a
  slide or in running text carries the year.
- **Read each source for its own limit.** Authors often say it: "before
  models like … were released", "these results contrast with our
  \<earlier\> experiment". Quote it in the provenance block; it is the
  sentence that sends the search forward.
- **Then follow the source forward** (next section), and word the
  conclusion by what was repeated, what changed on repeating and what
  nobody has repeated.

Observed 2026-12-01: a search of 27 November asked who gains and never
when. Two of its cited sources, read in full, said that the result was
of its year; neither sentence was acted on, because no line of the
method asked for it. One finding stood on a slide as a present-tense
fact although its authors had since repeated the trial and no longer
found it.

### Follow each cited source forward

A keyword search looks sideways, at works that share words. A source
that carries a claim in the text is also followed **forward**, to what
came after it, before the claim is written in the present tense. For
each such source, in this order (the commands: `scholar-cookbook.md`,
"Works that cite a source"):

1. **Its citing works by the same authors.** A repeat, an extension or a
   withdrawal by the people who ran the study is the likeliest follow-up
   and a short list (three of 27 citing works in the measured case, the
   follow-up among them).
2. **Its other citing works**, all of them when they are few, else
   filtered by the words for a repeat (replication, follow-up, revisit,
   "earlier study") and, for a claim that changes, the words for version
   and date. Ask two sources: one study had 273 citing works on Semantic
   Scholar and 473 on OpenAlex on the same day.
3. **The authors' or the institute's own site**, by a web search for the
   study's name with "update", "follow-up", "replication". A follow-up
   published as a web post is in no database and no list of citing
   works.
4. **Backward, when a later source is found:** its reference list names
   the earlier studies of the same design, and one of them may be a
   record that the screen discarded.

`scholar verify` does not do this: it reports what Crossref records
about the work itself (a retraction, a correction, a new version), not a
new study.

This is anchored on a work, not on an expected name, so it is not the
author-driven discovery that step 2 of the protocol rules out; but it is
a complement, and it is documented as one: seed, direction, source, the
filter verbatim, date, how many citing works and how many were read.
`FOUND-VIA` says "forward chaining from \<key\> (…)". What it finds
that no query returned is also a missed study: name the cause as in the
section before this one.

Observed 2026-12-01: in the search that followed the one above, chaining
gave four of 16 new sources (three forward, one backward: a trial that
the first screen had discarded on its title), and a web search for
follow-ups gave the repeat of the slide's study, a research update on
its institute's site.

### Redo, don't narrate

The appendix documents the method that produced the evidence, not the
history of attempts. A search that was author-driven, ran on a subset of
the providers, was malformed by shell quoting, or drowned in noise is
**redone under the rules and the redone search is documented**; the
earlier attempt is not chronicled ("track 1 was author-driven and that is
a weakness"; "the first round read six studies on their titles"). What
stays in the limitations are facts about the world: a provider was down,
counts are capped, a database applies an implicit AND, the practitioner
name of a concept is unindexed, a venue is not indexed so the item was
retrieved as a known document. Known-item retrieval of a primary source
is a method, stated as such — never "topic search failed, so…".

### A redo must not do worse

Before superseding a search, record its **baseline**: every source the
chapter cites and every row the old session marked supports/qualifies.
After the redone, topic-driven search, check by DOI or normalised title
that every baseline item is in the new session. Close a gap by
**improving the concept query** — synonyms, the field's own vocabulary
(the terms the literature uses for the concept, not the missing paper's
title), a broader or narrower phrasing, a second formulation of the same
concept — and iterate until coverage is at least the baseline. **Never**
by searching for the missing paper by author or title: "I'm missing X,
I'll search for X" is author-anchored discovery in disguise. Only an item
provably outside topic search on these providers (a pre-DOI journal,
DOI-less proceedings, a book) is retrieved as a known item, stated as
such. Report before/after coverage in the working notes; the appendix
shows only the final search.

### Corroboration is cited, not exported

A source that agrees with the cited one is *corroboration*: it gets a
verified bib entry (full text where obtainable, otherwise abstract-level
and flagged as such in `VERIFIED`) and a citation with its one-clause
finding in the results. Pruning for economy means citing the canonical
source *first*, not leaving the rest in a CSV.

### The hit-list table

Classify tier 1 and the sample before writing the appendix (the rest
only when the author has said so; "Screening in tiers"):

```bash
scholar llm context <session> "<research question>; a paper is relevant
  if …; category tags: supports-claim = bears on the claim and supports it,
  qualifies-claim = bears on it and contradicts or narrows it,
  adjacent-subtopic = same field, different question,
  off-topic-false-hit = another field, keyword overlap only"
scholar llm classify <session> --no-examples -n <all pending>
scholar sessions export <session>          # csv with tags, confidence, source
```

Seed the four category tags (`llm classify -t supports-claim -t
qualifies-claim …`) if the session has none yet: with categories in the
vocabulary the model must give each paper exactly one, and a paper it
fails on after one retry is left pending and listed at the end of the
run — decide those with `scholar sessions decide`. Read the low-confidence
rows and every `qualifies-claim` row yourself and override with `scholar
sessions decide` where the model is wrong, giving the reason in words
(`--reason "..."`): the table's Reason column shows it after the verdict.
Themes (`decide … -t dry-origin`, declared `--kind theme`) group papers
for the analysis by theme and fill the table's Themes column with
`--themes`; expected ones may be declared, never as the whole list, and
the screen coins one for each aspect of interest no theme names, from what
the research context says is of interest (`themes-and-synthesis.md`). **An agent passes `--source
agent`** on every `decide` (required off a terminal). Its decisions, like
the classifier's, stay unreviewed and are never *kept* in the table's sense
until the author confirms them (TUI, or `decide --source human`), and it
never uses `--force` to replace a decision the author made
or reviewed (cookbook, "Notes and sessions"). Then generate the table with
scholar:

```bash
scholar sessions export dry-principle -f table --bearing-only --lang en \
  --label search-dry --track "The DRY principle" --themes \
  --theme dry-origin="origin of the principle" \
  --theme clones-faults="clone faults" \
  -o literature-search/dry-principle-full        # writes …-full.tex
```

The table has the columns Title, Year, Database and Decision; then Reason
only when a listed row has a reason in words, and Themes only with
`--themes` or a `--theme` (sv Titel, År, Databas, Beslut, Skäl, Teman;
scholar #793). The **Decision** is the verdict with the criteria of its
own kind (a keep's inclusion labels, a discard's exclusion labels), the
labels of the other kind in parentheses ("discarded: no full text
(supports the claim)"), then the maker and confidence. The **Reason** is
the free-text reason given with the decision: the author's, else the
agent's or model's when its call is the verdict. A label without a
declared kind is guessed to be an exclusion criterion, with a warning
that names it: declare it. *Cited* means only
that the main prose cites the work, and scholar knows that only from
`--cited-from refs.bib` (a `.bib` of exactly the works the prose cites;
scholar does not read the prose). Every row reads *kept* or *discarded*
with its category, whoever decided (scholar #782): a keep is the
decision, and whether the author checked it is a separate property. A
model's or agent's row adds its maker and confidence, "(model, 0.90)", and
"confirmed" once the author reviewed it, "(agent, confirmed, 0.85)". The
caption counts every kept row by category, then states how many
decisions a model or an agent made, how many the author confirmed and how
many the author made, and gives each reviewed `llm sample` as one sentence
with its disagreement rate and 95 % interval (or says no sample was
checked). That sample is how a machine-screened table is accepted without
the author checking every row; the threshold for an acceptable rate is the
author's to state in the method (scholar #783 is open for one). A keep
whose category is adjacent or off-topic is kept but does
not bear on the claim: `--bearing-only` leaves it out, and `sessions
decide` warns when a keep is left so. A discarded row never counts as
supporting or qualifying, whatever its category. The **Themes** column
holds the row's themes (labels declared inclusion or exclusion, and the
criterion, are left out), from the copy that gives the row and the copies
the author decided alike;
`--theme TAG=NAME` only names and orders them and never changes the rows,
their order or the counts. A reason over 500 characters is printed whole
and warned of on stderr (a table row cannot break across pages);
`--truncate-reasons` cuts it and says so in the caption. Omit
`--bearing-only` for the full list.

Kept rows sort supports → qualifies/contradicts → no category (cited
ones first with `--cited-from`), then adjacent → off-topic → still pending
→ other (duplicates, excluded); a human's check never moves a row. Two-sided category names must appear
in the caption counts so the reader sees at a glance how much
refuting/qualifying work there was.

The caption's "Databases:" sentence is the coverage statement: it names,
full name first, every database that answered at least one query (one
that answered with zero hits included), and notes partial failures —
"DBLP (failed for 4 of 5 queries)". A database that failed *every* query
is not named at all, since it was not searched; say so in the method and
the limitations ("DBLP could not be searched: …"). A database whose
searches hit a limit reads "capped at the limit for 2 of 5 queries" (redo
them with `-l 0`); one known only from a merged record of several
providers (saved before #164) reads "failed or incomplete for k of n
queries, in a merged record" (rerun per provider). The caption then gives
the dates the databases answered, "Searched 2026-11-13 to 2026-11-18."
(cache hits count from their fetch date), or says for how many searches
the date is unknown.

### A very large session: the list as a file

Pages that only list records nobody will read in print, the discarded ones
above all, cost paper and hide the rest (the author, 2026-12-22). When the
table of bearing rows would fill more than about ten pages, do not print
it. Then:

1. **Print a short table of the works that carry the chapter:** those read
   in full and those cited from their abstracts, with the way they were
   read.
2. **Put every screened record in one file in the public repository**, kept
   and discarded: id, title, year, decision, criterion or themes, the reason
   in words, who decided. Build it from `scholar sessions export S -f csv`;
   sort the kept ones first. Leave out abstracts (size, copyright). Records
   never screened are counted in the text, not listed.
3. **Give its URL in the text**, in a footnote at the sentence that gives the
   counts. Say in the text what the file holds and that a listed work has
   not necessarily been read. Link to the branch that readers will see
   (`main`), check that the file is tracked by git (a `*.csv` or `*-runs/`
   ignore rule may hide it), and open the URL once it is merged. A paper
   that must be stable cites a tag, a release or a DOI (Zenodo) instead.
4. **Keep in print what a reader needs to judge the screen:** the counts per
   decision and criterion, the counts per theme, how much was never
   screened, and the sample that checks the screen.

Regenerate the file whenever the session changes, in the same commit as the
counts in the text. Worked example: dbosk/introagents,
`studying/literature-search/` (26,559 screened records; 50 works printed).

## Who screened

Scholar records who made each decision (cookbook, "Notes and sessions"),
and the report counts them by source. The method says it in plain words:
which decisions a person made, which a classifier or an agent proposed,
and how many of those the author reviewed. A machine's screening is part
of the method only together with a measure of its error, so the method
includes a **review of a random sample** as a step:

1. After `llm classify` (and any agent decisions), draw a seeded sample of
   the unreviewed discards (and, if kept rows matter, of the keeps):
   `scholar llm sample <session> --discarded -n <N> --seed <K>`. The size
   is the author's call; record the seed.
2. The author reviews every sampled paper, in the drawn order (TUI filter
   `s`, or `sessions decide --source human`). An agent does not review
   the sample.
3. `scholar llm sample <session> --report` gives the reviewed count, the
   number changed, the disagreement rate and its 95% modified Wilson
   interval.
4. The method or the appendix states the sample and the rate, e.g. "Of a
   random sample of 50 of the 412 discards made by the model (seed
   20261118), the author changed 3 (6.0 %; 95 % modified Wilson interval
   …)", citing the interval's source, Brown, Cai and DasGupta (2001,
   doi:10.1214/ss/1009213286), verified per this skill before it is
   cited. The report's "LLM screening" section gives the same sentence
   together with the model, prompt version and dates of the decisions.

A high rate is a finding, not a reason to redraw: say what it means for
the discards that were not reviewed, or have them all reviewed.

## Query table template

The caption goes in the margin (memoir's `sidecaption`; the didactic
package provides a fallback environment for other classes), names the
date and the tool, and **introduces every abbreviation the sensible way
round — full name first, abbreviation in parentheses**: "OpenAlex (OA;
not open access)", "Web of Science (WoS)". No session name.

```latex
% Author's note (verification and reproduction): see the block above the
% hit-list \input at the end of the chapter.
\begin{table}[tbp]
  \begin{sidecaption}{Queries and hits per database, 2026-09-02, the
    tool \texttt{scholar}.  S = supporting query, C = counter-query,
    K = known document.  Databases: OpenAlex (OA; not open access), DBLP,
    IEEE Xplore (IEEE), Web of Science (WoS), Scopus.  The searches have
    no upper limit: the numbers are all hits.  \enquote{--} means that
    the search failed: DBLP answered every query with a page that stops
    automated clients instead of with data, so DBLP could not be
    searched.  Web of Science received the keywords as
    \texttt{TS=(\dots)}, Scopus as \texttt{TITLE-ABS-KEY(\dots)},
    OpenAlex and IEEE as Boolean free text.}[tab:dry-queries]
    \centering\footnotesize
    \begin{tabular}{@{}lp{0.5\linewidth}rrrrr@{}}
      \toprule
      & Keywords & OA & DBLP & IEEE & WoS & Scopus \\
      \midrule
      S1 & \enquote{code clones} inconsistent changes faults & 212 & -- & 14 & 2 & 4 \\
      … \\
      C1 & \enquote{code clones} (beneficial, harmless or \enquote{considered harmful}) & 388 & -- & 61 & 19 & 31 \\
      \bottomrule
    \end{tabular}
  \end{sidecaption}
\end{table}
```

Prefix support queries S, counter queries C (M, *motsökning*, in a
Swedish document), known-item retrievals K, and refer to them by label
in the prose. A Swedish caption is in `didactic-decks`,
`references/house-style-sv.md`. A failed cell gets a
mark the caption explains ("--" above), never 0; a cell answered only
in part gets its lower bound and the same kind of explanation.

## Checklist for the appendix

- [ ] Claim cited at first mention; RQ about the fact; strength stated
- [ ] Method: date, tool, databases + health, side-captioned query ×
      database × hits table with the abbreviations defined; known-item
      retrievals justified and their verification mode stated
- [ ] Every query on every live provider, without a limit; counter vocabulary mirrors support
- [ ] Every concept of the claim has several wordings in the queries (none
      searched by one phrase), taken from passages read before the queries
      were written; the studies that the queries must return are named in
      the method and were returned, one of them found another way
- [ ] No query requires a group for the finding, a list of kinds or more
      than three groups without a reason; one bare query per claim
- [ ] A claim about something that changes: the question asks when and
      with what; a "when, with what" entry per source; each source that
      carries a claim followed forward (citing works by its authors, its
      other citing works, the authors' site), documented as a complement
- [ ] Failed and incomplete cells run again before the screen; tier 1
      given its abstracts first (in the tier, without, looked up, left
      without); no criterion about what a paper reports applied from an
      abstract's silence (`no-fulltext` when the text cannot be had)
- [ ] A search by meaning (or another tool's report) was held against the
      sessions, one question per concept; what it returned that the records
      lack is screened or named in the limitations; a repair after a missed
      study is reported as a deviation, fitted queries marked
- [ ] Criteria declared with their kinds before the screen (`no-abstract`
      too), none swallowing a theme; screened through scholar; expected
      themes never the whole list, one coined for each aspect no theme
      names; `sessions check-rules` lists nothing
- [ ] A theme-oriented question: results per theme (meaning, papers, findings
      with design, population and measure, both sides) and across themes,
      written from the papers read, a sample of each theme read first, every
      cited work in the session (not from `llm synthesize` unless the author
      ran it); the method says how the themes arose and who grouped them
- [ ] Exclusion criteria labelled in the method and used as discard tags; flow counts given per criterion; tier 1 screened; the unscreened rest counted per query and database and a seeded sample of it screened, its rate and interval in the method; negative results worded "none among the N screened of M returned"
- [ ] Method states the search dates, which S2 search answered, the
      deduplication (PRISMA-S item 16; `sessions reconcile`) and who
      screened: decisions by source, a seeded sample of the machine's
      decisions reviewed by the author, its disagreement rate with interval
- [ ] Every agent decision recorded `--source agent`; nothing cited that
      the author has not decided or confirmed; no `--force`
- [ ] Failed searches reported as failed (query table, method,
      limitations), never as 0; every 0 tested with a query known to
      match on that provider; a database that failed every query is
      named as not searched
- [ ] Redone searches recover every baseline item (coverage checked);
      no narration of earlier attempts; no session names in the text
- [ ] Results cite every source (load-bearing ones with verbatim quote and
      locator); corroborations cited with a finding each
- [ ] Limitations paragraph present and honest
- [ ] Conclusion's first sentence answers the RQ
- [ ] Future work: what this search left undone (named sources, dead
      providers) and what the field must study for a surer answer
- [ ] Session classified; hit-list table `\input` at the end, with
      two-sided counts in the caption; for a very large session the works
      read are printed instead, and the URL of the file with every screened
      record stands in a footnote, tracked, opened, and as new as the counts
- [ ] No other export paths, bib file names or CSV columns in the compiled text —
      all in `%` comments
- [ ] Bib: titles containing quotes use `\mkbibquote{…}`; inferred page
      numbers and abstract-only verification are marked in `VERIFIED`
- [ ] Bib validated: `scholar prov check refs.bib --quotes --metadata`, then
      `scripts/check_provenance.py refs.bib`; every "not checked" quote
      fetched (`scholar pdf fetch --text`, `scholar pdf import`) or checked
      by hand, every DOI Crossref does not know checked by hand
