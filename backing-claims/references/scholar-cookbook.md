# `scholar` cookbook (non-interactive) + other sources

`scholar` (PyPI `scholarcli`, on `PATH` as `scholar`; source at
`~/devel/scholar`) is the preferred way to find literature because it searches
several databases at once and records the query. Use only its **non-interactive**
subcommands from an agent.

> **Out of scope (interactive TUIs):** `scholar snowball`, `scholar tuxedo`,
> and `scholar search --review`. Do not drive these from an agent.

> **Version note:** `-f bibtex+prov`, `pdf quote`, and `verify` ship in
> `scholar` ≥ 1.20; the `prov` command group (`found-via`, `import`, `export`)
> landed shortly after. Non-interactive **named sessions** (`search -n`
> persisting without `--review`) and headless decisions (`sessions decide`)
> ship in ≥ 1.25 (dbosk/scholar#66). The failure records, session
> integrity, `--proxy`, `cache clear --include-llm` and `sessions decide
> --confidence` described below come from dbosk/scholar PRs #115–#118,
> #124 and #125 (October 2026, no version bump): if `scholar --help` has
> no `--proxy`, the installed scholar predates them. `search --in
> title-abstract`, `-p openalex-semantic`, `sessions check`, `enrich
> --pending-only --fields`, `cache clear --provider` and the OpenAlex
> prepaid credit in `providers check` come from PRs #142–#147 (merged
> 2026-11-18): if `scholar sessions check --help` fails, the installed
> scholar predates them. Decision sources (`sessions decide --source
> agent`), `llm sample`, `sessions reconcile`, per-provider search records
> with totals, caps and dates, and the S2 bulk search come from PRs
> #149–#184 (merged 2026-11-18, `scholar-enhancements.md`): if `scholar llm
> sample --help` fails, the installed scholar predates them. If a command
> is missing, upgrade: `pipx upgrade scholarcli` (or reinstall from
> `~/devel/scholar`).

## Table of contents

- [Providers and keys](#providers-and-keys)
- [Searching](#searching)
- [Limits: never cap a search](#limits-never-cap-a-search)
- [Known items](#known-items)
- [Works that cite a source](#works-that-cite-a-source)
- [What a search missed](#what-a-search-missed)
- [Search by meaning](#search-by-meaning-a-check-not-the-record)
- [Research-question search](#research-question-search)
- [Reading the source (verification)](#reading-the-source-verification)
- [Provenance commands](#provenance-commands)
- [Notes and sessions](#notes-and-sessions)
- [Network route and identity](#network-route-and-identity)
- [Cache](#cache)
- [Writing `FOUND-VIA` for each source](#writing-found-via-for-each-source)

## Providers and keys

```bash
scholar providers       # which providers are available (key-configured)
scholar syntax          # per-provider query operators (AND/OR/NOT, phrases, fields)
```

| Provider | `-p` name | Key needed |
|----------|-----------|------------|
| Semantic Scholar (two endpoints, see below) | `s2` | optional (`S2_API_KEY`) |
| OpenAlex | `openalex` | optional (`OPENALEX_API_KEY`; `SCHOLAR_EMAIL`) |
| DBLP (CS) | `dblp` | none (blocked for API clients since Sep 2026) |
| arXiv (preprints) | `arxiv` | none |
| HAL (French open archive) | `hal` | none |
| Preprint servers via OpenAlex | `ssrn`, `biorxiv`, `medrxiv`, … or the group `-p preprints` | none |
| OpenAlex search by meaning (ranked top 50, a check, never by default) | `openalex-semantic` | as `openalex` |
| Web of Science | `wos` | required |
| IEEE Xplore | `ieee` | required |
| Scopus | `scopus` | required |

**Use all configured providers, not just the keyless ones.** On this
machine the WoS, Scopus, IEEE and S2 keys are set (check with
`env | grep -E '^(WOS|SCOPUS|IEEE|S2)'`) — "key required" in the table
means *a key*, not *no access*. When S2 throttles the key (HTTP 429),
scholar sends that kind of request without it, at the anonymous rate,
and tries the key again after 10 minutes, with a warning in the log
(scholarcli #441). Gap/negative-result claims are only as
strong as the databases searched: WoS and Scopus index the education
venues the CS-specific indexes miss. Their relevance ranking is poor for
natural-language queries — prefer their field-tagged syntax (see
`scholar syntax`). The keys live in `~/.credentials`: run `source
~/.credentials` in the shell before `scholar`, since a shell started
before a key was renewed still holds the old value. A keyed S2 allows
one request a second on all endpoints; scholar (from #148) paces it at
0.9 a second across endpoints, retries, threads and concurrent `scholar`
processes, and records a 429 that outlasts its retries as failed, never
as zero hits. `scholar snowball` has its own S2 client that sends every
0.5 s (rjglasse/snowball#50): do not run it while scholar uses the same
key. Keyless, S2 shares the public pool and is often 429 for minutes on
end.

**Semantic Scholar has two searches, and scholar picks one per query**
(`scholar syntax`). A query with operators, quotes or parentheses, or any
search with `-l 0`, goes to the **bulk search**: it matches title and
abstract, stems the terms, has no relevance order (with a limit: the most
cited first) and stops at a 100 000-paper safety cap (recorded as
incomplete). Plain words with a limit go to the **relevance search**,
which stops at 1 000 (a larger limit is recorded `…, incomplete
(relevance search stops at 1000)`). The record keeps the endpoint
(`sessions show`: `s2 (via bulk)`; `-f json`: `"via"`), and the method
names it, since the two do not match the same records. Observed in the MFA
review (2026-11-18): the relevance search answered a Boolean query with 0
hits and HTTP 200, the bulk search matched 780; over 28 queries the bulk
search returned 5 321 records, 804 of them from no other provider
(dbosk/scholarcli#161). An S2 count is not comparable word for word with a
provider that does not stem. A query in WoS, Scopus or arXiv field syntax
is not sent to S2 and is recorded as failed.

**Check provider health before *and* during a long session.**

```bash
scholar providers check     # route, then each provider: ok / key rejected /
                            # http error / network error / rate limited /
                            # quota exhausted / not configured
scholar providers limits    # quota usage and reset times per provider
```

The exit status is 1 exactly when a *configured* provider is unusable: `key
rejected`, `network error`, or `http error` — which now includes a JSON API
that answers HTTP 200 with an HTML page. That is DBLP's state since
September 2026: dblp.org and both mirrors serve an Anubis anti-bot page to
every API request, with no client-side fix, and scholar does not try to get
past it. So in the pre-flight gate a failing `dblp` is **expected**: proceed
with the other providers, record DBLP as unavailable (with the date) in the
appendix, and never count its cells as zero. `rate limited` and `quota
exhausted` exit 0 (the configuration is fine); an unkeyed `s2` often shows
`rate limited` because it shares a public pool. The gate passes, but its
searches may still fail — read the per-cell outcomes below before trusting
its coverage, and rerun its failed cells later.

Run the check again partway through a long session: keys get rejected and
daily quotas run out mid-run. With a key, the OpenAlex row's detail gives
the budget left, e.g. `$0.412 of $1.00 daily + $5.00 prepaid left;
resets …` (one-time credits likewise); a spent daily allowance no longer
blocks OpenAlex searches while prepaid or one-time credit remains. When
OpenAlex refuses, the reason is its own message (`HTTP 503: <OpenAlex's
text>`), with `; no API key: set OPENALEX_API_KEY` when a key would lift
the refusal. Key and `mailto` parameters of the URLs in error text are
redacted (`api_key=…`), so such a reason can be copied into a report;
check any other text before pasting it.

**Failed searches are recorded as failed.** Scholar records each search's
outcome per query × provider, and every view uses the same words:

| Outcome | Meaning | In the matrix |
|---------|---------|---------------|
| `12` | answered with 12 hits | 12 |
| `0` | answered, nothing found | 0 |
| `failed (reason)` | no answer (e.g. `failed (non-JSON response (HTTP 200, text/html))`, a 429, a rejected key) | *failed*/*unavailable*, never 0 |
| `7, incomplete (reason)` | broke off part-way (an OpenAlex search cut short keeps its pages), or its pages ended short of the total the database reported (`the pages ended at N of M works`, not cached); 7 is a lower bound | "≥7, incomplete" |
| `100 of 2,130 (capped at 100)` | a limit stopped it; the database reported 2 130 (`of about` when it estimates) | redo with `-l 0` |
| `failed (skipped: <reason>; resets <time>)` | not sent: the provider was in a cooldown or out of quota | *failed* |
| `3 after 2 retries` | answered only on a repeat (DBLP's empty answers, see below) | 3 |
| `merged record (providers a, b): outcome cannot be split` | a record saved before #164 for several providers at once | rerun per provider |

Read them from `scholar sessions show <session>` (under "Queries by
provider:", failures highlighted), from `search -f csv` (the `# Results:`
header line, plus `# Retries: N` when there were any) or from the report.
A script that parses `# Results:` must treat anything that is not a plain
number as a failure, not as 0. Each provider has its own record, with the
dates: `searched 2026-11-18`, or `searched …, cached answer fetched
2026-11-13` for a cache hit (`-f json`: `searched_at`, `fetched_at`,
`from_cache`). Of two runs of one search the record kept is the latest
answered run of the widest scope: a failed re-run never replaces an
answered one, nor a capped run an unlimited one. A failed result is
never cached, so rerunning a failed cell later is safe. See
`appendix-guide.md`, "Provider quirks that fake a negative", for the
per-provider failure modes.

