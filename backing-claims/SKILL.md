---
name: backing-claims
description: |
  IMPORTANT: load BEFORE writing ANY claim of fact in any text or reply, asked for sources or not: that something is true, works, helps, is better, common or established; a number; a cause; advice, guidelines or a README naming a benefit ("fewer bugs", "do X because Y"). Nothing from memory, and hedging is no substitute: back it by a two-sided literature review (support AND COUNTER), verified in full text, with provenance; claims about code: prove by running or reading it. Also: (1) adding OR reusing a citation, page number or attribution (inherited ones are NOT verified), "X found that…", (2) the user wants a reference found, a citation checked, or an answer backed by evidence/literature, (3) related-work, background or claims sections, (4) mention of scholar, BibTeX, DOI, arXiv, OpenAlex, Crossref, literature search, (5) a text said to "make no claims needing a search", (6) DELEGATING literature research (load this first). Owns finding, verifying, justifying references (markup: writing-crypto/latex-writing).
allowed-tools:
  - Bash(ssh -o BatchMode=yes -o ExitOnForwardFailure=yes -f -N -D 127.0.0.1:1081 faculty-shell.sys.kth.se)
  - Bash(SCHOLAR_PROXY=socks5h://127.0.0.1:1081 scholar pdf fetch:*)
  - Bash(curl -sL --max-time 40 -x socks5h://127.0.0.1:1081:*)
---

# Backing Claims with Verified References

Back every claim with scientific literature you have **read and verified**, and
**record how you got there**. A citation is a load-bearing claim: it asserts that
a specific source supports a specific statement. This skill makes that assertion
auditable.

The protocol is **format-independent**: a paper, a report, an evidence log, a reply
in conversation. Find → verify → record is always the same; only the *recording
surface* differs (step 5); the appendix section is for papers.

Backing a claim is a **small literature review, in both directions** (step 2): a search for what
*supports* it **and** for what *refutes or qualifies* it. One agreeable source is confirmation, not backing.

## Core principle

**Nothing from memory.** No claim of fact is written because you remember it: not in a paper,
a memo or a README, not in a two-sentence reply. Verify it by the means that fits. A claim about
the world: this protocol; how a thing works counts (a mechanism, a protocol, a definition cites a
textbook or paper you opened). A claim about program code or a system: run it (a test, the command,
the build) or, where it cannot be run, read the code or its documentation (skill `testing`), and say
which. What cannot be verified is left out, and you say so: hedging or a note that the text is unbacked
is not verification. The protocol scales with the claim, from one known source to a full sweep, never to memory.

**Never cite from memory, from a title, or from a search-result snippet.** Open
the source, find the passage that supports the claim, and record it. A reference
that is merely *about the same topic* is not support — the quote must entail the
specific claim, at the claim's scope and strength.

Corollary: **the search tool is free, the documentation is not.** Use any source
you like — `scholar`, Google Scholar, a publisher database, WebSearch, a
colleague's tip — but every reference must carry a reproducible `FOUND-VIA`.

Corollary: **an inherited citation is not a verified one.** A key already in
the `.bib`, or carried over from slides, notes or an earlier draft, asserts
support you have not checked. Verify it against the source the first time you
commit it to prose, and re-verify every **page number** and every **"X
reports/found/shows that…"** attribution you write: those are fresh claims even
when the key is old. Trigger this skill *while writing the sentence*.

This skill owns *find → verify → record*; the citation **markup** belongs to
`writing-crypto` (biblatex `\autocite`/`\ac`) and `latex-writing` (`\cite` family).

## The find → verify → record protocol

### 0. Find the claims first — advice hides its claim in the "because"

The protocol is useless for a claim nobody noticed. Audit the finished text
for claims that carry no citation: every imperative ("follow PEP 8", "use
descriptive names") asserts a **benefit**, and its "because" is an empirical
claim with a two-sided literature. Verifying that the convention exists
and says what you quote backs the *attribution*, not the *benefit*. "This
text makes no claims needing a search" is itself a claim: list the
imperatives and test each. Details: `references/claim-audit.md`.

### 1. State the claim precisely

Write the claim as one sentence and note its **scope** (population, domain),
**strength** (does it say *causes*, *correlates*, *can*, *always*?), and whether
it needs a **primary** source (an original finding/definition) or a **survey**
(an established consensus). The reference must match all three. For a claim about something
that is replaced (software, a model, a price, a law), **when and with which version** is scope: the
question asks it and each source gets a "when, with what" entry (appendix guide, "A claim about something that changes").

### 2. Find — a small review in both directions, not a single confirming hit

**Search topic-driven, not author-anchored.** Query by *concept*, screen what
surfaces, and only then verify. Starting from a list of expected names (the
"usual suspects") is confirmation bias in search form: it finds what you
already believed and misses the systematic review or the competing strand
sitting one query away. Author-anchored *retrieval* is fine once discovery is
done (fetching a known paper's full text); author-anchored *discovery* is not.

**Search both directions.** For every load-bearing claim, run at least one
**counter-search** — a query phrased to surface literature that *refutes,
contradicts, or qualifies* the claim ("criticism of X", "X does not hold",
"limitations of X", the rival theory's terms). Three outcomes, all recorded:

- *Refuting work found* → do not bury it. Soften the claim to what survives,
  or cite both sides ("X reports…, though Y found…"). A claim stated over
  known counter-evidence is worse than an uncited claim.
- *Qualifying work found* (holds only in a subpopulation, era, or method) →
  narrow the claim's scope to match.
- *Nothing found* → record the counter-query and its emptiness. Absence of
  refutation after a real search is itself part of the claim's backing;
  an unrun counter-search is not.

`scholar` is preferred because it records the query for you and searches several
databases at once. See `references/scholar-cookbook.md` for the non-interactive
recipes (`search`, `rq`, `enrich`, `verify`, `prov`, `providers`, `syntax`,
`notes`, `pdf`). Run each claim's (or claim-cluster's) searches under a named
session (`search -n <claim-slug>`): support and counter queries in one record.

```bash
scholar search "authenticated encryption generic composition" -p s2 -p dblp -f bibtex
scholar search "authenticated encryption composition insecure attacks" -p s2 -p dblp -f bibtex   # counter-search
scholar rq "How do LLMs support novice programming?" -p openalex -p dblp -l 0
```

**Query several providers, and check they are actually alive.** A "not
found" under a narrow or degraded provider set is not a real negative.
**Search and enrich through the KTH tunnel** (cookbook, "Network route"):
only there does Scopus return abstracts; on the WARNING `scopus: serving
cached standard-view results`, `scholar cache clear --provider scopus`.
Run **`scholar providers check`** first (`Route: proxy …`) and record it. DBLP
serves API clients an anti-bot page (since September 2026): record it as
unavailable. Query at least s2 + openalex (+ dblp while it answers), plus
wos/scopus (strong for older and non-CS/education literature) when keys are
configured. OpenAlex matches full text, stemmed: also run `--in
title-abstract`; in full text require phrases, sample a wide answer before
fetching it (cookbook, "Limits"). S2 sends Boolean queries and `-l 0` to its
bulk search, plain words with a limit to a relevance search that stops at 1000:
the method names which one answered (`s2 (via bulk)`).
**A failed search reads as failed, never as 0**: `sessions show` gives each
query × provider cell as a count, `failed (reason)` (also `skipped: …`),
`N, incomplete (reason)`, `N of M (capped at L)` or `N after k retries`;
run a failed or incomplete cell again **before the screen**, copy one that
stays failed as *failed* (not searched), redo a capped one. **A 0 is
tested before it is recorded**: send that provider one query known to match
(`references/appendix-guide.md`, "Provider quirks that fake a negative").

**Keyword search is for discovery; use field/DOI retrieval for a known
item.** Relevance ranking buries older and grey-literature works under
recent hits, so a paper you *know* exists can sit off the first page on
every provider. Retrieve it directly: OpenAlex `works/doi:<doi>`, Crossref
`works/<doi>`, or a field search (WoS `TI=`, Scopus `TITLE()`, arXiv
`ti:`) — recipes in the cookbook, "Known items".

**The user's own library may hold it.** Before declaring a book or closed-access
paper unobtainable, search the user's reMarkable (`remarkable_browse(query=…)`,
then `remarkable_read(…, content_type="raw", grep=…)`; a subagent reads page by
page) and the backup on `ssh pepper`, then try the university's access. Record
it as `FOUND-VIA: known item, read on the user's reMarkable (<tablet path>)`.

**Grey literature may be in none of them.** DOI-less conference papers,
dissertations and tech reports are often absent from every provider: an empty
`TI=`/`TITLE()` search means "not indexed here", not "does not exist". Reach
them via **Google Scholar**, **citation chaining** or the **author's/publisher's
own copy**, and say so in `FOUND-VIA` ("not returned by provider search; …").

**Complementary sources are allowed — and every one of them is documented.**
Google Scholar, a publisher site, alphaXiv, WebSearch + WebFetch, Crossref/
OpenAlex/DataCite REST lookups, the `deep-research` skill for hard/contested
claims: use them whenever `scholar` is down, rate-limited, or does not index
the venue (grey literature, ACM proceedings when `s2` is dead). The rule is
not *which* tool but *what is recorded*: **capture the tool and the query/URL
verbatim** in `FOUND-VIA`/`COUNTER`, **and** list every non-`scholar` search
(tool, verbatim query, date, retained/dropped) in the search-protocol
appendix or the deliverable's evidence log. A complement that is not written
down did not happen; one written down is as good as a `scholar` session
(cookbook: how to phrase each source's `FOUND-VIA` line).

Phrase **counter-searches with field syntax** (WoS
`TS=("cyclomatic complexity" AND (critique OR criticism))`, Scopus
`TITLE-ABS-KEY(...)`): natural-language counter-queries such as
"maintainability index criticism limitations" returned only off-topic hits
on WoS/OpenAlex, so a "nothing found" from them is not a real negative.

Eight rules that reviews added (details: `references/appendix-guide.md`):

- **Same queries, all providers.** Every query, support and counter, with the
  same keywords on the same live providers; record the query × provider matrix.
- **Vocabulary symmetry.** The counter-search uses every concept term of the
  support search, plus the field's indexed names ("code clones" for "DRY").
- **Several wordings per concept, fixed before the queries.** Synonyms, noun and verb, the
  bare word; read the words authors use in a passage search first (appendix guide).
- **Require the subject, never the finding.** No AND-group for the result's direction, no list
  of kinds, at most three groups; one bare query per claim ("What a query may require").
- **Known studies must come back.** Name a few relevant studies in the method, one of them found
  another way than by the queries' words; a query that returns none on its concept is reworded.
- **Follow each cited source forward** before its claim is written in the present tense: citing works
  by its authors, its other citing works, the authors' site (cookbook, "Works that cite a source").
- **Check by meaning.** The record shows what was found, not what was missed: per concept,
  `scholar sessions check <sessions> -s "<question>"`; a relevant work in no session is a gap.
  A ranked list has no honest stopping point: it informs and checks, never counts or says "none found".
- **Search without a limit; screen in tiers; sample the rest; say what was not screened.** Always `-l 0`, one session per claim; tier 1
  screened, the rest counted and sampled ("Screening in tiers"). A sample cannot find rare works: named models or products get a query requiring the names.

**No `scholar` in the environment?** Run the same two-sided searches with
WebSearch and verify existence and content directly (`api.crossref.org/works/<doi>`,
`api.openalex.org/works/doi:<doi>`, WebFetch of the publisher's or issuer's page).
A source that cannot be verified is **dropped and recorded as dropped**, never cited.

`scholar snowball`, `scholar tuxedo` and `scholar search --review` are interactive TUIs: **do not** drive them from an agent.

### 3. Screen into supporting / refuting / qualifying, then pick

Sort the combined results of the support- and counter-searches into three
piles — **supports**, **refutes/contradicts**, **qualifies** — before picking
anything. This sorted screen *is* the small literature review; it decides
whether the claim survives as stated, gets narrowed, or gets a two-sided
citation. Only then pick which source(s) to cite, and record **why this one**:
primary source vs survey, canonical/most-cited, reputable venue, appropriate
year, closest match to the claim's scope. When the choice is non-obvious, note
the alternatives you rejected and why — that reasoning is the `PICKED` field.
Compare **evidence grades across the whole supports pile** first: a refereed
experiment over a vendor's demonstration (`references/verification-checklist.md`).
**Every criterion's kind is declared before the screen** (scholar #793): inclusion (a keep
needs one) or exclusion (a discard needs one; a mnemonic of two or three words, `new-scheme`
not X1; appendix guide, "Exclusion criteria"). Write the research context, declare the criteria
(`sessions labels S define TAG "…" --kind …`); a theme is a topic, never a reason, and no
exclusion criterion may swallow one. The question decides exploratory (themes are the result) or
hypothesis-testing (a verdict): `references/themes-and-synthesis.md`.
**No abstract:** tier 1 gets its abstracts *before* the screen: enrich (`scholar
enrich <s> --pending-only --fields abstract`), then look up by hand what the
tier still lacks (appendix guide, "Screening in tiers"); the rest is excluded
as `no-abstract` (declared `--kind exclusion`), counted, and never called "adjacent" from its title; a DOI
or URL with no abstract or full text behind it does not save a record. **A
criterion about what a paper reports** (no subgroup split, no control group) is
not applied from an abstract's silence: full-text check, else `no-fulltext` ("Exclusion criteria").
A machine summary (`tldr`) screens only, marked as such; it is never evidence.
When several independent strands (different subfields, different query
framings) converge on the same answer, say so — convergence across strands
backs a claim more strongly than any single source.

**Relevance is about bearing on the claim, not novelty.** A source that makes
the *same* point as one you already cite is **corroboration**: additional
support strengthens the claim, it does not weaken it. Never discard a source
from the "supports" pile because it is "redundant" or "already covered" —
that quietly biases the review toward under-citing agreement. Cite the
strongest/most-central source(s) for economy, and record the rest as
**supporting** (corroborating), not as excluded.
**Corroboration is cited, not exported**: each corroborating source gets a
verified bib entry (full text where obtainable, else abstract-level and
flagged in `VERIFIED`) and a citation with its one-clause finding in the
appendix. "Six further studies agree, see the export" is not a citation.

### 4. Verify applicability (the double-check)

Read the **actual source**, not just the title:

```bash
scholar enrich "<session>"            # fill in missing abstracts via DOI
scholar pdf fetch --text "<pdf-url-or-doi>" ...  # into scholar's PDF cache, no viewer; one row per source
scholar pdf quote "<pdf-url>" --claim "<the claim>"   # proposes QUOTE passages; the judgement stays yours
scholar verify "<session>"            # flag retracted/corrected/superseded papers
# or WebFetch the publisher/arXiv page to read the relevant section
```

**Fetch every full text through scholar's cache, never with a bare `curl` or
WebFetch into a scratch directory.** `scholar pdf fetch` (DOIs or URLs) puts
the file in the PDF cache (`scholar pdf path`) for every later session; `--text`
writes its text beside it. Never `scholar pdf open` from an agent: it launches
the system viewer. A plain-text source (an RFC `.txt`, an HTML page) cannot be
cached this way — record its URL and access date in the provenance block instead.

**A closed-access paper is fetched through the university network**, via
a SOCKS tunnel whose commands are this skill's `allowed-tools`. Try
`scholar pdf fetch` through the tunnel first (`SCHOLAR_PROXY=socks5h://…`).
Only when the publisher refuses it, or for an HTML book (with a cookie jar),
is curl through the tunnel the one allowed exception to the rule above. A
bot check (Cloudflare) or a login form actually served is a stopping point,
never something to get around; **a redirect through a login host is not**,
so read the redirects first. Details: `references/closed-access.md`.

Extract a **verbatim** passage that supports the claim, and apply the tests in
`references/verification-checklist.md` (scope/strength match, primary vs
secondary "citation of a citation", over-claiming, contested/retracted work,
predatory venue, quote actually *entails* the claim). If the source does not
genuinely support the claim, discard it and return to step 2 — do not weaken the
quote to fit. Escalate hard or contested claims to the `deep-research` skill.

### 5. Record provenance, then emit the citation

The provenance fields — `CLAIM`, `FOUND-VIA`, `PICKED`, `QUOTE`, `VERIFIED`,
`COUNTER`, `DATE` — are format-independent; only where they live depends on the
deliverable. In a paper, write them as a comment block **immediately above** the
BibTeX entry, then write the citation in the project's style (defer to
`writing-crypto` / `latex-writing`). In any other deliverable (a report, memo,
evidence log, or answer), record the same fields per source in the deliverable's
own log or notes — a citation without them is unbacked regardless of format.
Full schema and worked examples: `references/provenance-format.md`.

```bibtex
% === provenance: BellareNamprempre2000 ===
% CLAIM: Authenticated encryption provides both confidentiality and integrity.
% FOUND-VIA: scholar search "authenticated encryption generic composition" -p s2 -p dblp
% PICKED: canonical, most-cited primary source that defines the notion (not a survey).
% QUOTE (§1): "an authenticated encryption scheme ... provides both privacy and authenticity"
% VERIFIED: full-text PDF read; applies because it defines AE as exactly C+I.
% COUNTER: scholar search "authenticated encryption composition insecure
%   attacks" -p s2 -p dblp -- surfaced attacks on *specific compositions*
%   (E&M with weak MACs), none refuting the definition itself; claim stands.
% DATE: 2026-06-24
@inproceedings{BellareNamprempre2000, ... }
```

Required fields: `CLAIM`, `FOUND-VIA`, `PICKED`, `QUOTE`, `VERIFIED`
(first word `full-text` or `abstract`), `COUNTER` (`DATE` recommended).
`COUNTER` is the counter-search query and its outcome — refuting/qualifying
work found (and how the claim was adjusted), or "none found, searched:
<query>". You do not have to type the skeleton by hand:

```bash
scholar search "..." -f bibtex+prov     # pre-wrapped, FOUND-VIA + DATE filled; add COUNTER
scholar prov found-via "<paper-id>"     # `scholar search` line(s), also for rq; "Not reproducible:" → cookbook
scholar prov export refs.bib --in-place # write notes' provenance blocks above entries
scholar prov import refs.bib            # pull .bib provenance blocks back into notes
```

Validate any `.bib` you touch:

```bash
scholar prov check refs.bib --quotes --metadata  # structure; QUOTEs in cached full texts; metadata vs Crossref
scripts/check_provenance.py [--quotes --text KEY=paper.pdf] refs.bib  # the skill's rules; QUOTEs in other texts
scripts/check_quotations.py --bib refs.bib text.tex  # each \enquote of the text is in a stored QUOTE: read every one it lists
```

"Not checked" is not a pass. A QUOTE without a cached full text is unverified: fetch the text (`scholar pdf fetch --text`, `scholar pdf import`) and run again, or check it by hand. A DOI
Crossref does not know (no DataCite fallback) leaves its metadata to be checked by hand.

**Self- and companion-references are references too.** Their author names come
from the source repo's `\author{}` block, never from memory (a fabricated
co-author is the canonical failure). After any bib work run `scholar prov check --metadata`:
titles must be equal after folding case, accents and punctuation (a subtitle Crossref lacks is a note); investigate errors.

Bib hygiene the reader sees (quoted titles, inferred pages, changed keys): `references/provenance-format.md`.

## Mirror the searches into a paper appendix

When the citations belong to a paper, the searches must also surface as a
**backing appendix** in the paper itself — **one chapter per backed claim,
each a short, reproducible, self-contained paper** that a reader without the
repository can follow. `references/appendix-guide.md` is the authority
(skeleton, rules, LaTeX templates, checklist); the essentials:

- **By claim, not by search episode.** Each chapter opens with the *factual
  claim* as its research question ("Is X true? How well-established is X?"),
  never a question about a reference. Split mixed claims: *origin* ("from
  author A") is a known-item verification; *establishment* ("an established
  method") is an empirical claim about status in the field that the
  originator's paper cannot back — it needs evidence of adoption **and** a
  counter-search. "The belief is a known-item verification" written about
  anything containing "established/standard/proven" is the tell that you
  are backing the reference instead of the fact.
- **Mini-paper skeleton:** intro (claim cited at first mention, RQ, strength) →
  method (date, providers and their health, session name, a **query × provider
  × hits table**, how known items were retrieved and verified) → results per
  sub-question (per theme for a theme-oriented question) with every source cited → discussion and limitations → conclusion
  whose first sentence answers the RQ → **future work** (what this search left
  undone; what the field must study for a surer answer) → the **full classified hit list** (very large: a file, see below).
- **Self-contained.** Every source cited with a full reference; URLs as bib
  entries or footnotes, never inline; corroborating studies cited with a
  finding each. **No export paths, bib file names or CSV columns in the
  compiled text** — those are for the author and go in `%` comments next to
  the table's `\input` and in the bib provenance blocks.
- **Redo, don't narrate — and never do worse.** A search that was author-driven, partial,
  malformed, capped or noisy is redone under the rules and only the redone search is documented. A redo recovers every
  relevant result of the search it replaces, by improving the *concept*
  queries, never by searching for the missing paper by name.
- **The hit list is classified and included.** Every criterion first gets this review's meaning and
  its kind (`scholar sessions labels`, cookbook). Tier 1 and the sample get one of supports-claim /
  qualifies-claim / adjacent-subtopic / off-topic-false-hit per paper (`llm classify --no-examples
  --allow-new-tags`, or agents; themes: themes-and-synthesis.md, section 5), the criterion on
  discards, a reason in words and the themes coined while screening. An agent decides with `sessions
  decide --source agent` (never `--force` over the author); a machine's keep is kept, the author's
  check is shown apart (*cited*: `--cited-from`); the author reviews a seeded `scholar llm sample`
  ("Who screened") and decides single papers with `sessions decide -i`, never in chat. Then `scholar
  sessions export <session> -f table --bearing-only --lang <en|sv> …` ("The hit-list table"). A
  discarded row never counts as evidence; the caption counts both sides. **Very large session** (over ten
  pages): print the works read, and give in a footnote the URL of a file with every screened record.

Run each round's searches under one named `scholar` session per paper; commit its
`sessions export` output (the audit record) with the appendix update. If scholar
cannot read a session file, restore `<name>.json.bak`; never write a new one over it.

## Delegating research to subagents

A subagent (Agent tool, Workflow script, teammate) inherits only its prompt,
not this protocol: three agents once cited WebSearch snippets with no `scholar`
session to audit. So the **orchestrator loads this skill first** and starts
the subagent prompt with this preamble (adapt the slug and paths):

```
Load the `backing-claims` skill (Skill tool: skill="backing-claims") and
follow it. Everything through the KTH tunnel (SCHOLAR_PROXY=socks5h://
127.0.0.1:1081; Scopus abstracts need it). Run `scholar providers check`,
record the live providers (dblp fails: record it). Run EVERY search
under one named session:
  scholar search "<topic query>" -n <claim-slug> -l 0 -p dblp -p wos
    -p ieee -p openalex -p scopus -f bibtex+prov
Never lower the limit (-l 0 = all results). Screen tier 1 and a seeded sample
of the rest (appendix guide, "Screening in tiers"); report both and the counts.
Run every query -- support AND counter -- on the SAME full set of live
providers (the same keywords, translated into WoS TS=(...) / Scopus
TITLE-ABS-KEY(...)) and record a query x provider x hits matrix, copying failed
cells from `scholar sessions show` as failed, never 0; test every 0
with one query known to match on that provider. If an earlier
query in the session was author-driven, partial or malformed, rerun it
properly and mark the old one superseded; a redo must recover every
relevant result of the search it replaces -- close gaps by improving the
concept queries, never by searching for the missing paper by name. Search
topic-driven (by concept), not by author name, and give every concept
several wordings (synonyms, noun and verb, the bare word), never one exact
phrase. A query requires only the subject: no AND-group for the finding's
direction, no list of kinds, at most three groups, one bare query per claim.
Run failed cells again before screening; give tier 1 its abstracts first
(enrich, then hand look-ups); never call a record without one adjacent from its
title. For a claim about something that changes, note when and with which
version each source's data were collected, and follow each cited source forward
(citing works by its authors, others, the authors' site), recorded like any
complement. Retrieve known items by DOI (curl api.crossref.org/works/<doi>) or
field search (scholar search 'TI=(...)' -p wos). For every claim run
COUNTER-searches that reuse every concept term of the support searches plus the
field's indexed names. Verify each source by opening it (scholar pdf quote /
WebFetch of the publisher or an OA copy) and capture a VERBATIM quote with
locator. Corroborating sources get verified entries too (abstract-level flagged
as such), not a mention. alphaXiv, WebSearch and WebFetch MAY complement
scholar, but every such query must be recorded verbatim (tool, query, outcome)
in FOUND-VIA/COUNTER and in a
"Search protocol" section of your report. Before screening, write the research context (scholar llm
context S "<question; criteria; what the review is interested in>") and declare every criterion with
its kind (scholar sessions labels S define TAG "<meaning>" --kind inclusion|exclusion; no-abstract
too). Classify tier 1 and the sample, NOT the rest: report its size and cost, the author decides
(scholar llm classify --no-examples --allow-new-tags; tags supports-claim / qualifies-claim /
adjacent-subtopic / off-topic-false-hit, the labelled criterion on every discard, a reason in words;
expected themes may be declared, never as the whole list (until scholar #872, --allow-new-tags
treats every listed tag as closed: for an exploratory review prefer agents briefed per aspect; after
a classify run count its coined themes, read a sample of keeps); coin a theme for each aspect of
interest no theme names, define it --kind theme, merge near-duplicates; no exclusion criterion may
swallow a theme; screen only through scholar; decide what it leaves pending with scholar sessions
decide --source agent, never --force; read low-confidence and qualifying rows yourself; scholar
sessions check-rules S lists nothing) and export it (scholar sessions export). Group and analyse the
themes yourself: scholar sessions export S -f csv, kept rows whose tags hold the theme (until
scholar #865); read a sample of each theme before writing on it; add every cited work (scholar
sessions add). Log each stage in <slug>-progress.md (a restart loses nothing); prefix scratch files
with <slug>; scholar failing with an import error or "command not found" is being reinstalled: wait,
rerun, never record it. Write a .bib with a provenance block (CLAIM / FOUND-VIA / PICKED / QUOTE /
VERIFIED / COUNTER / DATE) above every entry to <scratchpad>/<slug>.bib and run scholar prov check
--quotes --metadata and <skill>/scripts/check_provenance.py on it. Sources you cannot verify are
listed as DROPPED, never cited. Write the COMPLETE report to <scratchpad>/<slug>-report.md (agent
replies are truncated at ~4 KB) and reply with a one-paragraph summary plus the paths.
```

Agents reading one session's full texts in parallel share scholar's tools: `references/agents-with-tools.md`.
When the reports arrive, read the `.bib` files, not the summaries; merge them (deduplicate: one work often has two
keys); build the appendix from the search protocols. Papers not obtained go to the user as todos (`nytid-todo`).

## Anti-patterns

| ✗ Wrong | ✓ Right |
|---------|---------|
| Cite a paper by its title or abstract snippet; a survey for a primary finding. | Read the source; paste the verbatim `QUOTE` that supports the claim; cite the primary source, surveys only for "it is well established that…". |
| `QUOTE` is on-topic but doesn't entail the claim; over-claim. | `QUOTE` matches the claim's scope **and** strength, or pick a better source or soften the prose. |
| No record of how the paper was found. | `FOUND-VIA` records the exact, reproducible query/source. |
| Search only for confirmation (one agreeable source, then stop). | Small review both ways: support-search **and** counter-search; sort into supports/refutes/qualifies; record `COUNTER`. |
| Discover literature by querying expected author names. | Discover topic-driven (by concept); use names only to *retrieve* already-identified works. |
| Refuting/qualifying work found but not mentioned. | Soften or narrow the claim, or cite both sides — never state a claim over known counter-evidence. |
| Drop a source as "redundant" because it agrees with one already cited. | Keep it as corroboration — convergent support strengthens the claim; cite the strongest for economy and list the rest as "supports the claim". |
| Screen the full hit-list from titles alone. | Enrich abstracts, classify against a stated research context (`scholar llm classify`) with confidence, then override the model's weak/wrong calls by reading. |
| Verify that a convention exists and says what you quote, and call the advice backed. | The primary source backs the attribution; the advice's *benefit* ("because it helps the reader") is a separate empirical claim — audit it two-sidedly (`references/claim-audit.md`). |
| Back "X is an *established* method" with a quote from X's originator. | The originator shows X was *proposed*, not *adopted*; investigate establishment (formalization, textbooks, adoption, descendants) AND counter-search for criticism — a two-sided review. |
| One exact phrase per concept; trust a search because its query table looks complete. | Several wordings per concept; named studies that must come back; a search by meaning held against the sessions (`scholar sessions check`); a missed study traced, repaired by concept and reported. |
| Every query ANDs a group of words for the expected result; a study's result is stated in the present tense without asking whether it was repeated. | Queries require the subject only, one bare query per claim, the direction sorted in the screen; the evidence dated and each cited source followed forward (appendix guide). |
| Search one or two providers; trust a "not found"; record a failed search as 0. | Query several (`s2 openalex dblp wos scopus`); run `scholar providers check` first; copy `failed (reason)` cells as failed — a failed cell is "not searched". |
| Delegate a literature search with "use WebSearch/alphaXiv" and no protocol. | Load this skill first; the subagent prompt carries the preamble above (named `scholar` session, counter-searches, provenance `.bib`, documented complements, report to a file). |
| "Six further studies agree — they are in the export." | Each corroborating study verified, in the bib, and cited with its one-clause finding. |
| Record an agent's screening as the author's, or cite what only a machine kept. | `sessions decide --source agent`; the author confirms or reviews a sample; a reviewed `llm sample` measures the machine's error. |

## Reference files

| File | Content | Search patterns |
|------|---------|-----------------|
| `references/provenance-format.md` | Full provenance schema, field semantics, worked examples, `FOUND-VIA` for a `scholar rq` session, what `scholar prov check` and `check_provenance.py` check (`--quotes`) | `FOUND-VIA`, `QUOTE`, `VERIFIED`, `COUNTER`, `--quotes`, `multi-line` |
| `references/claim-audit.md` | Finding the claims that carry no citation: advice, conventions, "because" clauses, "no claims" statements; the PEP 8 case | `imperative`, `benefit`, `because`, `no claims` |
| `references/verification-checklist.md` | Applicability tests for deciding whether a source really supports a claim | `scope`, `primary vs secondary`, `over-claim`, `retraction`, `venue`, `tldr`, `evidence grades` |
| `references/scholar-cookbook.md` | Non-interactive `scholar` recipes (incl. `bibtex+prov`, `prov`, `verify`, `pdf quote`), provider health and failed searches, OpenAlex full text (stemmed) vs `--in title-abstract`, refining a full-text answer locally (sample, guarded fetch, narrow by groups), works that cite a source (`sessions chain`), what a search missed (`lint`, `sessions known`, `retry`, `explain-miss`, `add`), search by meaning (`sessions check`, tools and limits), decision sources and the LLM sample, label meanings and kinds (`sessions labels`), paging caps and probing totals (`-l 1`), the author's `decide -i`, `llm ask`, copies, enriching for screening, sessions and `.bak`, proxy, cache, citation keys + how to phrase `FOUND-VIA` for non-`scholar` sources | `providers check`, `Not reproducible`, `failed (`, `capped at`, `via bulk`, `--source agent`, `llm sample`, `sessions labels`, `decide S --doi X -i`, `llm ask`, `reconcile`, `title-abstract`, `stems every word`, `Refine a full-text`, `cites:`, `sessions check`, `pending-only`, `.json.bak`, `--proxy`, `cache clear`, `citation keys`, `bibtex+prov`, `WebFetch`, `Probe the totals`, `--kind` |
| `references/closed-access.md` | Fetching subscribed full texts through the KTH SOCKS tunnel: the allowed commands, `SCHOLAR_PROXY`, which publishers answer, curl vs `scholar pdf fetch`, bot checks, leftovers as todos | `tunnel`, `SCHOLAR_PROXY`, `socks5h`, `Cloudflare`, `user agent` |
| `references/scholar-enhancements.md` | Record of what shipped in scholar for this skill (provenance, audit table, honest failures, session integrity, proxy), the commands of December 2026 for what a search missed (#373 to #380), and the open gaps with the work-around for each | `shipped`, `PR`, `gh issue`, `future ideas` |
| `references/appendix-guide.md` (+ `screening-tiers-evidence.md`, `screening-tiers.bib`: the literature behind the tiers) | The backing appendix as a short reproducible paper: skeleton, self-containment rules, query-table template, hit-list table generation, checklist; query wording, what a query may require, known studies, the check by meaning, what to do about a missed study (the group-by-group test), dating the evidence of a claim that changes, following a cited source forward; tier-1 abstracts, criteria about what a paper reports; dates, deduplication, who screened (sample) | `Self-contained`, `Who screened`, `PRISMA-S`, `Same queries`, `Vocabulary symmetry`, `several wordings`, `may require`, `must return`, `search by meaning`, `missed`, `group by group`, `something that changes`, `forward`, `has its abstracts`, `needs the paper`, `Query table`, `-f table`, `very large session` |
| `references/themes-and-synthesis.md` | Two kinds of review (exploratory: themes are the result; hypothesis-testing: a verdict); label kinds (inclusion, exclusion, theme) and their rules, `sessions labels … --kind`, `check-rules`, `no-abstract` as a former default; no criterion swallows a theme; screening only through scholar; the research context asks what is of interest, as questions; expected themes declared but never the whole list, one coined for each aspect no theme names (classifier and #872, agents, merges, late themes); a theme-oriented question and its report; who does the analysis (by default the agent, from the CSV export filtered by theme until #865); the user's tools `llm themes` (interactive) and `llm synthesize` (paid, `--dry-run` first) | `exploratory`, `hypothesis-testing`, `kind`, `check-rules`, `former`, `swallow`, `outside scholar`, `interested in`, `expected`, `each aspect`, `#872`, `Merging`, `theme-oriented`, `Who does`, `export, read`, `llm themes`, `#865` |
| `references/agent-screening.md` | AI agents screening a session through `sessions decide --source agent --verdicts-file`: context and labels with their kinds first, themes coined by screeners, enrich first, batches of ≤100, the brief (no defaults, no shared reasons; the screener writes scholar's verdicts file), one writer, rule 3 for records without an abstract, rule 4a and the full-text list, look-ups, blind second screen (`llm ask --by`/`--without-decision`, `--read-only`), adjudication, spot check, borderline band, who-read-what in the Method; scholar's checks every batch must pass before it is written (`--sheet --dry-run --strict`: sheet rows and order, labels, shared and templated reasons, runs, flat confidence, quotes) and the two it leaves to the writer | `--source agent`, `--verdicts-file`, `--strict`, `defaulted`, `shared reason`, `templated`, `blind`, `borderline` |
| `references/agents-with-tools.md` (+ `scripts/check_lost_signs.py`) | Several agents reading a session's full texts in parallel with scholar's own tools from one shared server (`scholar mcp`): labels and examples, search, regular expressions, `near`, outline, passages; blind mode; how to start the agents, the brief, checking the quotes | `MCP`, `parallel`, `search_text`, `--blind`, `--decide`, `lost minus` |
| `scripts/check_provenance.py` | The skill's own rules on a `.bib`, after `scholar prov check`: VERIFIED level, causal or quantitative claims read only in the abstract, COUNTER wording and `see <key>`, DATE, QUOTE location; `--quotes` in texts scholar does not hold (`--text`, `--fulltext-dir`, the `file` field) | `--quotes`, `--text`, `--fulltext-dir` |

## Workflow checklist

- [ ] Text audited for uncited claims: every imperative's benefit, every "because", every "no claims here" statement
- [ ] Claim stated with scope and strength; for a claim about something that changes, when and with which version, per source
- [ ] Found via recorded, reproducible, **topic-driven** queries (names only for retrieval)
- [ ] Several providers queried and their **health checked** (`scholar providers check`); known items retrieved by DOI/field search, not buried keyword ranking
- [ ] **Counter-search run** and its outcome recorded (`COUNTER`): refuting/qualifying work handled, or "none found"
- [ ] Criteria declared with their kinds before the screen; results screened into supports / refutes / qualifies; discards tagged with their labelled exclusion criterion, none swallowing a theme; screened through scholar; expected themes never the whole list, one coined for each aspect no theme names, defined, near-duplicates merged; `sessions check-rules` clean; claim adjusted if needed
- [ ] The kind of review settled by the question; an exploratory one reported per theme (two-sidedly) and across themes, grouped and analysed by the agent from the export and the papers it read, a sample of each theme read first, every cited work in the session (`llm themes`/`llm synthesize` only when the user does the analysis)
- [ ] Agent decisions recorded `--source agent`, none cited unconfirmed; a seeded `llm sample` reviewed by the author, its rate in the method
- [ ] Picked with a written rationale among alternatives; source actually read (abstract or full text), not just the title
- [ ] Verbatim supporting quote captured, entails the claim; provenance block written above the entry; `scholar prov check --quotes --metadata` and `check_provenance.py` pass, nothing "not checked" left unverified
- [ ] Citation emitted in the project's markup style (writing-crypto / latex-writing)
- [ ] Every query run on every live provider, **without a limit**; counter vocabulary mirrors support (matrix recorded, failed cells marked failed, never 0); failed cells run again before the screen; no query requires the finding, one bare query per claim; an open question also gets, per concept, a query that names no expected theme (`references/themes-and-synthesis.md`, section 5); tier 1 given its abstracts, then screened, the unscreened rest counted, sampled and stated; every concept in several wordings; a search by meaning held against the sessions; each source that carries a claim followed forward
- [ ] Appendix self-contained: claim cited at first mention, corroborations cited, classified hit-list table included (very large session: its URL in a footnote), no other export paths/URLs in the compiled text (`references/appendix-guide.md` checklist)
