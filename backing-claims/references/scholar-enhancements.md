# `scholar` support for this skill: shipped + future ideas

The workflow ideas captured here have been implemented in `scholar` (repo
`dbosk/scholarcli`, formerly `dbosk/scholar`). This file records what shipped, so a missing command can
be traced to the change that brings it, and holds any future ideas.

## Shipped (use these; see `scholar-cookbook.md` for recipes)

| Issue | Capability | Command |
|-------|------------|---------|
| [#49](https://github.com/dbosk/scholar/issues/49) | Provenance-stub BibTeX export | `scholar search ... -f bibtex+prov` |
| [#50](https://github.com/dbosk/scholar/issues/50) | Reproducible `FOUND-VIA` for a paper | `scholar prov found-via <id>` |
| [#51](https://github.com/dbosk/scholar/issues/51) | Candidate `QUOTE` passages from a PDF | `scholar pdf quote <url> --claim "..."` |
| [#52](https://github.com/dbosk/scholar/issues/52) | Retraction / currency check (Crossref) | `scholar verify <session>` |
| [#53](https://github.com/dbosk/scholar/issues/53) | Provenance ⇄ notes round-trip | `scholar prov import/export <bib>` |

`-f bibtex+prov`, `pdf quote`, and `verify` ship in `scholar` ≥ 1.20; the `prov`
group landed shortly after. If `scholar prov` is unknown, run
`pipx upgrade scholarcli` (or reinstall from `~/devel/scholar`).

`scholar` uses noweb literate programming (`src/scholar/*.nw` are the source of
truth; activate the `literate-programming` skill before editing). Relevant
files: `src/scholar/cli.nw` (commands), `src/scholar/crossref.nw` (verify),
`src/scholar/pdf.nw` (quote), `src/scholar/notes.nw` (prov round-trip).

## Shipped 2026-09-02 (installed via pipx from the stacked tip of dbosk/scholar PRs #80 and #81)

| Capability | Command |
|------------|---------|
| Audit table of a classified session as an `\input` fragment (its rules then; replaced by #773, see "Delivered December 2026, mid-month") | `scholar sessions export SESSION -f table --lang sv --label sok-A --track "sökspår 1" --theme TAG=NAME -o base` → `base.tex` |
| Record who decided | `scholar sessions decide … --source human\|llm` (a human decision on an LLM row marks it `llm_reviewed`; `agent` added by #162, below) |
| OpenAlex API key (bearer token; a free key raises the metered daily budget tenfold) | `OPENALEX_API_KEY` in the environment; `scholar providers check` shows remaining budget and reset time; a 429 with the budget spent blocks the group until the reset |
| `\input`-able report / synthesis | `scholar sessions export -f latex --no-standalone`; `scholar llm synthesize -f latex --no-standalone --output …` |
| List-valued venues no longer crash the export | — |

`-f table --bearing-only` shipped the same day (PR #80 commit f814c33):
bearing rows only, excluded counts in the caption, no session name in the
compiled text (a `% Session:` comment at the top of the fragment),
databases listed full-name-first, bookkeeping tags shown as notes,
`--theme` as the allowlist for cited rows (no longer so since #773). Verified against
`scripts/session_table.py` on a 715-record session: identical rows,
cited counts and reasons. The script stayed as the CSV-based fallback
until 2026-11-27, when it was deleted.
The follow-ups queued then (DBLP zero-hit retry, atomic export writes,
venue normalisation at ingest) are delivered by the PRs below.

## Delivered October 2026 (PRs #115–#118, #124, #125; no version bump)

Opened 2026-10-11; until they are merged and the pipx install is rebuilt
from main, the installed scholar lacks these (`scholar --help` without
`--proxy` is the tell).

| PR | Capability | Where it shows |
|----|------------|----------------|
| [#116](https://github.com/dbosk/scholar/pull/116) | A failed search is recorded as failed, not 0: `failed (reason)`, `N, incomplete (reason)`, `N after k retries` | `sessions show`, `search -f csv` (`# Results:`, `# Retries:`), report |
| #116 | `providers check` fails on a JSON API answering with HTML (DBLP's anti-bot page) | exit 1, `http error` |
| #116 | DBLP repeats empty multi-term answers (2 s, 5 s), recorded as retries | session record |
| #116 | Scopus empty result sets are 0 papers (no placeholder record); list-valued venues normalised at ingest | — |
| [#117](https://github.com/dbosk/scholar/pull/117) | Session saves merge with the file on disk; atomic writes keep `<name>.json.bak`; an unreadable session (or notes file) is a hard error; `sessions list` flags sessions with records but no decisions and no context | `sessions list`, `.bak` |
| #117 | `sessions export` is all-or-nothing | exit 1, old outputs untouched |
| [#115](https://github.com/dbosk/scholar/pull/115) | `llm classify`: exactly one audit category per paper, note tags never assigned, failures left pending and listed | end of the run |
| #115 | Audit table: the status wins (discarded = "…, excluded"), "n/a" for a missing confidence, `sessions decide --confidence/-c` | `sessions export -f table` |
| #115 | One citation-key scheme for report, synthesis and `search -f bibtex` (`smith2024`, `smith2024a`, `nd`); synthesis cache invalidated once | `.bib` keys |
| #116 | The "Databases:" sentence names every provider that answered (zero hits included), notes partial failures, and names preprint servers properly | table caption |
| [#118](https://github.com/dbosk/scholar/pull/118) | `--proxy URL` / `SCHOLAR_PROXY` for every request; `providers check` prints the route, `--show-ip` the exit address; own User-Agent (`SCHOLAR_USER_AGENT` overrides); one rate limiter for every client | `providers check`, `pdf fetch` |
| [#124](https://github.com/dbosk/scholar/pull/124) | `cache clear` keeps paid LLM caches (`--include-llm` removes them) and really clears the Crossref cache | `cache info` |
| [#125](https://github.com/dbosk/scholar/pull/125) | DBLP paced at 2 s per request and routed through the proxy; homonym numbers ("Wei Wang 0001") dropped, stored sessions reconciled | — |

Not delivered: DBLP itself. It blocks API clients with an anti-bot
page (dbosk/scholar#94); scholar does not try to get past it, so DBLP
coverage stays lost until DBLP lifts the block.

## Delivered November 2026 (PRs #141–#147, merged 2026-11-18)

The repository is now `dbosk/scholarcli`. Until the pipx install is rebuilt
from main, the installed scholar lacks these (`scholar sessions check
--help` failing is the tell).

| Issue | Capability | Command |
|-------|------------|---------|
| [#135](https://github.com/dbosk/scholarcli/issues/135) | Match title and abstract only: OpenAlex and its preprint servers (`search.title_and_abstract`), Scopus (`TITLE-ABS-KEY()` unless the query names fields), WoS `TS=` already; s2, dblp, ieee, arxiv, hal warn and do not record it; `scholar syntax` lists each provider's default fields | `scholar search … --in title-abstract` (also `rq`) |
| [#140](https://github.com/dbosk/scholarcli/issues/140) | A search record is identified by query, provider and filters: full-text and `--in title-abstract` runs (or different `--year`) are separate records; `sessions show` and the report print the flags | `sessions show` |
| [#136](https://github.com/dbosk/scholarcli/issues/136) | OpenAlex search by meaning held against sessions: per question each work's place and bucket (bearing, adjacent, unclassified, other topic, excluded, not in any session), a tally, known studies' places; read-only. Replaces `scripts/semantic_check.py` | `scholar sessions check S [S…] -s "Q" [-k DOI-or-title] [-o DIR]` |
| #136 | The ranked list itself, labelled `top N, ranked (not a count)`; only provider of a run, no filters | `scholar search "Q" -p openalex-semantic` |
| [#137](https://github.com/dbosk/scholarcli/issues/137) | Enrich only pending papers and only the named fields; batched OpenAlex DOI lookups (name `openalex` first); saved every 50 papers; Ctrl-C/SIGTERM keeps the progress (exit 130) | `scholar enrich S --pending-only --fields abstract --enrich-providers openalex,…` |
| [#138](https://github.com/dbosk/scholarcli/issues/138) | OpenAlex prepaid and one-time credit shown; a spent daily allowance no longer blocks while credit remains | `scholar providers check` |
| [#139](https://github.com/dbosk/scholarcli/issues/139) | Clear one provider's cache; a WARNING when cached standard-view (abstract-less) Scopus results are served because COMPLETE could not be confirmed | `scholar cache clear --provider scopus` |
| [#130](https://github.com/dbosk/scholarcli/issues/130) | Start-up about 2.3 s faster (snowball and tuxedo imported lazily) | — |
| [#148](https://github.com/dbosk/scholarcli/issues/148) | Semantic Scholar kept at one request a second (0.9/s) across endpoints, retries, threads and processes; retries reported, a lost connection pauses S2 for 60 s | `scholar providers limits` |

`scripts/openalex_title_abstract.py` is replaced by `--in title-abstract`;
both scripts were removed from this skill.

Merged the same day, from the MFA review's follow-ups (PRs #149, #155–#158,
#178–#184; installed via pipx from main at 51c296e; `scholar llm sample
--help` failing is the tell of an older install):

| Issue | Capability | Command |
|-------|------------|---------|
| [#150](https://github.com/dbosk/scholarcli/issues/150) | An OpenAlex search cut short by a rate-limit block is recorded `N, incomplete (…)` (pages kept), never 0 | `sessions show` |
| [#151](https://github.com/dbosk/scholarcli/issues/151) | OpenAlex refusals carry OpenAlex's own message, plus a key hint when a key would help | `failed (HTTP 503: …; no API key: set OPENALEX_API_KEY)` |
| [#152](https://github.com/dbosk/scholarcli/issues/152) | Spent-budget warning of the semantic search has the key hint; an authorless match is not labelled title+author | `sessions check` |
| [#153](https://github.com/dbosk/scholarcli/issues/153) | `enrich` keeps a copy from before the run | `<name>.json.pre-enrich-<time>.bak` |
| [#154](https://github.com/dbosk/scholarcli/issues/154) | Dependencies updated (Dependabot alerts closed) | — |
| PR #155 | User-Agent and help name `dbosk/scholarcli` | — |
| [#159](https://github.com/dbosk/scholarcli/issues/159), [#160](https://github.com/dbosk/scholarcli/issues/160) | API keys and `mailto` addresses redacted from error text; the contact email kept out of test runs | `providers check` |
| [#161](https://github.com/dbosk/scholarcli/issues/161) | S2: Boolean queries and `-l 0` go to the bulk search (title+abstract, stemmed, most cited first when capped, 100 000 cap); plain words with a limit to relevance (stops at 1 000, marked incomplete); endpoint recorded as `via`; other databases' field syntax refused as failed | `-p s2`; `sessions show` `s2 (via bulk)` |
| #161 | Semantic Scholar snippet search as a backend of the check by meaning | `sessions check -b s2-snippets` |
| [#162](https://github.com/dbosk/scholarcli/issues/162) | `--source agent` (and `agent_reviewed`); `--source` required off a terminal (exit 2); a machine decision cannot replace a human or reviewed one without `--force`; unknown sources read as unknown, unreviewed, uncited | `sessions decide --source human\|agent\|llm` |
| [#163](https://github.com/dbosk/scholarcli/issues/163) | The LaTeX report counts decisions by source, shows unreviewed machine decisions and names every search | `sessions export -f latex` |
| [#164](https://github.com/dbosk/scholarcli/issues/164) | One search record per provider; old merged records labelled as such, naming each failing provider | `sessions show` |
| [#165](https://github.com/dbosk/scholarcli/issues/165) | A provider skipped for a cooldown or spent quota is recorded as `failed (skipped: …; resets …)` | `sessions show` |
| [#166](https://github.com/dbosk/scholarcli/issues/166) | Totals and caps: `100 of 2,130 (capped at 100)`; the record kept is the latest answered run of the widest scope; caption "capped at the limit for k of n queries" | `sessions show`, caption |
| [#167](https://github.com/dbosk/scholarcli/issues/167) | `searched_at`/`fetched_at` per record; caption "Searched A to B."; `bibtex+prov` `DATE` is the fetch date, never today for a cache hit | `sessions show`, `-f bibtex+prov` |
| [#168](https://github.com/dbosk/scholarcli/issues/168) | Each LLM decision stores model, time, prompt version, reason, truncated-abstract flag; an unusable answer leaves the paper pending; only reviewed examples by default; report section "LLM screening" | `llm classify`, report |
| [#173](https://github.com/dbosk/scholarcli/issues/173) | Seeded random sample of unreviewed LLM/agent decisions for the author's review; disagreement rate with a 95% modified Wilson interval | `scholar llm sample S --discarded\|--kept -n N --seed K [--report]` |
| [#169](https://github.com/dbosk/scholarcli/issues/169) | Audit caption counts exclusion-criterion discards per criterion ("excluded for lack of an abstract"), not as duplicates of cited sources | `sessions export -f table` |
| [#170](https://github.com/dbosk/scholarcli/issues/170) | A DOI-less copy folds into the DOI copy of the same work within a search; copies across searches listed by `sessions show` and folded on request; DOI-less works no longer merge across years | `scholar sessions reconcile S [--dry-run]` |
| [#174](https://github.com/dbosk/scholarcli/issues/174) | Tests clear provider key attributes set at import | — |
| [#175](https://github.com/dbosk/scholarcli/issues/175) | Concurrent scholar processes no longer empty the cache (locked, atomic, merged saves; unreadable files never overwritten) | — |
| [#176](https://github.com/dbosk/scholarcli/issues/176) | `bibtex+prov` stubs carry `% COUNTER: TODO`; `prov import/export` keep `COUNTER` and read wrapped (indented continuation) field lines as one value | `scholar search ... -f bibtex+prov`, `scholar prov` |
| [#177](https://github.com/dbosk/scholarcli/issues/177) | Re-deciding with a new status replaces the old category tags | `sessions decide` |

`scholar llm sample --help` now names the modified Wilson interval the
report computes (dbosk/scholarcli PR #187).

Merged 2026-11-19 (PRs #189, #193, #197–#202, #205; installed via pipx
from main at f8b9ca2; `scholar sessions decide --help` without `--untag`
is the tell of an older install):

| Issue | Capability | Command |
|-------|------------|---------|
| [#188](https://github.com/dbosk/scholarcli/issues/188) | A provider known only from records without an outcome is listed "Also queried, with no recorded outcome", not as searched | caption, report |
| [#192](https://github.com/dbosk/scholarcli/issues/192) | A re-run with `-n` keeps the stored paper (abstract, sources) and unites providers | `search -n` |
| [#195](https://github.com/dbosk/scholarcli/issues/195) | Remove a tag (`--untag`, before `--tag`); a category `--tag` replaces the old category whatever the status; two categories in one decide are refused. `--untag` is part of a decision: a machine untag needs `-c` again, a human untag reviews an agent/LLM decision | `sessions decide S --keep --untag no-abstract --source agent -c 0.9 --doi …` |
| [#196](https://github.com/dbosk/scholarcli/issues/196) | An audit row shows the note tags of every copy of the work (pending copies too); themes stay with their copy | `sessions export -f table` |
| [#191](https://github.com/dbosk/scholarcli/issues/191) | Papers from pre-#164 merged searches are credited only to providers their `sources` (or a per-provider link) confirm, in the audit rows, the caption and the report | `sessions export` |
| [#190](https://github.com/dbosk/scholarcli/issues/190) | A failed or skipped re-run replaces a record without an outcome unless a link or a paper naming that provider shows it answered | `sessions show`, report |
| [#185](https://github.com/dbosk/scholarcli/issues/185) | S2 bulk: whole hyphenated tokens quoted (`"don't-care"`), `~N` kept outside the quotes and routed to bulk, a wildcard after a hyphenated word refused | `-p s2` |
| [#194](https://github.com/dbosk/scholarcli/issues/194) | Concurrent saves fill gaps in a paper from the other process's copy (a field both hold keeps this process's value, #206) | — |
| [#181](https://github.com/dbosk/scholarcli/issues/181) | A session saves into the file it was loaded from; a file whose stored name differs is warned about and flagged by `sessions list` (`name_mismatch`) | `sessions list` |

Merged 2026-11-19, third round (PRs #208–#242; installed via pipx from
main at 4ba7a23; `scholar sessions relabel --help` failing is the tell of
an older install):

| Issue | Capability | Command |
|-------|------------|---------|
| [#216](https://github.com/dbosk/scholarcli/issues/216) | Correct who decided without touching the decision: only unreviewed targets (`agent`, `llm`); LLM trace and confidence kept; `pre-relabel` backup; each decision records `relabelled` (from, to, at, note, by) | `sessions relabel S --from human --to agent --all --dry-run --note … --by …` |
| [#218](https://github.com/dbosk/scholarcli/issues/218) | Audit table: a row is cited when the text's bibliography cites the work, whoever decided; cited exclusions and works the session lacks are listed on stderr; uncited keeps counted apart | `sessions export S -f table --cited-from refs.bib` |
| [#220](https://github.com/dbosk/scholarcli/issues/220) | Non-Latin text (and Latin letters T1 lacks) wrapped in `\scholarnonlatin{…}` instead of dropped; defined only where used (text under XeLaTeX/LuaLaTeX, a marker under pdfLaTeX); standalone reports load T1; rows starting with `[` compile | `sessions export`, `llm synthesize` |
| [#230](https://github.com/dbosk/scholarcli/issues/230) | `search -f bibtex`/`bibtex+prov` escape their fields; provenance blocks record `% ID: <paper id>`; an `@preamble` defines `\scholarnonlatin` when needed | `search -f bibtex+prov`, `prov import/export` |
| [#204](https://github.com/dbosk/scholarcli/issues/204) | A work's audit row comes from its confirmed copy (a human or reviewed verdict on the work), not from an unreviewed classifier copy; `no-abstract`/version-note discards judge only the record | `sessions export -f table` |
| [#224](https://github.com/dbosk/scholarcli/issues/224) | Classifier and relayed `--source llm` answers must have a category that fits the status; all four categories are offered once a session uses any | `llm classify`, `sessions decide --source llm` |
| [#237](https://github.com/dbosk/scholarcli/issues/237) | Session arguments: a label fitting two files exits 2; `foo.json` / `<hash>.json` pick a file; paths outside the sessions dir refused | every command taking a session |
| [#248](https://github.com/dbosk/scholarcli/issues/248) | Set unreviewed decisions back to pending to redo a screen in place, keeping the search records; the old decision and its trace go into a `resets` history; human/reviewed decisions refused; `pre-reset` backup | `sessions reset S --source agent --dry-run` |
| [#249](https://github.com/dbosk/scholarcli/issues/249) | An agent decision records its reason, who and when (`agent_reason`, `agent_by`, `agent_decided_at`); batches give each paper its own reason and confidence | `sessions decide S --keep --tag … --source agent --reasons-file reasons.tsv --by NAME` |
| [#245](https://github.com/dbosk/scholarcli/issues/245) | An agent's correction can keep the classifier's trace (model, prompt, reason); `sessions show` marks a trace under someone else's decision | `sessions decide S --discard --tag off-topic-false-hit -c 0.8 --source agent --keep-trace --doi …` |
| [#228](https://github.com/dbosk/scholarcli/issues/228) | Two decisions under one id survive appends and concurrent saves; `decide` refuses copies decided apart unless `--all-copies` | `sessions decide … --all-copies` |
| [#206](https://github.com/dbosk/scholarcli/issues/206), [#219](https://github.com/dbosk/scholarcli/issues/219) | Concurrent saves merge paper fields three ways (a retraction found by `verify` survives a stale save); Crossref notices are united | — |
| [#203](https://github.com/dbosk/scholarcli/issues/203), [#207](https://github.com/dbosk/scholarcli/issues/207), [#213](https://github.com/dbosk/scholarcli/issues/213), [#214](https://github.com/dbosk/scholarcli/issues/214) | Appends load only their own session file and keep the right merge baseline; a namesake never inherits another work's decision | `search -n` |
| [#215](https://github.com/dbosk/scholarcli/issues/215), [#221](https://github.com/dbosk/scholarcli/issues/221), [#231](https://github.com/dbosk/scholarcli/issues/231), [#233](https://github.com/dbosk/scholarcli/issues/233), [#241](https://github.com/dbosk/scholarcli/issues/241) | Copy lists show same-id pairs; listings and pooled samples read sessions by file; DBLP homonym numbers no longer split audit rows; the Crossref contact address is read per request | `sessions show`, `llm sample --report` |

## Delivered November 2026, later rounds (PRs #261–#354)

Merged 2026-11-20 to 2026-12-01 (PRs #261–#372; installed via pipx from
main at e5a4521 on 2026-12-01; `scholar prov check --help` failing is the tell of
an install older than 2026-11-27, and its text lacking "failed Crossref
lookup" of one older than 2026-12-01). The screening procedure these serve is
`agent-screening.md`; its batch checks moved from the skill into
scholar with #562 (below).

| Issue | Capability | Command |
|-------|------------|---------|
| #301 | Searches fetch everything unless `--limit` is given; a notice on stderr when a provider reports 10,000 results or more; reproduced commands always carry the limit | `scholar search "q" -p openalex` (no `-l`); `scholar syntax` lists what an unlimited search costs per provider |
| #303 | Scopus and Web of Science are asked for relevance order (they answered newest first); every search records the order of its answer (`relevance`, `date`, `citations`, `unknown`) | `sessions show` " — order: relevance" |
| #302 | Each paper's place in each answer is stored; a first screening tier is selected from the places | `sessions export S -f screen-sheet --pending --top 100 [--min-providers N] [--provider P --query-like T]`; `llm classify S --top 100` |
| #315 | A seeded random sample of the pending records outside the tier, recorded in the session; rate of bearing records with a modified Wilson interval, withheld until the draw is fully screened | `sessions export S -f screen-sheet --pending --top 100 --rest-sample 60 --seed 7`; `sessions tier-sample S --report`; `llm classify S --tier-sample ID` |
| #292 | Sheets in batches with a batch id that travels with the verdicts; a first-screen sheet of pending papers; returned files compared with the sheet; reset by batch | `sessions export S -f screen-sheet --pending --batch-size 100`; `sessions decide … --reasons-file r.tsv --sheet BASE-001.tsv --strict`; `sessions reset S --batch ID` |
| #316 | A save is linear in the session's size and never writes without the lock: it waits up to 300 s, then keeps the session in a file beside it | `scholar sessions recover FILE` (`--discard` to drop it); `sessions list` warns about kept files |
| #285 | CSV cells that a spreadsheet would read as a formula get a `'` in front, reversibly | `sessions export -f csv --spreadsheet-safe`; `search -f csv --spreadsheet-safe` |
| #300 | `search -f csv` is written by the csv module: a field with a tab, line break or quote mark is quoted | read with `csv.reader(f, delimiter="\t")`; never drop `#` lines before parsing |
| [#306](https://github.com/dbosk/scholarcli/issues/306) | The classifier asks again only about the papers whose answer was unusable, in one request; each run ends with a line of requests, retried papers, papers left pending and tokens; a dry run prints the prompt exactly | `llm classify S` (last line "Requests: …"); `llm classify S --dry-run` |
| [#304](https://github.com/dbosk/scholarcli/issues/304) | `.bib` values no longer stop pdfLaTeX or biber: LaTeX in a title is decoded when every command is on an allow-list, else printed literally; an unpaired brace in a DOI or URL is percent-encoded (and decoded again by `prov import` and `--cited-from`); DOIs with `#` or `?` are sent whole in request paths | `search -f bibtex`, `-f bibtex+prov`, `sessions export -f latex` (keys unchanged) |
| [#320](https://github.com/dbosk/scholarcli/issues/320), [#335](https://github.com/dbosk/scholarcli/issues/335) | `sessions export` moves its files into place as one transaction: a failure or Ctrl-C part-way puts the earlier files back and says so; directories a killed export left are reported, never deleted | `sessions export …` |
| [#319](https://github.com/dbosk/scholarcli/issues/319) | Notes are never written without their lock (30 s, then one line and nothing written); a sampled paper that is renamed afterwards (homonym number, adopted preprint) is still found by the sample's report | `llm sample --report`, `sessions tier-sample` |
| [#310](https://github.com/dbosk/scholarcli/issues/310) | The method is documented with the tool: a tutorial lesson on a tiered search, and a part "The methods behind the defaults" in `doc/scholar.pdf` (procedure, the measurements, one backing chapter per claim) | `scholar tutorial run tiered-search` |
| [#253](https://github.com/dbosk/scholarcli/issues/253) | Double screening: a second screener's verdict is stored beside the decision, never over it (`screenings`); a screener cannot screen their own decision; `--by` required | `sessions screen S --as agent --by NAME --verdicts-file v.tsv` |
| #253 | A classifier second screen of decided papers, blind by construction of the prompt (the first verdicts are not shown) | `llm classify S --second-screen --over machine` (or `--sample ID`) |
| #253 | Agreement per pair of screeners: the table, observed, positive and negative agreement, Cohen's kappa always with its prevalence and bias indices; no verbal label; an interval only over a stored random sample | `sessions agreement S [--sample ID] [--pair A,B] [-f json]` |
| #253 | Conflicts between screeners (status, or category only) and which a human resolved by deciding afterwards | `sessions conflicts S [--unresolved] [--status-only]` |
| #253 | Blind review in the TUI: the machine's verdict on sampled papers is hidden until the reviewer's own is recorded as a screening | `sessions resume S --blind --by NAME` |
| #253 | A sheet for a second screener (id, title, year, venue, abstract; no verdicts); the report, the synthesis summary and the audit caption state the double screen when there is one | `sessions export S -f screen-sheet [--sample ID] [--undecided-by NAME]` |
| [#254](https://github.com/dbosk/scholarcli/issues/254) | Samples by confidence band, with an upper bound, of decisions without a confidence, or a census; per-band rates with intervals, a weighted estimate for the whole and no interval for it | `llm sample S --discarded --bands 0.5,0.7,0.9 -n 30 --seed K`; `--max-confidence`, `--no-confidence`, `--census` |
| [#255](https://github.com/dbosk/scholarcli/issues/255) | A confirmed record whose category does not fit its status is no longer shown to the classifier as an example | `llm status` (row "Confirmed, not examples") |
| [#256](https://github.com/dbosk/scholarcli/issues/256) | Quotes in a machine reason (three words or more, in double quote marks) are checked against the record's title and abstract; misses are listed, and refused with `--strict-quotes` | `sessions decide … --reasons-file r.tsv --strict-quotes`; `sessions show` |
| [#257](https://github.com/dbosk/scholarcli/issues/257) | A human decision made in the TUI or with `decide` records when, through which, and (if given) by whom; `human` decisions without such a record are counted apart | `sessions decide --source human --by NAME`; `sessions show` "Decided by:" |
| [#258](https://github.com/dbosk/scholarcli/issues/258) | Store an abstract found by hand, with where it was found; `enrich` never replaces it | `sessions set-abstract S --doi D --file a.txt --from "…"` (or `--abstracts-file`) |
| [#259](https://github.com/dbosk/scholarcli/issues/259) | `enrich` ends by saying, for papers still without an abstract, whether every database answered, none was asked, or lookups failed (per provider and reason); failed Crossref checks are counted | `scholar enrich S` |
| [#260](https://github.com/dbosk/scholarcli/issues/260), [#270](https://github.com/dbosk/scholarcli/issues/270) | Abstracts also from Crossref and Europe PMC (asked before Scopus, only while the abstract is missing); Crossref paced by its documented pools | `--enrich-providers …,crossref,europepmc,scopus` |
| [#287](https://github.com/dbosk/scholarcli/issues/287), [#290](https://github.com/dbosk/scholarcli/issues/290) | Abstract fields holding something else (a disclosure, keywords line, table of contents, under 100 characters) are flagged, never dropped; `enrich` asks later sources for a better one; multi-paragraph abstracts stored as lists are joined | `sessions show` "(doubtful abstract: …)"; `python -m scholar.abstract_check export.json` |
| [#291](https://github.com/dbosk/scholarcli/issues/291) | Batch checks on a reasons or verdicts file: a reason shared by at least 10 records with different titles, one confidence on every row of 20 rows or more; refused with `--strict`; the same over stored reasons | `sessions decide … --dry-run`; `--strict`; `sessions check-batches S` |
| [#293](https://github.com/dbosk/scholarcli/issues/293) | After machine or agent verdicts, one line counts the records decided without an abstract or on a doubtful one; `enrich` records per paper when it last asked and what came of it | stderr of `decide`, `screen`, `llm classify` |
| [#296](https://github.com/dbosk/scholarcli/issues/296) | Put a PDF you hold into the cache under its URL or DOI (where a publisher answers with a bot check); imports survive `pdf clear`; downloads are written whole or not at all and must be readable | `scholar pdf import FILE --doi D --from "…"` |
| [#275](https://github.com/dbosk/scholarcli/issues/275) | Retire a search record (kept with its papers, counted apart in reports and the caption) | `sessions retire-search S --record 3fa9 --note "…"` |
| [#272](https://github.com/dbosk/scholarcli/issues/272) | `--cited-from` also matches a title that differs by an edition phrase or a chapter number, when unambiguous | `sessions export -f table --cited-from refs.bib` |
| [#262](https://github.com/dbosk/scholarcli/issues/262) | Audit table: numbers in the language's format, whose confidence a row shows (model or agent), "Databases searched:", a separator where non-Latin text touches Latin | `sessions export -f table --lang sv` |
| [#281](https://github.com/dbosk/scholarcli/issues/281), [#280](https://github.com/dbosk/scholarcli/issues/280) | The per-decision CSV has the classifier's trace columns; `decide --keep-trace` prints the session's name again | `sessions export -f csv` |
| [#273](https://github.com/dbosk/scholarcli/issues/273) | `sessions show` prints stored text as stored (no markup, no emoji codes) and is about three times faster on large sessions | `sessions show` |
| [#284](https://github.com/dbosk/scholarcli/issues/284) | An unknown model name is one line and exit 1, not a traceback | `llm classify -m …`, `rq`, `llm synthesize` |
| [#345](https://github.com/dbosk/scholarcli/issues/345) | Download into the PDF cache without a viewer, one row per source (source, cache path, `OK` or `ERROR: …`, text path); `--text` writes the text beside the PDF; replaces the skill's `fetch_pdf.py` | `scholar pdf fetch [SOURCE ...] [--text] [-f tsv\|json]` |
| [#346](https://github.com/dbosk/scholarcli/issues/346) | Check a `.bib`'s provenance blocks: a block per entry, required fields, placeholders, a field given twice, blocks without an entry, the header key; `--quotes` against the full texts scholar has cached (never downloading); `--metadata` title, surnames and year against Crossref (no DataCite); replaces the skill's `check_metadata.py` and the cache part of `check_provenance.py` | `scholar prov check FILE.bib... [--quotes] [--metadata] [--allow-unbacked] [-f table\|json]` |
| [#347](https://github.com/dbosk/scholarcli/issues/347) | A whole sheet decided in one run, one verdict per row, for an agent, a classifier or a human; with `--sheet --strict` missing, repeated and extra rows are refused; a human's reason is stored (`human_reason`) | `sessions decide S --verdicts-file F [--sheet B.tsv] [--strict]`; `decide --source human --reason/--reasons-file` |
| [#344](https://github.com/dbosk/scholarcli/issues/344) | The documentation's build check accepts references that cycle through up to eight states, with a warning | `make -C doc check` |
| [#349](https://github.com/dbosk/scholarcli/issues/349) (part A) | One procedure for every screener, data and commands: a batch id stored for a human's and a relayed classifier's decisions as for an agent's; decisions counted per source by reason (in words, tags only, none; a theme or motivation tag is a reason); `check-batches` reads a human's reasons; `reconcile` warns when a fold drops a human's reason | `sessions show` ("Reasons of the decisions: …"), `sessions check-batches S` |
| [#349](https://github.com/dbosk/scholarcli/issues/349) (part B) | The same rules for every screener, a human included: at most one category per record, and it must fit the status (keep: supports, qualifies, adjacent; discard: adjacent, off-topic); a discard may carry an exclusion criterion and no category ("bears on the claim but excluded"); a changed category is a change, not a confirmation; confirming a stored record whose category does not fit, or that holds two, is refused. In the TUI, `r` gives or changes the reviewer's reason (refused on another reviewer's decision) and `K` on a record already kept leaves its tags | `sessions decide … --verdicts-file`; `sessions resume S --by NAME`, key `r` |
| [#353](https://github.com/dbosk/scholarcli/issues/353), [#355](https://github.com/dbosk/scholarcli/issues/355), [#356](https://github.com/dbosk/scholarcli/issues/356), [#359](https://github.com/dbosk/scholarcli/issues/359) | Provenance commands: a quoted `<template>` counts as a placeholder; a Crossref lookup that fails is its own outcome and makes `prov check --metadata` exit 1 (it is not "not known to Crossref"); `prov import` refuses a block with a field given twice, imports the others and exits 1; `prov export --in-place` keeps such a block as written and names it on stderr | `scholar prov check refs.bib --quotes --metadata`; `scholar prov import refs.bib` |
| [#367](https://github.com/dbosk/scholarcli/issues/367) | Models served by a local Ollama work with the classifier and `rq`: `llm-ollama` is installed with scholar. The server must be running; without it the model, or an alias to it, reads as "Unknown model" ([#371](https://github.com/dbosk/scholarcli/issues/371)) | `scholar llm classify S -m <alias or ollama/NAME>` |

Behaviour changes to know: `scholar pdf quote` exits 1 with "Download
failed" when no PDF could be had (it printed "No candidate passages
found." and exited 0); the CSV gained columns (the classifier's trace,
the human record, `reset_from`, `abstract_from`), `paper_id` stays last.

Also: no default limit (was 1000): a broad query now
fetches everything, IEEE allows 200 requests a day, OpenAlex pages cost
budget; old Scopus and WoS cache entries are not used any more (their order
was by date), so re-running an old session's searches there costs live
requests; `sessions show` and `prov found-via` print `--limit 1000` for
records made under the old default; a refused save exits 1 (130 on Ctrl-C)
with one line naming the kept file.

## Delivered December 2026 (PRs #381–#416)

Merged 2026-12-01 and 2026-12-02; installed via pipx from main at
fa056c2 on 2026-12-02 (`scholar sessions chain --help` failing is the
tell of an install older than 2026-12-01, and `scholar sessions
explain-miss --help` not naming `--record` of one older than the
evening of 2026-12-02). They came out of the post-mortem of a search that missed five
bearing studies; each replaces a work-around this skill had.

| Issue | Now | Command |
|---|---|---|
| #373 | `enrich` takes the screening tier or named records, and looks a record without a DOI up by its title in OpenAlex (taken only when first author, title as spelt and year agree and exactly one work passes) | `scholar enrich S --pending-only --top K --min-providers N --fields abstract`; `--doi`, `--paper-id`; `--title-lookup/--no-title-lookup` (unasked: at most 50 such records per run) |
| #374 | a machine's verdict on a record with no abstract and no completed lookup is refused, the whole batch, before anything is written; the message prints the `enrich` line that settles it | `sessions decide --source agent\|llm`, `sessions screen --as agent\|llm`; `--without-abstract` to record such verdicts all the same |
| #375 | the session stores the studies its searches must return and reports them per query and provider (returned, failed, capped, not recorded) | `scholar sessions known S --add REF --why TEXT`, `--remove REF`, report with `--strict`, `-f json` |
| #376 | failed and skipped searches are run again from their stored line; the screen sheet, `llm classify` and a machine's `sessions decide` say so on stderr while any is left | `scholar sessions retry S [-p P]... [--incomplete] [--dry-run]` |
| #377 | citations and references are followed into the session without a cap; every answer is stored as a count, incomplete or failed, and every work says from which paper, in which direction and by which provider it came | `scholar sessions chain S --direction citations\|references\|both [--from kept \| --paper-id ID... \| --doi D...] [-p s2\|openalex\|wos]... [--min-sources N] [--dry-run]` |
| #378 | why no search returned a work: not in the index, returned now, excluded by the filters, or excluded by group n of the query (OpenAlex; Web of Science since #392) | `scholar sessions explain-miss S (--doi D... \| --known) [--max-requests N] [--dry-run] [-f json]` |
| #379 | a query's AND-ed groups and what each provider's row of `scholar syntax` does not list for it | `scholar lint "QUERY" [-p P]...`, `scholar lint -n SESSION` |
| #380 | a work found by hand goes into the session with how it was found; `prov found-via` prints it as not reproducible | `scholar sessions add S (--doi D \| --title T [--author A]... [--year Y]) --found-via TEXT [--by NAME]` |

Merged 2026-12-02, from the first run of that build on a large session:

| Issue | Now | Where it shows |
|---|---|---|
| #396 | a search's record is still its latest run; where more papers of the session are linked to the search than the record counts, both numbers are given ("1,000 of about 14,652, incomplete (...); 6,992 papers of this session are linked to this search") | `sessions show` (JSON `linked_papers`), the lines of `sessions retry`, the report's table of searches; quote the linked number in a method when the two differ |
| #348 | a quote whose first or last word is run together with its neighbour in the stored text is "joined": a note, counted apart, not refused under `--strict`; a join that would cut a prefix or suffix stays a miss, and its message gives the record's text as stored, which, quoted, passes | `sessions decide`, `sessions screen`, `llm classify`; a mark and `joined_quotes` in `sessions show`; a count in the report's sentence on quotes |
| #399 | the tag `bears-on-claim` beside the exclusion criterion of a discard marks a work that bears on the claim; refused on a keep, beside a category, alone, and beside a criterion that means "not judged" (`no-abstract`, `insufficient-information`, a version note); not read by the agreement between screeners | `-t <criterion> -t bears-on-claim`, the TAGS column of a verdicts file; "Excluded although bearing on the claim: N" in `sessions show`; the audit caption and rows; `--bearing-only` |
| #397 | the Web of Science lookup by DOI no longer logs "has no attribute 'last_total'" on every call, and a DOI it does not hold on the Expanded tier is "none found", not "failed" | `scholar enrich` |

What a lookup record now says (`sessions decide` reads it): `none-found`,
`title-not-found` and `title-ambiguous` are completed lookups; `failed`,
`none-asked` and `no-doi` (no DOI and no lookup by title made) are not.
`llm classify` and `llm synthesize` keep the record of their own
lookups, and save it before the model is asked.

Merged 2026-12-02, later the same day (what the reviews of the above
had left open):

| Issue | Now | Where it shows |
|---|---|---|
| #386 | a lookup by DOI answers with the work under that DOI or with nothing: IEEE, Web of Science and Scopus compare the answer's DOI, and IEEE and Scopus look through 25 hits for it | `scholar enrich`; the source record of `sessions chain` on Web of Science |
| #391 | `llm synthesize` keeps a lookup record for the abstracts it looks up | `sessions show`, the line on records decided without an abstract |
| #394 | Web of Science's citing works and references are followed to the end of the answer; an answer is "failed" only when a request failed, "incomplete" with its reason otherwise; an answer of more than ten requests says so once on stderr | `scholar sessions chain S -p wos` |
| #403 | a category that does not fit its verdict is refused in every session, from the first batch on, by every way in | `sessions decide`, `sessions screen`, the TUI's blind screening, `llm classify` |
| #404 | `llm classify` leaves pending a record with no abstract and no completed lookup, and prints the `enrich` line for it; its own lookups include the lookup by title (at most 50 unasked per run, as `enrich`); a run with nothing it can send exits 1 | `scholar llm classify S`; `--without-abstract` sends such records all the same |
| #392 | `explain-miss` explains chosen searches (ids as `sessions show` prints them), a dry run is never refused and names the `--max-requests` a run passes with, a one-group query says whether the filters exclude the work too, and Web of Science can be asked beside OpenAlex (Expanded tier tested on recorded answers; Starter only on a page written by hand) | `scholar sessions explain-miss S --doi D --record ID... [-p P] [--dry-run]` |
| #393 | the OpenAlex rows state what its search page says (precedence NOT, AND, OR; words side by side are one AND group; a minus sign does not exclude; stemming); the lint reads each `*` and `?` sent to OpenAlex as a wildcard (refused, 400), as what the page calls punctuation, as a question mark, or as unsettled, on three recorded refusals | `scholar syntax`; `scholar lint "QUERY" -p openalex` |
| #395 | `-t bears-on-claim` alone adds the mark to a stored discard that holds its criterion; `sessions retry` says once that it saved; records whose lookup by title took no work have their own part in the line on records decided without an abstract; classify looks up as many further records as it set apart | `sessions decide --discard -t bears-on-claim --paper-id ID`; `sessions show`; `llm classify` |

A query with `*` or `?` cannot be run on OpenAlex as scholar sends it
(#412, open): the search is recorded as failed with OpenAlex's reason.
Write the OpenAlex query without wildcards (it stems), and say in the
method that the strings differ.

## Delivered December 2026, later (PRs #563, #572; installed 2026-12-07)

| Issue | Now | Where it shows |
|---|---|---|
| #561 | a session stores what each label means; categories and two criteria have built-in meanings (placeholders); labels without a meaning are found | `scholar sessions labels S [define\|undefine] …`, `--from FILE`, `--undefined`, `-f json`; shell completion of `--tag` |
| #561 | the author decides papers in the terminal with the research context and the glossary; blind by default, the blind answer stored as a screening before the reveal | `scholar sessions decide S --doi X -i` (`--show-machine`, `--grep`, `--pdf`, `--by`) |
| #564 | a model reads one paper with tools (search, read, outline, label examples) to answer a question or to classify it; per-turn read budget; quotes checked against the full text | `scholar llm ask S --paper-id X "Q"`, `scholar llm classify S --tools --paper-id X`, keys `a`, `+`, `m` in `decide -i` |

## Delivered December 2026, latest (#562, #580–#583; main 7c5e520, installed 2026-12-09)

`scholar llm ask --help` lacking `--read-only` is the tell of an older
install.

| Issue | Now | Where it shows |
|---|---|---|
| #562 | the skill's batch validator moved into scholar (the script is retired): templated reasons (own id and title taken out), runs of near-identical rows, quote-miss classes (mixup, paraphrase, unsupported), labels against the session's glossary, a verdicts file answering its sheet in order; refused under `--strict` | `scholar sessions decide S --source agent --by NAME --verdicts-file F --sheet SHEET --dry-run --strict`; `sessions screen` likewise |
| #580 | `llm classify` reads each paper with tools by default; `--no-tools` is the abstract-only batch classifier (`--full-text`, `--grep` imply it); a model without tool support is refused | `scholar llm classify S [--no-tools]` |
| #581 | Anthropic prompt caching in tool conversations; the token counts give the cache's share (read, written) | model-call lines of `llm ask`, `llm classify`, `decide -i` |
| #582 | a question about a decided paper is told its stored decision (verdict, reason, the classifier's passages); a blind reader passes `--by NAME` (the hiding rule of `decide -i --by`) or `--without-decision` | `scholar llm ask S --paper-id X "Q" [--by NAME \| --without-decision]` |
| #583 | the model's tools `define_label` and `add_note`, saved in the session; label examples include machine-labelled papers, marked; the author accepts, rejects or dismisses them; `llm ask --read-only` writes nothing | `scholar sessions labels S [accept\|reject LABEL \| dismiss NOTE]`, `scholar llm ask … --read-only` |

## Delivered December 2026, mid-month (#764, #765, #768, #769, #773, #778; main fd597e3, installed 2026-12-16)

`scholar sessions export --help` lacking `--truncate-reasons` is the tell of an older install.

| Issue | Now | Where it shows |
|---|---|---|
| #773 | The hit-list table has five columns: Title, Year, Database, Reason, Themes (sv Skäl, Teman). **Reason** = a verdict, then the free-text reason given with the decision: the human's, else the agent's or model's (marked "Agent:"/"Model:") when its call is the verdict. **Cited** means only that the main prose cites the work, known from `--cited-from refs.bib`; without it a row reads *kept* or *discarded* with its category. A keep as adjacent or off-topic is kept but does not bear on the claim (left out of `--bearing-only`, and `decide` warns). **Themes** group papers: the row copy's tags plus those of copies a human decided alike; `--theme TAG=NAME` only names and orders them, never changing rows, order or counts. Reasons over 500 characters are printed whole with a warning; `--truncate-reasons` cuts them and says so in the caption | `scholar sessions export S -f table [--bearing-only] [--cited-from refs.bib] [--theme TAG=NAME] [--truncate-reasons]` |
| #778 | the research context can be edited in `$VISUAL`/`$EDITOR`; a change saved meanwhile by another process is not overwritten (the edit is kept in a file and the command to apply it is printed) | `scholar llm context S --edit` |
| #764 | a human's review of a model's call keeps the call and records the human's own screening beside it | `sessions decide`, `decide -i`, the review TUI; `sessions agreement` |
| #765, #768, #769 | the table's caption counts cited rows under their category; a blind `;` batch with nothing in sight is refused at once; a review screening keeps the reviewer's reason and the conversation of a question asked with the call shown | as named |

## Delivered December 2026, mid-month, later (#782; main 093b686, installed 2026-12-16)

| Issue | Now | Where it shows |
|---|---|---|
| #782 | Kept is the decision, whoever made it; the author's check is a separate property. Every keep reads *kept*, every discard *discarded*; a machine row adds "(model, 0.90)" or "(agent, confirmed, 0.85)". Kept rows sort supports → qualifies → no category, never moved by a check. The caption counts every keep ("301 kept (238 supporting … and 63 qualifying …)"), says how many decisions the machines made and the author confirmed or made, and gives each stored `llm sample` with its rate and 95 % interval (en and sv), or says none was checked. The list of tables always gets the short caption. Open: #783 (an acceptance threshold for the sample's rate), #786, #787 | `scholar sessions export S -f table` |

## Future ideas (not yet built)

When a new gap appears, offer to file it as a `gh issue`
on `dbosk/scholar` (per the `document-issues` convention) rather than building it
ad hoc:

```bash
gh issue create --repo dbosk/scholarcli --label enhancement \
  --title "<short title>" --body "<motivation + sketch>"
```


Gaps seen on 2026-11-13 (MFA review), filed 2026-11-15 as #135, #136
and #137: delivered, see "Delivered November 2026".

Gaps seen on 2026-12-01 (post-mortem of a search that missed five
bearing studies), filed the same day as #373 to #380: delivered, see
"Delivered December 2026". What their reviews left open:

| Issue | Gap | Work-around until then |
|---|---|---|
| #332 (closed) | an OpenAlex search stopped near 10,000 records without an "incomplete" mark (seen 2026-12-01: 9,914 of 39,288); now the keyless cut is announced and recorded incomplete, with the hint that `OPENALEX_API_KEY` pages past it (providers.nw, read 2026-12-21) | with a key, nothing; without one, complete by year splits, and mind that each split adds its own first places to the tier of `--top K` |
| #412 | a query with a wildcard is refused by OpenAlex (400) and recorded as failed | a second query without wildcards for OpenAlex; `scholar lint -p openalex` says which characters are at stake |
| #414 | a year filter is appended to a Web of Science query without parentheses, so a query written with field tags and OR at its top level (`TI=a OR TI=b`) may get the years on its last alternative only (read in the code, not tried live) | put such a query in parentheses yourself: `(TI=a OR TI=b)` |
| #415 | `scholar lint` gives the preprint-server providers (ssrn, biorxiv ...) none of OpenAlex's findings, though they send its search | lint the query with `-p openalex` as well |
| #410 | `pdf fetch --text` once stored a one-page translation as a paper's full text and said OK (reported, not reproduced) | check the page count and language of a fetched text before quoting from it |
| #417 | `llm classify --second-screen` does not save its abstract lookups before the model is asked | none needed: a failed run repeats the lookups |
| #521, #524 | `sessions grep` slow and memory-heavy on thousands of texts (#521; PR #529 made it 2.3x faster, 11 min and 4.7 GB for 10,467 texts), no unstemmed OpenAlex search without a wildcard and no `~N` (#524); split from #520, whose manual section "Refining a full-text search locally" shipped in PR #525; proximity shipped as `sessions grep --near` (#522), per-group counts as `--selectivity` (#523) | the cookbook's "Refine a full-text search locally" |

Not filed: storing in the session that `sessions check -s` was run and
with which questions (today only the report says so).

Gaps seen on 2026-12-21 (label kinds, themes and the analysis by theme;
`themes-and-synthesis.md`):

| Issue | Gap | Work-around until then |
|---|---|---|
| requested 2026-12-22 | no MCP server: agents cannot get the tools of `llm classify`/`llm ask` | `scripts/scholar_mcp.py` (`agents-with-tools.md`); prefer `scholar mcp` once it exists |
| requested 2026-12-22 | the models' `search_text` lacks what `sessions grep` has (`-E`, `--near`), though the engine is shared | `grep_text` of the same script |
| #865 | no headless command extracts one theme's papers (`sessions export --limit PATTERN` with the TUI's limit patterns) | `sessions export S -f csv`, keep the kept rows whose `tags` hold the theme (`themes-and-synthesis.md`, section 8); the user's own tools: the TUI's `~s kept ~Y ^THEME$` and `llm synthesize -t THEME` for prose |
| #872 | `llm classify --allow-new-tags` tells the model to add a new tag "only when none of them fits" whenever any tag is listed (categories, declared labels, tags on keeps), so the listed themes act as a closed list | an exploratory review prefers agent screeners briefed per aspect; after every classify run, count the coined themes and read a sample of keeps (`themes-and-synthesis.md`, section 5) |
| #823 | no command renames, merges or splits a label across a session as themes are revised | merge near-duplicate themes in the verdicts files before they are written; for those already in the session, record the merge as the variant's meaning (`themes-and-synthesis.md`, section 5) |
| #866 | `sessions decide --help` still states the pre-#793 category-fit rule ("a discard does not hold supports-claim") | trust `sessions check-rules --help` and `sessions labels`: a discard needs a declared exclusion label and may carry inclusion labels beside it |