Query syntax differs per provider (run `scholar syntax`): e.g. OpenAlex/WoS need
UPPERCASE boolean operators; DBLP treats space as implicit AND and disables NOT;
arXiv uses `ANDNOT`. s2/openalex support `"phrase"` search; dblp supports
`author:` and prefix `*` wildcards.

**DBLP, when it answers.** Scholar paces it at one request per 2 s (DBLP's
FAQ asks for one or two seconds between requests) and repeats an empty
answer to a query of two or more terms after 2 s and then 5 s, with the
identical query, since a throttled DBLP returns zero hits without an error.
The repeats are recorded (`N after k retries`); a zero that survives them is
recorded as 0, and a repeat that fails makes the search fail. Do not re-query
DBLP zeros by hand. Homonym numbers in author names ("Wei Wang 0001") are
dropped at ingest.

## Searching

```bash
# BibTeX straight out (default providers = all available)
scholar search "authenticated encryption generic composition" -f bibtex

# BibTeX already wrapped in provenance blocks (FOUND-VIA + DATE pre-filled;
# CLAIM/PICKED/QUOTE/VERIFIED left as TODO for you to complete)
scholar search "authenticated encryption generic composition" -p s2 -p dblp -f bibtex+prov

# Pick providers; take all results (never cap: -l 0)
scholar search "cognitive load theory" -p s2 -p openalex -l 0 -f bibtex

# JSON/CSV for programmatic screening
scholar search "federated learning privacy" -p s2 -f json

# Named session: -n persists every search (query, provider, filters, limit,
# results) to the session, interactive or not; repeat the same -n across
# searches to build one session per review/paper
scholar search 'TS=("command line" AND novice*)' -p wos -n vt-terminal-systematic -f json
```

For a systematic round, run **every** query of the round under one `-n`
session per paper: the session becomes the reproducible record that
`sessions export` turns into the protocol-appendix artifacts.

`bibtex+prov` is the fastest honest start: it fills the reproducible `FOUND-VIA`
line (including `--limit`) and `DATE`, and leaves the fields that require human
judgement (`CLAIM`, `PICKED`, `QUOTE`, `VERIFIED`) as `TODO` and the `QUOTE`
location as `(<loc>)`, and `COUNTER` as `TODO` too (since
dbosk/scholarcli#176; fill it after the counter-search). `DATE` is the day the database
answered, not today: a cache hit carries its original fetch date, and an
answer cached before fetch dates were recorded reads `unknown (cached
answer, fetch date not recorded)`. `DATE` in the record is the
verification date: write it over the stub's when you verify
(`provenance-format.md`). `scholar prov check` fails such a stub until all of them are
written, a missing or `TODO` `COUNTER` included. Results are
deduplicated, keeping the richest copy of each paper. Citation keys follow
one scheme across scholar's outputs (`smith2024`, `smith2024a`, `nd` for no
year); keys in a `.bib` from an older scholar may differ — see
`provenance-format.md`, "Bib hygiene the reader sees".

## Limits: never cap a search

`scholar search` and `scholar rq` take everything a provider has unless
`--limit N` (`-l N`) is given; `-l 0` says the same and stays in the
recipes here (a scholar installed before 2026-11-27 stopped at 1000
without it). **Never pass a smaller limit to save time**: the whole
result set belongs in scholar's cache and in the session, and a capped
search keeps the top of one ranking, which buries older and less-cited
work. A search a limit cut short reads `100 of 2,130 (capped at 100)` in
`sessions show` (or `100 (capped at 100)` when the database gives no
total); such a cell means "at least that many" and is redone without the
limit. When a provider reports 10,000 results or more, one line on stderr
says so while the search runs; nothing is refused or cut. `scholar syntax`
lists what an unlimited search costs on each provider (S2 always goes to
its bulk search and stops at 100,000; IEEE allows 200 requests a day;
every OpenAlex page counts against its budget). Reproduced commands
(`sessions show`, `prov found-via`, `FOUND-VIA`) always print the limit a
search ran with; `--limit 1000` there marks a search made under the old
default.

```bash
scholar search "<query>" -n <session> -p openalex -p wos -p scopus -p ieee -p arxiv -l 0
```

What to expect, and what to do with it:

- **OpenAlex searches the full text** by default, the other databases
  title, abstract and keywords (`scholar syntax`, "Default Search
  Fields"). The same query returned 895 records from OpenAlex and 40 to
  150 from the others; a broad one returned 33 600 (observed 2026-11-13).
  OpenAlex **stems every word** of that search and drops stop words
  (help.openalex.org/api/searching, last updated 1 December 2026, read
  6 December); only `search.exact` is unstemmed, and scholar sends it only
  for a query with a `*` or `?` (scholarcli #412). Stemming plus the
  length of a full text make a single common word filter almost
  nothing: of 3,785 arXiv full texts that a query requiring
  `security OR … OR exploitable` and `code OR software OR …` returned,
  1,488 held no word of the security group as written, only `exploit`,
  `exploiting` and the like (measured 6 December 2026). In a full-text
  query require only multi-word phrases (`"secure code"`, `"insecure
  code"`) or rare terms (`CWE`), never `code`, `software`, `security` or
  a word whose stem is an everyday verb. For a quick count before
  downloading:
  `curl -s 'https://api.openalex.org/works?per-page=1&search=<url-encoded
  query>'` and read `meta.count`
  (`filter=title_and_abstract.search:<query>` gives the title-and-abstract
  count for comparison). `--in title-abstract` restricts the match to
  title and abstract on OpenAlex and its preprint servers (Scopus: wraps
  the query in `TITLE-ABS-KEY()` unless it names fields; WoS `TS=` already
  does; s2, dblp, ieee, arxiv and hal ignore it with a warning and do not
  record it):

  ```bash
  scholar search "<query>" -p openalex --in title-abstract -l 0 -n <session>
  ```

  A search record is identified by query, provider and filters, so the
  full-text and the title-and-abstract search of one query are two
  records of the session, and `sessions show` and the report print the
  flag (`openalex: <query> --in title-abstract --limit 0 — hits: 212`). Every
  paper either search returns lands in the session as pending: to screen
  only the title-and-abstract matches while the full-text count stays on
  record, run the full-text search under a companion session
  (`-n <session>-fulltext`). A study that matches only in its full text
  then goes unscreened (one stood 121st of 1 954 full-text matches),
  which is one more reason for the check below. For a sub-question
  about named things, screen the companion's narrowest named query, not
  only count it: the names are often only in the method (appendix
  guide, "A sub-question about named things"). Sessions built with the
  former `scripts/openalex_title_abstract.py` hold such searches under
  the query prefixed `title_and_abstract.search:`, which no command
  reproduces: re-run them with `--in title-abstract -n <session>`.
- **Search the session's texts before reading them** (`scholar sessions
  grep`, local and read-only, the ripgrep of scholar). The query has the
  syntax of a search; each record comes out matched, absent or unknown,
  and only a usable cached full text (current, long enough, holding the
  record's own title before its references) can say absent. Matching is
  by whole tokens, nothing more: `"Opus 5"` also finds Opus 5.5, and the
  passages show which. Use it for negative verification, to save reading:

  ```bash
  scholar sessions grep <s> "<names>" -L          # absent: exclude, do not read
  scholar sessions grep <s> "<names>" -C 1        # matched: read the passages
  scholar sessions grep <s> "<names>" --unknown --with-title  # id, reason, title
  scholar sessions grep <s> -E 'opus[ _.-]?5(?![._-]?\d)' -L   # narrowed
  scholar sessions grep <s> "<names>" -l | scholar llm classify <s> --ids -
  ```

  `-l`, `-L` and `--unknown` print bare ids, one per line (`-0` for NUL),
  so they feed other commands. The reason a record is unknown decides
  the next step: `no-pdf`, fetch it; not extracted, `--extract`; the
  stored title not in the first pages, read it (a PDF of another work?).
  `--unknown --with-title` prints it, `--unknown --json` gives each
  record's `unknown` list with `field`, `reason` and `message`.
  `llm classify --ids` takes only pending papers from the list (with
  `--second-screen`, decided ones); `-n` still caps a run, and its last
  line says how many of the list are left.

  Narrow with `-E` only when the passages show false matches: a narrow
  expression turns matches into absents, and an absent record is not
  read. A literal `*` or `?` takes a backslash (`A\*`, `why\?`). A record
  without a cached text has its PDF downloaded when it is reached (the
  command says first how many; `--help`, 2026-12-21): pass `--no-fetch`
  to read the cache alone, as in the sample of step 1 below.
  `--status pending|kept|discarded` restricts the records, `--in` the
  fields, `--json` gives verdicts, passages (field, place, page) and the
  PDF's source and hash. Exit status 0: something listed; 1: nothing;
  2: a usage error or an unopenable session; 141: the reader closed the
  pipe early (`| head`). Known
  holes (`--help`): words only in a figure image, an abstract of another
  work, an adopted preprint as the PDF. Until scholarcli #461 records
  runs, cite the command line and scholar's version for an exclusion.
- **Refine a full-text search locally: sample, fetch, then narrow.** A
  full-text answer of thousands of records is cheap to grep but dear to
  fetch and to classify. Measured 6 December 2026: a fetch of 5,249 arXiv
  DOIs (some already cached) took 3 h 10 min, the cache held 22 GB for 5,648 PDFs with their texts, and
  of 5,180 usable texts 5,056 named a listed model but only 935 held a
  specific topic term (84 within about 400 characters of the name).
  1. **Sample before fetching everything.** Fetch a random sample of the
     unknown records and grep it with the candidate groups, to estimate
     the yield, the disk space and the time; fetch the rest only if the
     sample's yield is worth it. `--in fulltext` makes the full text
     alone decide, so a record whose abstract names the things but has
     no usable text is unknown, not matched, and gets sampled:
     ```bash
     scholar sessions grep <s> "<names>" --in fulltext --status pending \
       --no-fetch --unknown | shuf -n 200 \
       | scholar pdf fetch --text -f json --session <s> > sample.json
     ```
  2. **Fetch the rest as a guarded job.** Check `df` first (about 4 MB a
     PDF with its text); run it detached (`setsid nohup`) with a watcher
     that stops it below a few GB free; split the list in parts, since
     `-f json` prints only when a part ends, and stop between parts,
     never inside one. `pdf fetch` asks S2 for links: agree on the S2
     key with other jobs.
  3. **Narrow locally, then classify.** Give each AND group its own
     `-e`; `--selectivity` shows in one pass what each group gives alone
     and what the query gives without it, and marks a group that filters
     nothing; read passages (`-C 1`) before adding `-E`.
     Send only the records matching the names AND specific topic terms
     to `llm classify <s> --ids -`; the others are excluded by a search
     of the full text (cite the command line, as above). One grep over
     10,467 cached texts took 11 min and 4.7 GB of memory (scholarcli
     #521): run it detached and keep its `--json` output to re-read.
     Before excluding by a group, run the same grep with
     `--status kept`: no kept record may come out absent.
  4. **`--near N` only where the concepts share a sentence.** It asks
     for every group within N words, and notes the closest distance for
     records that miss. A study that names the model in its setup and
     reports vulnerabilities in its results misses: at `--near 70`, 4 of
     13 kept studies were absent (closest 92 to 375 words). Choose N from
     the kept records' not-near notes, with a margin, or leave it out.
  OpenAlex's `~N` proximity and an unstemmed search without a wildcard
  cannot be sent through scholar yet (scholarcli #524; the workflow is documented in
  scholar's manual, "Refining a full-text search locally", #520).
- **IEEE Xplore allows 200 requests a day**; run the searches that failed
  first and check `scholar providers limits` before a large batch. As the
  quota runs out, IEEE may answer 0 before it refuses. Scholar no longer
  serves a cached zero from a day the quota was refused: it asks again,
  with the warning `cached zero not used, asking again`, and `sessions
  show` marks such a zero `(quota refused that day: …)` (scholarcli #453).
  `sessions retry` reruns only failed cells; to ask the zeros again, past
  the cache, the next day: `scholar sessions retry <session> --zeros -p
  ieee` (`--dry-run` first lists them). Its last line says how many stayed
  zero and how many now have hits.
- **Screen in tiers.** The search has no limit; the screening has a first
  tier (`appendix-guide.md`, "Screening in tiers"): the first 100 of each
  query in each source that returns by relevance (per list, united in the
  question's session), what the check by meaning returns (with a repair
  query for each relevant work no session holds), and the named known
  studies. The rest is counted, a seeded random sample of it is screened
  and reported with its rate and interval, and all of it is screened only
  when the author says so. It is not a stopping rule: nothing is claimed
  about the completeness of the rest (`screening-tiers-evidence.md`).

  ```bash
  scholar search "<query 1>" -p openalex -p s2 -p scopus -p wos -p arxiv --in title-abstract -l 0 -n <claim>
  scholar search "<query 2>" … -l 0                -n <claim>     # every wording, same session
  scholar sessions check <claim> -s "<the question>" -k <known DOI>   # check by meaning; repair queries -n <claim>
  scholar sessions show <claim>                      # per search: hits of total, order; the tier line
  scholar sessions export <claim> -f screen-sheet --pending --top 100 --batch-size 100 -o tier1
          # tier 1: the first 100 of each relevance-ordered answer; tier1-tier.json says what was and was not selected
  scholar sessions export <claim> -f screen-sheet --pending --top 100 --rest-sample 60 --seed <n> --batch-size 100 -o rest
          # run after tier 1 is decided: a seeded sample of what the tier left out (this saves the draw in the session)
  scholar sessions tier-sample <claim> --report      # rate and interval, and the sentence for the method
  ```

  Rules that go with it: the tier is per query and per source, never per
  question; only answers recorded as `order: relevance` count (S2's bulk
  search is `unknown` or `citations`, IEEE and DBLP `unknown`); a ranked list
  by meaning (at most 50) is taken whole; `--min-providers` counts databases,
  and OpenAlex with its pinned preprint servers and its semantic search is
  one database; the rate is withheld until every drawn record is screened; a
  negative result is worded "none among the N screened of M returned; a
  sample of n of the rest held none (interval)". `llm classify <claim> --top
  100` and `--tier-sample ID` classify the same selections.

  Sheets, batch ids and `--sheet` are what the batches and the checks of
  `agent-screening.md` use. `scholar tutorial run tiered-search` walks
  through the commands on a small practice search. Before places were
  stored (sessions searched with a scholar older than 2026-11-27) the tier
  was built in a companion session `<claim>-top`; re-running the searches
  with `-n <claim>` records the places (Scopus and Web of Science answer
  by relevance now, so their old cache entries are not used and the re-run
  costs live requests).

## Known items

Relevance-ranked keyword search buries older and grey-literature works under
recent hits, so a paper you already know can sit off the first page on every
provider. Retrieve it directly:

```bash
# by DOI (works even when keyword ranking buried it)
curl -s "https://api.openalex.org/works/doi:10.2190/689T-1R2A-X4W4-29J2"   # OpenAlex
curl -s "https://api.crossref.org/works/10.2190/689T-1R2A-X4W4-29J2"       # Crossref
# by exact title, via provider field-search syntax (see `scholar syntax`)
scholar search 'TI=(language-independent conceptual bugs)' -p wos            # WoS: TI= TS= AU=
scholar search 'TITLE("Language-Independent Conceptual Bugs")' -p scopus     # Scopus: TITLE() AUTH()
scholar search 'ti:"visual program simulation"' -p arxiv                     # arXiv: ti: au:
```

## Works that cite a source

For following a cited source forward (`appendix-guide.md`, "Follow each
cited source forward"). Since the build of 2026-12-01 scholar does it
into the session and records it:

```bash
scholar sessions chain <s> --direction citations --dry-run   # names sources and providers, asks nothing
scholar sessions chain <s> --direction citations             # from the kept records, no cap
scholar sessions chain <s> --direction both --doi <doi> -p openalex -p s2
scholar sessions chain <s> --direction citations --min-sources 2   # add only works linked to 2+ sources
```

- Every answer (provider, source, direction) is printed and stored as a
  count, `incomplete (reason)` or `failed (reason)`: copy a failed one
  as failed. A paper the provider does not know counts as failed.
- New works come in pending; a work the session holds only gets the
  entry. `scholar prov found-via <id>` prints the `sessions chain` line
  that repeats it: that is its `FOUND-VIA`.
- With `--min-sources` the round stores how many works were returned,
  added and left out: give those numbers in the method.
- Web of Science's answer is followed to its end; one of more than ten
  requests says so once on stderr ("about P requests"), and an answer
  is "incomplete" with its reason when records were left out. A work
  that shares only a title with another record is
  set apart and listed, not added: look at those by hand.
- The command changes the session (a round and entries) each time it
  runs; it asks the providers afresh.

What it does not do is filter: the same authors' citing works and the
words for a repeat are still asked on the provider's own interface, as
a complement. Run and checked 2026-12-01:

```bash
K="${OPENALEX_API_KEY:+&api_key=$OPENALEX_API_KEY}"
# 1. the seed: its OpenAlex id (W…) and its authors' ids (A…; some are null)
curl -s "https://api.openalex.org/works/doi:<doi>?select=id,title,cited_by_count,authorships$K"
# 2. citing works by the same authors: a short list, the likeliest follow-ups
curl -s "https://api.openalex.org/works?filter=cites:<W>,authorships.author.id:<A1>|<A2>&select=id,title,publication_date,doi$K"
# 3. all citing works, newest first (meta.count is the total; cursor=* pages past 200)
curl -s "https://api.openalex.org/works?filter=cites:<W>&sort=publication_date:desc&per-page=200&cursor=*&select=id,title,publication_date,doi$K"
# 4. citing works whose title or abstract holds the words for a repeat
curl -s --get "https://api.openalex.org/works" \
  --data-urlencode "filter=cites:<W>,title_and_abstract.search:(replication OR \"follow-up\" OR revisit OR revisiting OR \"earlier study\")" \
  --data-urlencode "select=id,title,publication_date,doi" ${OPENALEX_API_KEY:+--data-urlencode "api_key=$OPENALEX_API_KEY"}
# 5. Semantic Scholar's list (another count: 273 where OpenAlex had 473)
curl -s "https://api.semanticscholar.org/graph/v1/paper/DOI:<doi>/citations?fields=title,year,externalIds&limit=1000" \
  ${S2_API_KEY:+-H "x-api-key: $S2_API_KEY"}        # also arXiv:<id>; page with offset=
# backward: the works a source cites
curl -s "https://api.openalex.org/works/<W>?select=referenced_works$K"
```

- A preprint and its published version are two OpenAlex works with two
  lists: look up every version of the seed (step 1 by each DOI).
- An author without an id (step 1 prints null) is not in filter 2:
  check that author's name in list 3 by eye.
- Send no contact address in these requests (no `mailto=`).
- Look each work of a list up in the session before reading it
  (`scholar sessions show <s> -f json`, by DOI or title): one already
  screened is not screened again, and one that bears on the claim and
  is in no session is a missed study (appendix guide).
- A follow-up on a web site is in none of these lists: search the web
  for the study's name with "update", "follow-up", "replication", and
  look at the authors' or the institute's publication page.

## What a search missed

Commands of the build of 2026-12-01 (`scholar-enhancements.md`,
"Delivered December 2026"):

```bash
scholar lint "<query>" -p openalex -p wos        # the AND-ed groups, and what a provider's row does not list
scholar lint -n <s>                               # every stored query, for the providers it went to
scholar sessions known <s> --add <doi|title> --why "<why it is named>"
scholar sessions known <s> --strict               # per study: which query x provider returned it; exit 1 if one was not returned
scholar sessions retry <s> --dry-run              # the failed and skipped searches, with their lines
scholar sessions retry <s> [--incomplete]         # run them again from the stored line
scholar sessions explain-miss <s> --known --dry-run   # how many requests, what would be asked
scholar sessions explain-miss <s> --doi <doi>     # not in the index / returned now / the filters / group n
scholar sessions add <s> --doi <doi> --found-via "<how it was found>"
```

- `lint` states facts about the query's structure; it cannot see that a
  group encodes the finding (`appendix-guide.md`, "What a query may
  require"). A query it calls unreadable (AND and OR at one level
  without parentheses) is one to parenthesise.
- `sessions known` is the record of "Studies that the queries must
  return": add the list before the search is relied on, read the report
  before the screen. A failed, capped or unrecorded cell is shown as
  such, never as "not returned".
- `retry` repeats the stored line: a search past a provider's paging
  cap (Scopus 5,000 items, Web of Science 100,000 records) fetches up
  to the cap, announces `fetching the first 5,000 (Scopus's paging cap;
  …)` and is recorded incomplete, `…: Scopus's paging cap of 5,000
  items; narrow the query or give --limit` (scholarcli #429; before it,
  Scopus answered HTTP 400 at 5,000 records, 2026-12-01). Rerun, it hits
  the cap again, so split that one by year by hand and retire the
  unsplit record (`sessions retire-search`). OpenAlex without a key pages
  only to 10,000 works (numbered pages; providers.nw, "How far a client
  may page", read 2026-12-21); with `OPENALEX_API_KEY` scholar follows
  the cursor past it. Without a key, split such a query by year.
  **Probe the totals before the full run** to plan the splits: `-l 1`
  and no `-n`, so that nothing enters the session; the CSV's `# Search:`
  lines read `openalex: 1 of 10,247 (capped at 1)` (observed 2026-12-21):

  ```bash
  scholar search "<query>" -l 1 --in title-abstract -p openalex -p scopus -p wos -p s2 -f csv | grep '^# Search:'
  ```

  A search whose pages
  stopped short without an error is now recorded incomplete too, so
  `retry --incomplete` lists it.
- `explain-miss` asks the provider itself, so stemming and phrases are
  the provider's; it can ask OpenAlex and Web of Science, prints the
  number of requests first and never writes the session. In a session
  completed by year splits, name the searches to explain with
  `--record ID` (ids as `sessions show` prints them).
- A work added with `sessions add` is pending like any other;
  `prov found-via` prints "Not reproducible: added by hand (...)": that
  line, with a date, is its `FOUND-VIA`.

## Search by meaning: a check, not the record

Keyword search misses a study that uses other words for the concept, and
the record of the search cannot show it. After the keyword searches, hold
a search by meaning against the sessions (rule and reading of the result:
`appendix-guide.md`, "Check the keyword search with a search by
meaning").

```bash
# OpenAlex search.semantic: one question per concept, written down first.
# Sessions are positional; -s is --semantic (one question each, repeatable);
# -k/--known places a known study (exact DOI or part of a title).
scholar sessions check <session> <session2> \
  -s "<question in plain words>" [-s "<question 2>"] \
  -k <doi-or-title-part> -o <dir-kept-with-the-record>
# The same check against Semantic Scholar's passage search (full text too):
scholar sessions check <session> -b s2-snippets -s "<question>" -o <dir>
```

Per question it prints the provider line (`openalex-semantic: top 50,
ranked (not a count); checked <date>; fetched <date>`, or `cached,
fetched <date>` when answered from the cache), a tally (`50 works: 7
bearing, 3 adjacent, 2 excluded, 38 not in any session`), each work's
place, bucket, year, DOI and title with every session's status and
category, `k of 50 in no session`, and each known study's place or
`not returned`. Buckets, most relevant first: bearing, adjacent,
unclassified, other topic, excluded, not in any session. `-o` writes
`<n>.json` (the works, with relevance scores) and `<n>.txt` (the list)
per question; `-f csv|json` for scripts; `-l` lowers the 50. The
sessions are only read; exit 1 if a session is missing or a question's
search failed. To look at the ranked list alone: `scholar search
"<question>" -p openalex-semantic` (only provider of the run, no
filters; counts read `top N, ranked (not a count)`; `rq` refuses it).
Keep it out of the claim's session (`-n`): its works would enter
screening by a route that is a check, not the search.

| Tool | What it matches | Limits (2026-11) |
|---|---|---|
| OpenAlex `search.semantic` (`scholar sessions check`, `-p openalex-semantic`) | embeddings of title, abstract, venue | 50 works a question, 2 000 characters, 1 request a second (scholar paces it); no filters |
| Semantic Scholar `graph/v1/snippet/search` (`scholar sessions check --backend s2-snippets`) | passages of title, abstract and open-access full text, by embedding and keyword | needs a working key in practice: without one the public pool answered 429 through nine minutes of retries; with a rejected key, 403 |
| Asta (asta.allen.ai), reports | a language model rewords the question; keyword search of abstracts plus the snippet search; re-ranking | run by the user; states no method in the report; list its sources and look them up |
| alphaXiv `discover_papers` (MCP) | arXiv papers only | timed out three times on 2026-11-13 |

A search that did not answer is recorded as failed, with the reason, like
any other. `FOUND-VIA` for a work that entered this way names the keyword
query that then returned it; the search by meaning goes in the method as
the check that prompted the query.

## Research-question search

`scholar rq` turns a research question into provider-specific queries with an
LLM and records them for reproducibility — ideal when you want the `FOUND-VIA`
trail captured for you.

```bash
scholar rq "How do LLMs support novice programming?" -p openalex -p dblp -l 0
scholar rq "..." -y 2020- -oa -l 0     # year range, open-access only
# --count (default 20) only sets how many papers the LLM pre-labels; it
# does not screen the rest: screen every result yourself
```

Then take `FOUND-VIA` from `scholar prov found-via`: for an `rq` session it
prints the per-provider `scholar search` commands with the queries the model
wrote, never the `rq` line. Re-running `rq` asks the model again, so it does
not reproduce the search; those `scholar search` commands do (see
`provenance-format.md`, "Generating the block").

## Reading the source (verification)

```bash
scholar enrich "<session>"             # fill missing abstracts via DOI lookup
scholar enrich "<session>" --pending-only --fields abstract \
  --enrich-providers openalex,s2,arxiv,ieee,wos,scopus   # before screening
scholar enrich "<session>" --pending-only --top 200 --min-providers 2 \
  --fields abstract                       # only the screening tier (same options as the screen sheet)
scholar enrich "<session>" --fields abstract --paper-id <id>   # named records (also --doi)
scholar search "..." --enrich -f bibtex  # enrich inline during a search
scholar pdf fetch --text "<url-or-doi>" ...  # download into the cache, no viewer; per source
                                       # <source>\t<cache pdf>\tOK|ERROR: ...\t<text file>\t<text check>
                                       # (-f json; no argument: one per line on stdin)
                                       # 5th column: pages, characters, "NOT usable as the
                                       # work's text: short-document, ..." or "long enough for
                                       # a whole work, title not checked"; status stays OK.
                                       # Scripts: -f json, text_usable and text_reason
                                       # (too-short|short-document|empty|unreadable-text|no-title).
                                       # --strict: a doubtful text fails (exit 1). The title is
                                       # not checked (scholarcli #480): a whole wrong paper passes;
                                       # sessions grep --unknown checks it against the record.
scholar pdf path                       # the cache directory (~/.cache/scholar/pdfs,
                                       # files named by SHA-256 of the URL)
scholar pdf info                       # PDF cache stats
scholar pdf open "<pdf-url>"           # interactive only: caches AND opens a viewer

# Surface candidate supporting passages for a claim (the QUOTE step).
# Ranks lexically, then optionally reranks with an LLM. Judgement stays human.
scholar pdf quote "<pdf-url>" --claim "AE provides confidentiality and integrity"
scholar pdf quote "<pdf-url>" --claim "<claim>" -n 8 --no-llm --json

# Currency / retraction check for a whole session (the VERIFIED currency test).
# Looks up each DOI in Crossref; reports retracted/corrected/superseded and
# saves the status back to the session.
scholar verify "<session>"
scholar verify "<session>" --json
```

**Enriching a large session for screening.** `--pending-only` fills only
the papers still pending a decision (decided ones are left as they are),
and `--fields abstract` skips the PDF-link, Unpaywall and preprint
lookups that the default `abstract,pdf_url,keywords` brings. OpenAlex
answers DOI lookups in batches (50 DOIs a request) and S2 in batches of
500 (scholarcli #498; a failed batch is retried at 250 and 125, then
one request a paper; `pdf fetch` batches its S2 link lookups the same way),
so either first in `--enrich-providers` is the fast path; the list replaces the default
order (s2, arxiv, openalex, ieee, wos, scopus), so name every provider
you want, Scopus last (it adds abstracts only with the COMPLETE view,
i.e. through the tunnel). The session is saved after every 50 papers; on
Ctrl-C or SIGTERM the command prints `Interrupted: saved N of M …; run
again to continue.` and exits 130; a re-run asks the providers only
about papers still missing a requested field.

**What `enrich` tells you at the end.** For the papers still without an
abstract it says which case each is in: every database asked answered
(there is none to be had there), the paper has no DOI, no database was
asked, or lookups failed, per provider and reason, with "Run again to
retry the failed lookups." only in the last case. Crossref and Europe PMC
are asked for abstracts too (before Scopus, and only while the abstract
is missing). An abstract field that holds something else (a disclosure
or funding statement, a keywords line, a table of contents, fewer than
100 characters) is *doubtful*: `enrich` asks the later sources for a
better one and replaces it only with one that is not doubtful;
`sessions show` marks what is left "(doubtful abstract: REASON)". The
check is a heuristic of scholar's own; read a flagged text before
acting on it.

**An abstract found by hand** goes in with its origin, and `enrich`
never replaces it:

```bash
scholar sessions set-abstract <session> --doi 10.1234/example \
    --file abstract.txt --from "publisher page, 2026-11-20" --by NAME
scholar sessions set-abstract <session> --abstracts-file found.tsv   # ID<TAB>FROM<TAB>ABSTRACT
```

**A PDF the publisher will not hand to a script.** Scholar stops at a
bot check or login page. Fetch the file yourself (the author, through
the library) and import it under the record's DOI or URL; `pdf quote`,
`pdf fetch`, `prov check --quotes` and the full-text classification then
use it offline, and `pdf clear` keeps it:

```bash
scholar pdf import ~/Downloads/paper.pdf --doi 10.1000/xyz --from "library website"
scholar pdf info --list-imported
```

An HTML page saved as `.pdf` and an encrypted PDF are refused; a scanned
PDF without a text layer is imported with a warning (quotes will find
nothing). `scholar pdf quote` exits 1 with "Download failed" when no
PDF could be had: that is not "no passage found".

`scholar pdf quote` options: `--claim` (required), `--limit/-n` (passages, default
5), `--model/-m` (rerank model), `--lexical/--no-lexical`, `--llm/--no-llm`,
`--json`. It only proposes passages — always read the passage and confirm it
*entails* the claim before using it as the `QUOTE`.

For sources `scholar` can't fetch, `WebFetch` the publisher/arXiv page and read
the relevant section. Always read at least the abstract; read the results
section in full text for precise quantitative or causal claims.

## Provenance commands

The `prov` group moves provenance between the `.bib` comment blocks (the
authoritative store) and `scholar notes`.

```bash
# Print a reproducible FOUND-VIA line for one paper, rebuilt from the saved
# session(s) that surfaced it. Reports every matching session.
scholar prov found-via "<doi-or-hash>"
scholar prov found-via "<doi-or-hash>" -f json

# Round-trip with notes. Import merges blocks into each paper's note keyed by
# CLAIM (re-import never duplicates; personal note text is kept). Export writes
# stored blocks above each entry and never emits personal prose.
scholar prov import refs.bib
scholar prov export refs.bib            # to stdout
scholar prov export refs.bib --in-place # overwrite the file

# Validate a .bib: scholar's checks first, then the skill's own rules
scholar prov check refs.bib --quotes --metadata   # exit 1 on any error; -f json
scripts/check_provenance.py refs.bib               # VERIFIED level, COUNTER, DATE, QUOTE location
```

`prov check` checks that every entry has a block directly above it, the
required fields, placeholders, a field given twice, blocks without an
entry and the header key; `--quotes` looks each QUOTE up in the full text
scholar has cached (by DOI, an import included, else by URL), never
downloading; `--metadata` compares title, author surnames and year with
Crossref. What it could not check is printed and counted, not an error,
and is still unverified: a QUOTE "not checked" (no cached full text) waits
for `scholar pdf fetch --text` or `scholar pdf import`, or a check by hand;
a DOI "not known to Crossref" (no DataCite fallback) has its metadata
checked by hand. A Crossref lookup that failed is neither: it is counted
apart and the exit status is 1, so run the check again. `prov import`
refuses a block that gives a field twice (the other blocks are imported,
exit 1), and `prov export --in-place` leaves such a block as written and
names it on stderr. Titles must be equal after folding case, accents and
punctuation; a subtitle Crossref lacks is a note.

Find a paper's ID with `scholar notes list` or `scholar sessions`. The `.bib`
comment block remains the source of truth (see `provenance-format.md`); notes
are a synced secondary copy.

### When `found-via` says `Not reproducible:`

`found-via` prints one `FOUND-VIA:` line per search that returned the paper.
When it cannot tell which search that was, it prints a `Not reproducible:`
message instead (JSON: `"link": "missing"`, `command: null`), never a guessed
`FOUND-VIA:` line. Do not paste a candidate query as if it were the one.
Find the cause first:

- **The session predates the link.** Since dbosk/scholar#128 (PR #129) each
  paper records the searches that returned it. Older sessions have no such
  record. When the provider ran several searches in the session,
  `found-via` lists them as candidates (shape, abridged):

  ```
  Not reproducible: the session did not record which of its 7 openalex
                    searches returned it. Re-run them exactly as below ...
    scholar search '...' -p openalex -l 0 -n w45-roundtrip
    ...
  ```

  Re-running them records the link (fix below). A printed command that
  carries a limit (`--limit N`, `-l N` with N > 0) was a capped search:
  re-run it with `-l 0` instead, or the re-run repeats the truncation.
- **No candidates.** If the message lists no commands, no search in the
  session matches the paper's provider (an old or hand-edited session).
  Nothing can be re-run: write the honest fallback below.
- **Snowballed paper** ("added by snowballing"): no search returned it.
  Record the snowballing step (seed paper(s), direction) as its
  `FOUND-VIA`; the session does not store which seed of a round produced
  which paper.

Before re-running, check the cost:

- **Cache hits are free, misses are live.** An identical command is answered
  from the search cache if the result is still cached. `scholar cache info`
  shows whether the provider's cache holds anything; after `cache clear`, or
  a test run of a scholar checkout before PR #133 (which overwrote the
  cache), every re-run goes to the provider and spends quota. Check
  `scholar providers limits` (IEEE allows 200 a day). An uncached DBLP
  candidate fails (#94) and cannot be re-run; a cached one still works.
- **A live re-run returns today's results.** It updates the search record's
  hit count, and papers new since the original search land in the session
  as pending (decisions are kept). They then count in `sessions export -f
  table` and the audit caption: screen them or say they are unscreened.

**Fix:** run every listed command exactly as printed in the table output
(same query, providers, filters, limit and `-n <session>`). The JSON
`candidate_commands` lack the `-n`; append `-n <session>` (the JSON
`session` field) or nothing gets linked. Each re-run prints CSV to stdout
in a non-TTY; send it to `/dev/null` (`Saved session: <path>` goes to
stderr). Then run `found-via` again and paste its `FOUND-VIA:` line; that
re-run is the check that the link was recorded. If it still says
`Not reproducible:`:

- **The installed scholar may drop the link.** A scholar older than PR #129
  does not know `found_by` and loses it on save; upgrade it and re-run.
- **The provider no longer returns the paper** (live re-run). Say so rather
  than guess, e.g. `FOUND-VIA: session "<name>", one of its openalex
  searches (not recorded which); re-run <date> no longer returns it`, and
  add a known-item lookup (see "Known items") as the reproducible route.
  Use the same fallback when there are no candidates.

## Notes and sessions

The full review loop runs headlessly: search with `-n`, decide with
`sessions decide`, export with `sessions export` — no TUI needed.

```bash
# Record screening decisions non-interactively; discarding REQUIRES a --tag
# stating the motivation; a selector matching nothing saves no changes.
# An agent ALWAYS passes --source agent (off a terminal --source is
# required: exit 2 without it), with its confidence (0-1) if it has one:
scholar sessions decide vt-terminal-systematic --source agent --keep \
    --doi 10.1145/3502718.3524753 -t supports-claim -t shell-teaching-intervention
scholar sessions decide vt-terminal-systematic --source agent -c 0.8 --discard \
    --doi 10.1109/ISED67359.2025.11405208 -t off-topic-false-hit
# The author's own decision, or the author confirming an agent's:
scholar sessions decide vt-terminal-systematic --source human --keep \
    --paper-id hash:115f4c4a5e6a6b32 -t supports-claim
# A whole screen sheet in one run, one verdict per row (agent, llm or human):
scholar sessions decide S --source agent --by NAME --verdicts-file v.tsv \
    --sheet S-001.tsv --strict --dry-run       # then again without --dry-run
        # lines: ID<TAB>kept|discarded<TAB>TAGS<TAB>REASON[<TAB>CONFIDENCE]

# Export a session's audit trail (bib + csv + latex report) into the paper
# repo, e.g. literature-review/ (the vt-* papers' layout)
scholar sessions export vt-terminal-systematic -f all \
    -o literature-review/vt-terminal-systematic

scholar sessions show vt-terminal-systematic   # papers with ids; per query x
                                               # provider: hits or "failed (...)"
scholar sessions list                  # saved review sessions
scholar notes list                     # papers that have notes (and their IDs)
scholar notes show "<doi-or-hash>"     # notes for one paper
scholar notes search "scope mismatch" -f json   # search note text/titles
scholar notes export notes.json        # dump all notes (machine-readable)
```

**Labels mean what this review says (scholar #561).** The four categories
and the criteria no-fulltext, no-abstract-nor-fulltext and
insufficient-information have built-in meanings (`no-abstract` keeps one
but, a former default, has no kind: declare it before discarding by it), written for any review ("The paper supports the claim."): treat
them as placeholders. Before screening, define each category for this
review's claim, and every criterion it uses, **with its kind** (`--kind
inclusion|exclusion|theme`, scholar #793): a keep needs an inclusion label
and no exclusion label, a discard an exclusion label, and a label without a
declared kind counts for neither, so a discard resting on it is refused.
Expected themes may be declared (`--kind theme`), never as the whole
list: screeners coin a theme for each aspect no theme names
(`themes-and-synthesis.md`, section 5). An agent
that creates a tag defines it, with its kind, in the same step. Kinds, the
rules, `check-rules`, `no-abstract` and the analysis by theme:
`themes-and-synthesis.md`. The meanings are shown to
the author in `decide -i` and offered by shell completion of `--tag`.

```bash
scholar sessions labels S                     # labels in use, counts, meanings
scholar sessions labels S define supports-claim \
    "Reports that students who trace recursion score higher than those who don't."
scholar sessions labels S define new-scheme "…" --kind exclusion
scholar sessions check-rules S                # stored decisions that break the rules of the kinds
scholar sessions labels S --from meanings.tsv # LABEL<TAB>MEANING lines, one save
scholar sessions labels S --undefined         # exit 1 while a label in use has no meaning
scholar sessions labels S -f json             # the vocabulary, for an agent's brief
```

**The author decides single papers in the terminal (scholar #561, #564).**
When the author must decide, confirm or double-check papers, give them a
command to run in their own terminal (it needs one: without a terminal it
exits 2), never a question in chat:

```bash
scholar sessions decide S --doi X --doi Y -i --by NAME   # blind: the machine's call after the answer
scholar sessions decide S --doi X -i --show-machine      # confirm an agent's or the classifier's call
scholar sessions decide S --doi X -i --grep "recursion AND trac*" --pdf  # passages; open the PDF
```

It shows the research context and the glossary, then for each paper the
record and asks for the verdict, a category that fits it, tags (a new one
needs its meaning) and a reason, saving paper by paper through the same
checks as `decide`. In blind mode the human's answer is recorded as a blind
screening before the reveal, so `sessions agreement` counts it. The keys `a`
(ask), `+` (go on) and `m` (classify a paper with no classification) let a
model read the full text with tools (`--model`); asking before a blind
verdict on a paper with a hidden machine decision warns that the verdict is
then recorded as not blind. The same reading is available without the
dialogue: `scholar llm ask S --paper-id X "QUESTION"` (one question, quotes
checked against the text) and `scholar llm classify S --paper-id X` (tools
are the default).

`llm ask` tells the model a decided paper's stored decision (verdict,
category, tags, who decided, confidence, reason, the classifier's
passages), except a machine verdict on a paper of a review sample. For a
**blind** reading pass `--by NAME` (an unreviewed machine verdict is told
only as `sessions decide -i --by NAME` would show it to NAME) or
`--without-decision` (no decision at all: the choice for a blind
screen). The model may propose a label (`define_label`) or leave the
author a note (`add_note`), saved in the session by default; `--read-only`
lets it write nothing. `scholar sessions labels S` lists proposals and
notes; `accept LABEL`, `reject LABEL` (never proposed again), `define`
to reword, `dismiss NOTE-ID`.

Notes are an optional secondary store; the **authoritative** provenance lives in
the `.bib` comment block (see `provenance-format.md`).

**Who decided is recorded; what is cited is the text's business.**
Sources: `human`, `agent` (an AI agent: you), `llm` (a classifier run),
and `agent_reviewed` / `llm_reviewed` once the *author* confirmed or
changed them (in the TUI, or `decide --source human`). Since scholar
#782 the audit table shows every keep as *kept*, whoever decided, with the
maker, "confirmed" and the confidence after the verdict; the caption says
how many decisions the machines made and the author confirmed, and states
each reviewed `llm sample`. A row is never *cited* without `--cited-from`,
and a stored source scholar does not know reads as "source unknown". When the chapter's text cites
the works, export with `sessions export S -f table --cited-from refs.bib`
(repeatable): a row is then cited when the bibliography cites its work,
whoever decided (machine rows keep their confidence, so who decided stays
visible); a cited work the session excludes keeps its exclusion plus
"(cited in the text)", and stderr lists cited works the session excludes
or does not hold: resolve each before publishing.
A source recorded wrongly (agent work saved as `human` before `--source`
was required, or an LLM call an agent, not the author, confirmed) is
corrected with `scholar sessions relabel S --from human --to agent
(--doi …|--all) [--dry-run] --note "why" --by NAME`: only the source
changes (status, tags, confidence and the LLM trace stay; a
`pre-relabel` backup is written), and only unreviewed targets (`agent`,
`llm`) are accepted, never a confirmation a human did not make.
A machine decision never replaces one a human made or reviewed: the whole
batch is refused (exit 2) unless `--force`. **Never pass `--force` to
override the author**; report the disagreement instead. When the status
changes, or a `--tag` is a category, the old category tags are replaced
(other tags kept; two categories in one call are refused); otherwise
re-deciding adds tags. `--untag TAG` removes a tag first, e.g. an
exclusion criterion left on a paper that is now kept (it would read as a
theme). It is part of a decision: as an agent, pass `-c` again (else the
confidence is cleared), and a machine decide clears the classifier's
trace (model, prompt, reason) on that record unless you correct as an
agent with `--keep-trace` (needs `-c`; refused with `--source llm`),
which keeps the record of the call the correction is made on. Record why with `--reason TEXT` or, for a batch, `--reasons-file`
(lines `ID<TAB>REASON[<TAB>CONFIDENCE]`, unquoted; the file's ids are the
selection) and `--by NAME`: every agent decision should carry its reason.
**A whole sheet goes in with `--verdicts-file F`**: each line is one
record's decision, `kept` or `discarded` (not keep/discard), TAGS
comma-separated (a discard needs one), the reason, an optional
confidence; it replaces `--keep/--discard`, the selectors, `--tag` and
the reasons options. `--source agent` needs `--by` and stores the reasons
as a reasons file does; `--source llm` needs `--by` (the model), and each
category must fit its verdict; `--source human` takes the reason as
optional (empty or `-`) and ignores a confidence with a note. Once the
session uses categories, a `kept` line, a human's included, needs exactly
one that fits its verdict; a `discarded` line needs one that fits, or no
category and an exclusion criterion as its tag (a record that bears on
the claim and is excluded all the same). With `--sheet`, the file answers the whole
sheet: `--strict` refuses missing rows, rows given twice and rows not on
the sheet. A human's line without a reason on an unreviewed agent or LLM
decision confirms it (the machine's reason stays); with a reason, the
human's is stored too (`human_reason`). Another category is a change,
not a confirmation, and a stored record whose category does not fit its
status, or that holds two categories, cannot be confirmed: decide it
anew. A `# batch: ID` line is stored
with the decisions of every source, and `sessions check-batches` lists
those batches. `sessions show` counts the reasons per source ("Reasons of
the decisions: human (3): 1 in words, 1 tags only, 1 without a reason"):
a theme or motivation tag is a reason, a category alone is not.
To redo a flawed machine screen in place, `sessions reset S --source agent
--dry-run` (then without `--dry-run`) sets those decisions back to pending,
keeping their history; human and reviewed decisions are refused. A relayed classifier verdict
(`--source llm`) must have a category that fits the status (keep:
supports/qualifies/adjacent; discard: adjacent/off-topic). When a work is
held twice under one id with different decisions, `decide` refuses (exit
2, naming them) unless `--all-copies`. A session argument that fits two
files (a named `foo` beside the unnamed session of query `foo`) exits 2:
give the file name instead (`foo.json`, `<hash>.json`). `sessions show
-f json` (`decision_sources`) and the report count decisions by source
("Decisions by source: 12 human; 40 agent, unreviewed; …").

**Check a batch before it is saved.** `sessions decide … --dry-run` runs
every check with the exit code the real run would give and writes
nothing. With a reasons file or a verdicts file (`decide` or `sessions
screen`):

- quotes of three words or more in a reason must be in the record's
  title or abstract (`--strict-quotes` refuses the batch on a miss); a
  miss is classed `mixup` (another record's words), `paraphrase` or
  `unsupported`, with what to do;
- a reason shared by at least 10 records with different titles, also
  when a template wrote each record's own id or title into it; a run
  of more than 5 rows with one verdict and near-identical reasons; one
  confidence on every row of a file of 20 rows or more. A templated
  group of confident (0.9 or more) off-topic or adjacent discards, or
  of no-abstract discards, with varied confidences and on at most half
  of a batch, is noted, not refused; so is one `--reason` for many
  records (a rule applied on purpose);
- an agent's or classifier's labels against the session's glossary
  (`sessions labels`);
- with `--sheet`, the ids against the screen sheet (a verdicts file
  answers its whole sheet, in its order);
- one line counts the records decided without an abstract or on a
  doubtful one.

`--strict` refuses (exit 2) on any finding, quote miss, undefined label
or sheet mismatch. An agent screener's file is checked with `scholar
sessions decide S --source agent --by NAME --verdicts-file F --sheet
SHEET --dry-run --strict` (scholar #562); the procedure, and the two
checks scholar leaves to the writer, are in `agent-screening.md`,
section 5. `scholar sessions check-batches <session>` looks for shared
reasons in what a session already stores (a stored run is one `decide`
command, not a screener's batch).

**A human decision leaves a record.** A decision made in the TUI or with
`sessions decide --source human [--by NAME]` stores when and through
which it was made, and `--reason`/`--reasons-file` (or a verdicts
file's reason) adds the author's reason to it. `sessions show` prints "Decided by: human: N (k with
a record of the review)"; a `human` decision without a record was
written some other way (an older scholar, or a script), which the count
makes visible. Never write decisions through scholar's Python API.

**A second screener.** Verdicts of a second screener are stored beside
the decision and never change it:

```bash
scholar sessions export S -f screen-sheet --sample <sample-id> -o sheet   # no verdicts on it
scholar sessions screen S --as agent --by NAME --blind --verdicts-file v.tsv
        # lines: ID<TAB>kept|discarded<TAB>TAGS<TAB>REASON[<TAB>CONFIDENCE]
scholar llm classify S --second-screen --sample <sample-id>   # a model as second screener
scholar sessions resume S --blind --by NAME    # the author, verdicts hidden until decided
scholar sessions agreement S [--sample <sample-id>] [-f json]
scholar sessions conflicts S --unresolved
```

`--blind` on `sessions screen` is the screener's own declaration, which
scholar cannot check; the classifier's second screen and the TUI's blind
mode are blind by construction. `agreement` reports observed, positive
and negative agreement and Cohen's kappa with its prevalence and bias
indices, without a verbal label, and an interval only over a stored
random sample. A conflict is resolved when a human decides the paper
after the latest screening. The report, `llm synthesize`'s summary and
the audit caption state the double screen. Procedure and what to write
in the method: `agent-screening.md`.

**Retire a search that should no longer count.** `scholar sessions
retire-search S --record <id from sessions show> --note "why"` keeps
the record and its papers but leaves it out of the databases, dates and
shortfalls of the report and caption, which state the retired ones
apart; running the search again with `-n` makes it current.

**LLM screening is recorded and sampled.** Each `llm classify` decision
stores the model, the time (UTC), a prompt version, the model's reason and
whether the abstract was truncated; an unusable answer leaves the paper
pending (nothing is filled in). The report has an "LLM screening"
section saying so. **Tools are the default** (scholar #580): the model
reads each paper in a conversation of its own, can search the cached
full text, read passages and sections, see an outline and examples of
a label, and may propose a label or leave the author a note (listed by
`sessions labels S`); each decision records what was read, with a prompt
version of its own. A model without tool support is refused.
`--no-tools` gives the plain classifier, which reads only the abstract
and the passages it is shown, several papers a request; `--full-text`
and `--grep` imply it, and `--include-llm-examples` needs it. To measure how often the machine is wrong, draw a
seeded sample of its unreviewed decisions for the author to review:

```bash
scholar llm sample <session> [<session> …] --discarded -n 50 --seed 20261118
scholar llm sample <session> --kept --min-confidence 0.9 -n 30 --seed 20261119
# the author reviews the sample: TUI filter s, or sessions decide --source human
scholar llm sample <session> --report          # -f json for scripts
```

`--seed` is required (the draw is reproducible); the sample (seed,
criteria, date, papers) is stored in each session, pools LLM and agent
decisions, and is queued for review. `--report` gives per sample the
reviewed count, how many the reviewer changed, the disagreement rate and
its 95% modified Wilson interval (the code cites Brown, Cai and DasGupta,
*Statistical Science* 16(2):101–133, 2001, doi:10.1214/ss/1009213286; its
`--help` says "Wilson score interval"). The report's "LLM screening"
section states the same in one sentence per sample; while part of the
sample is unreviewed it adds that the rate covers only the reviewed part
and may be biased if papers were skipped. Review the whole sample, in the
drawn order. Put the draw and the rate in the method (`appendix-guide.md`,
"Who screened").

**Samples by confidence.** `scholar llm sample S --discarded --bands
0.5,0.7,0.9 -n 30 --seed K` draws `-n` per band (a band with fewer is
taken whole); `--max-confidence`, `--no-confidence` and `--census`
select otherwise. `--report` gives each band's rate with its interval,
and for the whole a weighted estimate without an interval, only once
every band is fully reviewed.

**A local model.** `-m` takes any model or alias the `llm` package knows,
a model served by a local Ollama included (`llm-ollama` comes with
scholar; `ollama/NAME`, or an alias to it). The server must be running:
without it the name reads as "Unknown model". A model without tool
support needs `--no-tools` in `llm classify` and cannot serve `llm ask`
or the keys of `decide -i`. Try a new model on a few
records that another screener has decided before trusting it with a
screen (`--second-screen`, then `sessions agreement`).

**What a classifier run cost.** `llm classify` (and `rq`) end with a line
such as `Requests: 1 batch + 1 retry of 9 papers; left pending: 1;
tokens: 300 in, 30 out`. A paper whose answer was unusable is asked about
once more, in one request with the other such papers; still unusable, it
stays pending and is listed. One paper per request is not needed: in one
measurement (50 papers, one model, 2026-11-23) a batch of 50 and five
batches of 10 cost about 835 and 905 tokens per paper and agreed on 48
to 49 of the 50. `llm classify --dry-run` prints the prompt exactly.
That line and that measurement are of the batch classifier
(`--no-tools`). With tools, every tool call and every model call is
shown with its tokens (with an Anthropic model also what its prompt
cache read and wrote, scholar #581); `llm classify --help` puts the cost
at about 2-4 times that of `--no-tools`, less with an Anthropic model.

**Copies of one work.** Within one search, a DOI-less copy folds into the
DOI copy of the same work; a work that reaches the session with a DOI from
one search and without from another (or from an older scholar) stays two
entries. `sessions show` lists `Foldable copies: N — run scholar
sessions reconcile <name>`, `Conflicting copies` (decided differently,
left to you), `Copies decided alike, not merged` and `Possible copies, not
reconciled` (ids in `-f json`). Fold them explicitly:

```bash
scholar sessions reconcile <session> --dry-run   # list what would be folded
scholar sessions reconcile <session>             # fold; notes move with them
```

A copy nobody screened folds into the decided one; two equal decisions
become one. Describe this in the method's deduplication paragraph.

**Sessions are safe to work on in parallel.** A save merges with the file on
disk, so a long `scholar enrich` no longer wipes an `llm context`/`llm
classify` run that saved in the meantime; if two processes decide the same
paper differently, the later save wins and a warning names both decisions.
Every save is atomic and keeps the previous version as `<name>.json.bak` in
the sessions directory (`$SCHOLAR_DATA_DIR/review_sessions/`, by default
`~/.local/share/scholar/review_sessions/`); notes files get a `.bak` too.
`scholar enrich` also keeps a copy from before the run,
`<name>.json.pre-enrich-<UTC time>.bak` (the newest three), since it saves
every 50 papers and `.bak` then holds only the last of those saves.

A save never writes without the session's lock. It waits up to 300 s
(warning after 10 s); if the lock is still held, or you press Ctrl-C
while waiting, the command exits 1 (130) with one line and keeps what it
would have saved as `<name>.json.unsaved-<time>-…` beside the session.
`scholar sessions recover <that file>` merges it back under the lock and
deletes it (`--discard` drops it); `sessions list` warns about such
files. A save is linear in the session's size (about 8 s for 30,000
decisions with five links each, measured on an invented session), so two
commands on one large session take turns instead of losing records.

- An unreadable session file is a hard error ("Cannot read session file …
  Nothing was saved"): `search -n`, `--review` and `rq` exit 1 instead of
  starting a fresh session over it. Restore `<name>.json.bak` (or rebuild
  from a committed `sessions export`); never delete the file to get going.
  A save over such a file, or over one of a newer format (every save
  writes `"format"`; scholarcli #495), is refused: nothing is written to
  it, and the changes are kept in `<name>.json.unsaved-…`. Repair or
  restore the session file, then `scholar sessions recover <kept file>`.
- `sessions list` warns about sessions that have search records but no
  decisions and no research context (`needs_check` in `-f json`): either not
  screened yet, or screened and lost by an older scholar — check the `.bak`
  and the committed export before rescreening.
- `sessions export` is all-or-nothing: it writes every requested format or,
  on any failure, prints one line, exits 1 and leaves earlier outputs
  byte-identical, so a failed export never leaves a half-updated audit
  record in the repo. The files are moved into place as one transaction;
  a failure or Ctrl-C part-way puts the earlier files back and the
  message says whether anything changed. A killed export (SIGKILL, power
  loss) leaves `.scholar-staging-*` or `.scholar-replaced-*` in the
  output directory; the next export warns about them and deletes nothing.
- Open a CSV in a spreadsheet only from `sessions export -f csv
  --spreadsheet-safe` (or `search -f csv --spreadsheet-safe`): a cell a
  spreadsheet would run as a formula gets a `'` in front. Scripts read
  the raw file; `search -f csv` is read with `csv.reader(f,
  delimiter="\t")`, never by splitting lines.

**Classifying with audit categories.** When the session's vocabulary holds
the categories (supports-claim, qualifies-claim, adjacent-subtopic,
off-topic-false-hit), `llm classify` gives every paper exactly one of them.
Note tags such as `duplicate-record-of-cited-source` are for humans: the
model is never offered them and its attempts are dropped. A paper still
without exactly one category after the one retry is left pending and
listed at the end of the run under "Left pending, not exactly one category
tag (N):" with its paper id — decide each with `sessions decide --source
agent` (the author confirms it later) or leave it to the author.

## Network route and identity

**Run every search and enrichment through the KTH tunnel** (author,
2026-11-18). Scopus answers only from the university's network with its
COMPLETE view, the one that carries abstracts and full author lists; from
anywhere else scholar falls back to the standard view ("the COMPLETE view
is not authorized from this network … using the standard view"), and every
Scopus record then lacks its abstract and falls to the `no-abstract`
criterion. Measured 2026-11-18: the same Scopus queries gave 0 of 3 abstracts
directly and 3 of 3 through the tunnel. Open the tunnel as in
`closed-access.md` (step 1), then set the route once for the shell:

```bash
export SCHOLAR_PROXY=socks5h://127.0.0.1:1081
scholar providers check      # must print "Route: proxy socks5h://…"
```

Mind the search cache. Scopus results are cached per view: through the
tunnel scholar confirms the COMPLETE view with one probe and runs a query
cached only in the standard view again. When it cannot confirm COMPLETE
(the probe failed), it serves the cached standard-view results and says
so once: `scopus: serving cached standard-view results (no abstracts,
first author only) because the COMPLETE view could not be confirmed
(…)`. On that WARNING, check the route, then `scholar cache clear
--provider scopus` (only that provider's cache; repeatable) and search
again.

Every request scholar makes — searches, enrichment, PDF downloads — leaves
by one route: `--proxy URL` (a global option, before the command:
`scholar --proxy socks5h://127.0.0.1:1081 search …`), else `SCHOLAR_PROXY`,
else requests' own `HTTPS_PROXY`/`HTTP_PROXY`. Prefer `socks5h://` (the
tunnel resolves host names too); SOCKS needs PySocks in scholar's venv
(`pipx inject scholarcli PySocks`). A proxy URL that cannot work stops the
command with exit 2 instead of making every search fail quietly. `providers
check` prints the route first (`Route: proxy socks5h://127.0.0.1:1081
(--proxy)`, credentials redacted); `--show-ip` adds the exit address, asked
of a third party (ipify), so only on request. The university tunnel and
the full-text recipe: `closed-access.md`.

Scholar identifies itself as `scholar/<version>
(+https://github.com/dbosk/scholarcli)`, without an e-mail address
(`SCHOLAR_EMAIL` still goes to OpenAlex, Crossref and Unpaywall through
their own parameters); `SCHOLAR_USER_AGENT` overrides it. Set it to a
browser's user agent only for the one retry of a refused full-text fetch
that `closed-access.md` ("A browser user agent") allows, never for searches.
A bot check (Cloudflare, a login form actually served, DBLP's anti-bot page)
stays a stopping point, not an obstacle to get around. A
redirect through a login host may be a session round trip instead: see
`closed-access.md`, "Read the redirects".

## Cache

```bash
scholar cache info                 # sizes, incl. an "LLM caches" row
scholar cache clear                # search/enrichment caches; keeps paid LLM output
scholar cache clear --provider scopus  # one provider's cache (repeatable)
scholar cache clear --include-llm  # also the LLM synthesis caches
```

`cache clear` keeps the synthesis caches, which hold paid model output, and
says how many it kept. Several `scholar` processes may run at once (e.g.
parallel agents' searches): since #175 saves are locked, atomic and merged
with the file on disk, and an unreadable cache file is never overwritten
(the process's entries go to `<name>.pkl.unmerged-<pid>` beside it, with
a warning). One race remains: a process running during `cache clear` may
write its loaded entries back, so clear with no other scholar running. The citation-key change (#115) invalidated cached
synthesis prose once, so the first `llm synthesize` after upgrading calls
the model again.

## Writing `FOUND-VIA` for each source

The rule: the line must let someone **repeat the search**. For a paper that came
from a `scholar` session, do not hand-write it — generate it:

```bash
scholar prov found-via "<doi-or-hash>"   # prints the exact FOUND-VIA line(s)
scholar search "..." -f bibtex+prov      # bakes it into each entry's block
```

Patterns by source:

```text
# scholar (preferred — records the query; or use `prov found-via`)
FOUND-VIA: scholar search "authenticated encryption" -p s2 -p dblp
# an rq session too: one `scholar search` per provider query rq ran, never `scholar rq`
FOUND-VIA: scholar search '("large language model" OR LLM) AND novice programming'
             -p openalex --limit 0 (session "rq-demo"; research question: "...")
FOUND-VIA: scholar search 'TS=("command line" AND novice*)' -p wos
             (session "vt-terminal-systematic")   # prefer naming the session

# Google Scholar (manual)
FOUND-VIA: Google Scholar "power of feedback meta-analysis", picked result #1

# General web search + fetch
FOUND-VIA: WebSearch "cognitive load theory original paper" -> WebFetch <url>

# Crossref / DOI metadata lookup
FOUND-VIA: Crossref DOI 10.1023/A:1022193728205 (metadata + verification)

# Followed from a cited source (seed key, direction, source, filter, count, date)
FOUND-VIA: forward chaining from Caplin2026ABCs (OpenAlex filter=cites:W4415513885,
             authorships.author.id:<ids>; 3 of 27 citing works, 2026-12-01);
             in no session: <the cause, e.g. which group of the queries it fails>

# deep-research skill (hard/contested claims)
FOUND-VIA: deep-research "<question>" (report cited <source>)
```

Use Crossref to turn a known DOI into clean BibTeX metadata, e.g.
`WebFetch https://api.crossref.org/works/<DOI>` or
`https://doi.org/<DOI>` with a BibTeX `Accept` header — but still read the
source itself before writing the `QUOTE`.
