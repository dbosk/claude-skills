# Evidence behind "Screening in tiers" (`appendix-guide.md`)

A look at the literature of 2026-11-23 by one agent screener, with its own search run by the tier rule it examines. Keys refer to `screening-tiers.bib` beside this file (51 entries, each with CLAIM, FOUND-VIA, PICKED, QUOTE, VERIFIED, COUNTER; 30 read in full text, 21 from the abstract and flagged). The working files (sessions, exports, decisions, samples) are in the author's plans directory `campaign-2026-11d/lit-screening/work/`, not in this skill.

### Q1. Stopping a prioritised screen early

**Answer.** Established: a relevance-ordered screen can stop early and still hold a stated recall target only with a statistical stopping criterion, which saves little (about 17 % of the work on standard test collections) [Callaghan2020; the one method Repke2026 found safe is this criterion, and both evaluations in its favour involve its authors, while Kempny2026 tested no statistical rule]; the heuristics tools offer (N consecutive irrelevant records, a fixed share, an estimated prevalence) often miss their target, and every rule's performance depends on the dataset [Repke2026, Kempny2026, Campos2024, Koenig2024]. Contested: whether simulated savings carry over to live reviews [Callaghan2024, Hamel2020]. Unknown: whether studies missed at a stopping point change conclusions; nothing found measures it, and almost nothing outside health and education.

**Against.** Repke 2026 (Cochrane methods journal; 81 real review datasets, 15 methods): "almost all existing stopping methods either fail to reliably stop without missing relevant records or fail to utilize the full potential work-savings. Only one method reliably meets the set recall target, but stops conservatively." Kempny 2026 (five datasets, four in medicine and one in computer science; 35,000 simulated ASReview screenings): "None of the tested stop criteria could consistently identify all relevant studies across all datasets"; the share needed ranged 2.9-76.9 %. Callaghan 2020: the 50-consecutive-irrelevant rule missed its 95 % target in 39 % of runs. Koenig 2024 (psychology, abstract only): performance varied with prevalence. Slade 2026 (preprint, abstract only): no estimate surfaced all relevant records. Briscoe 2023 (health, Google Search, abstract only): relevant studies at ranks 215 and 227.

**For.** Callaghan 2020: "a reliable level of recall, while still providing work reductions of on average 17%". Campos 2024 (27 reviews in education and educational psychology): heuristics retrieved 95 % of relevant abstracts, but performance "depended on the learning algorithm used and the length and proportion of relevant papers". Hamel 2020 (10 health reviews): stopping at true recall 95 % cut screening by a median 47 % and the remaining 5 % held no included study, but the stop point was known in retrospect. Gates 2020 (17 health reviews): a tool in place of one reviewer missed a median 1 % (0-14 %) in systematic, 6 % (0-22 %) in rapid reviews. Boetje 2024 (SAFE) leaves stopping a dataset-specific trade-off.

**Reporting.** Callaghan 2024: PRISMA 2020 "only stipulates reporting the 'details of automation tools used in the process', without requiring a rationale for stopping decisions."

### Q2. Abbreviated search or screen against the full one, same reviews

**Answer.** Established (health, meta-epidemiology): fewer databases or rapid-review shortcuts usually leave pooled estimates identical or close, not always: identical in 34-79 % of 47 Cochrane meta-analyses, opposite or non-estimable in 6-13 % [Ewald2020]; on 2,512 reviews, PubMed-only moved the odds ratio by 20 % or more in 10 % [Marshall2019, abstract]. Single-reviewer screening misses more: 13 % vs 3 % for dual [Gartlehner2020, abstract; the screeners were 280 trained crowd participants on two topics]; median 5 % (0-58 %) over four evaluations [Waffenschmidt2019]. Contested: how much is lost outside focused clinical questions: one public-health case lost over half of the included studies [Affengruber2020, full text]; the reports from agri-food, epidemiology and software engineering are abstract-level. Unknown: the effect of a cap on result counts per database as such; nothing found tests it outside web search engines (Q3).

**For.** Ewald 2020: "Abbreviated literature searches often led to identical or very similar effect estimates ... Relevant deviations may occur." Hartling 2016 (129 Cochrane reviews, one group on psychosocial and learning problems): "very few cases of changes in statistical significance"; point estimates changed in a minority, mostly by less than 20 %. Halladay 2015 (50 reviews): PubMed-only changed one conclusion. van Enst 2014 (10 diagnostic reviews): MEDLINE-only left summary estimates unchanged. Wong 2017 (conference abstract; 3 HTA rapid reviews): 9 of 10 missed references had no or minimal impact.

**Against.** Marshall 2019 (2,512 reviews, simulated, abstract only): statistical significance changed in 6.5-38.6 % across shortcuts, no systematic bias. Affengruber 2020 (abbreviated search + single screening, three Cochrane reviews): conclusions held for two oncology topics; for public health the rapid reviews found 38-48 % of included studies: "For complex public health topics, sensitivity seems to be insufficient." Pham 2016 (3 agri-food reviews, abstract only): shortcuts affected 39 of 143 meta-analyses. Smela 2024 (abstract only): one rapid review missed 3 of 19 studies and changed four meta-analyses; another changed nothing. Corso 2026 (low back pain, abstract only): the three databases the Cochrane rapid-review guidance recommends missed up to 34.6 % of relevant studies. Barnish 2019 (epidemiology, conference abstract): rapid version found 56 % of eligible studies, the full one 89 %. Pena 2024 (software engineering, the one computing comparison, abstract only): the rapid review's search returned 78 % of the systematic review's papers; "Both secondary studies identified the same number of pieces of evidence (30), but the pieces of evidence are not the same." Waffenschmidt 2019: in 3 of 7 single screenings (one less experienced reviewer) the meta-analytic findings would have changed substantially. Stoll 2019 (abstract only): a second reviewer found 6.6-9.1 % more eligible studies at title-abstract stage.

### Q3. How many and which databases; is the first N of a ranked source enough?

**Answer.** Established (health): no single database suffices; three or four together reach about 95-98 % recall (Embase+MEDLINE+Web of Science+Google Scholar's first 200: 98.3 % over 58 reviews; 16 % of included references were in one database only) [Bramer2017]; more databases add little (ten extra: median recall 88.9 to 90.9 %) [Aagaard2016]. Coverage is not retrieval: Google Scholar indexes 97-100 % of included studies [Gehanno2013, Bramer2016], but "only 46.4 % of the included references were among the downloadable first 1000 references in GS" [Bramer2016], and it is "inappropriate as principal search system" [Gusenbauer2020, abstract]. Contested: how deep to read a ranked source: first 200-300 in environmental science [Haddaway2015]; relevant studies at ranks 215/227 in Google Search [Briscoe2023]. Unknown: the search recall of OpenAlex and Semantic Scholar: they cover 98.6 % and 98.3 % of one guideline's studies by identifier [Rajit2025, abstract], but nothing found tests their keyword or ranked retrieval, nor computing reviews' needs beyond two small studies.

**Outside health.** Education (3 reviews): "discipline-specific databases outperform international multidisciplinary sources, and a combination of discipline-specific international and national sources is most efficient" [Heck2024]. Social science: 5.7 % of 2,267 articles common to Scopus, WoS and EBSCO [Wanyama2021, abstract]. Software engineering: Scopus more useful than Google Scholar for citation searching [Ali2022, abstract]. An early test of relevance ranking for review results: "better than expected by chance", no fine discrimination [Sampson2006]. The health percentages should not be carried over to computing or education.

### Q4. Cheaper first passes with language models

**Answer.** On health datasets average sensitivity is high: pooled title-abstract sensitivity 0.92 over 18 studies [Xie2026, preprint read]; GPT-3.5 as a rule-out step 97.1 % sensitivity and 37.7 % specificity over 22,666 citations, about 65 % less human screening [Tran2024, preprint read]; several approaches exceed 95 % but "none consistently reach the 99% threshold required for replacing human screening" [Sandner2025, abstract]. Contested: sensitivity varies widely between reviews: 33-50 % on a review with 12 includes despite 97-98 % accuracy [Krag2024]; "none to moderate" after adjusting for chance [Khraisha2024]; in software engineering mean MCC 0.35-0.37 and "LLMs are not yet ready to replace humans in paper screening" [Huotala2026, preprint]; two identical runs differed on 29 eligible records, while the human workflows had similar recall, about 82 % [Figalova2026, preprint]. Small models: compact LLMs reached sensitivity up to 100 % with precision under 10 %, at $0.14-1.93 per review or free locally [Sciurti2025, abstract]. Title-only screening: 57.9 % vs 94.7 % sensitivity in one review [Teo2023]; both 100 % in another [Mateen2013, abstract]. Not verified: a small-model-first, large-model-on-the-uncertain-band cascade (two-stage and ensemble studies in the screen were read at abstract level only); nothing is claimed about cascades. The classifier was not used here (all screening was done before the permission arrived), so there is no classifier error rate from this setting.

### Reporting guidance when not everything is screened

- PRISMA 2020 [Page2021], item 8: how many reviewers screened each record and "details of automation tools"; flow diagram: records excluded by automation and by a human; item 7: "any filters and limits used".
- PRISMA-S [Rethlefsen2021], item 9: "Specify that no limits were used, or describe any limits or restrictions applied to a search ... and provide justification"; item 15: total records per database; p.180, on web sources: "If review teams choose to review a limited set of results, it should be noted in the text, along with the rationale."
- Cochrane rapid-review guidance [Garritty2024]: at least two databases (rec. 5); dual screening of a proportion (e.g. 20 %), then single screening if agreement is high (kappa >= 0.8), the 20 % "not evidence based"; single screening alone not recommended for Cochrane rapid reviews.
- Rapid-review reporting [Stevens2024]: "Explicitly describe why the product is an RR, noting the specific steps of conduct or methods that characterise the distinction from an SR."
- No guideline asks for a rationale for a stopping decision [Callaghan2024].

### What this implies for "search without a limit; screen in tiers; say what was not screened"

Supported: searching every source without a limit and reporting per-source totals (PRISMA-S item 15, PRISMA flow diagram); screening a stated part, provided the report says what was screened, why, and how much was not (PRISMA-S item 9, rapid-review guidance); expecting conclusions usually to hold for focused questions (Q2), which matches the user's two cases.

Not supported: treating a fixed rank cut as a stopping rule (heuristics miss recall targets, Q1; ranked sources hold relevant records deep: Bramer2016, Briscoe2023, and the user's own OpenAlex rank 512); "none found" or completeness claims about the unscreened tier; carrying the health numbers over to computing or education (Heck2024: discipline databases such as ERIC matter there, and none is among the user's providers); a single machine or agent screener without a check (single screening misses 3-13 % or more; model sensitivity varies by review).

A defensible version, from the sources: report each tier's definition and size per source; for any recall claim, draw a random sample of the unscreened tier (the logic of Callaghan2020's criterion, which samples "from the remaining unseen documents") and report the estimate; say that losses differ by topic: in one public-health case the rapid reviews found under half of the included studies (Affengruber2020, full text), and abstract-level reports from other fields found further losses (Pham2016, Pena2024).

### Findings about the method itself (from this search)

**Tier components** (records screened; bearing = supports or qualifies; rate):

- Q1: (a) top-100 OpenAlex-TA + arXiv 401, 49 bearing (12.2 %); (b) >=3 providers, beyond (a): 49, 2 bearing (4 %); (c) check by meaning, in sessions: 38, 22 bearing (57.9 %); (d) known +1.
- Q2: (a) 675, 36 bearing (5.3 %); (c) 17, 10 bearing (58.8 %); (d) +1; (b) at >=5 providers: 1 record (off topic). (b) at >=3 would have added 695: seeded sample of 60 (`random.Random(20261123).sample` over sorted paper ids): 0 bearing, 1 adjacent.
- Q3: (a) 996, 54 bearing (5.4 %); (c) 21, 10 bearing (47.6 %); (b) at >=5: 17 (all IEEE-indexed topical reviews, none bearing); (b) at >=3 would have added 12,639: seeded sample of 60: 0 bearing, 1 adjacent.
- Q4: (a) 645 decided, 98 bearing (15.2 %); (c) 45, 33 bearing (73.3 %); (b) at >=5: 12, 2 bearing.

So "returned by three or more databases" was worth almost nothing where six providers index the field well (0 of 120 sampled; 2 of 49 in Q1), while the check by meaning's hits were 5 to 11 times as dense in bearing works as the top-100 tier. Tier-2 sizes by number of providers (records not in tier 1): Q2 1: 2,257, 2: 492, 3: 293, 4: 401, 5: 1; Q3 1: 33,487, 2: 14,221, 3: 7,549, 4: 5,073, 5: 17; Q4 1: 1,355, 2: 262, 3: 120, 4: 177, 5: 12.

**The 100 cap.** OpenAlex lists with more than 100 results: Q1 3 of 9, Q2 7 of 8, Q3 9 of 10, Q4 7 of 8 (26 of 35).

**Check by meaning.** Q1: 29 of its 50 works were in no session. Repair q1f (tool-evaluation wording: sensitivity, missed, workload; 148/113/123/86/8/7 hits) and q1g (prioritisation, filtering, ranking, work savings; 224/127/91/117/5/3) brought back 17 of the 29, including the tool evaluations later rated bearing (e.g. Gates2020); 12 stayed outside (grey or 2026 items, one stopping preprint). Q2: 36 missing; repair q2e (shortcuts, meta-epidemiological, second reviewer; 220/321/165/79/0/1) returned three of the key comparisons (Marshall2019, Pham2016, Stoll2019); 33 stayed outside, mostly generic texts on systematic reviews. Q3: 29 missing; repair q3g returned Wanyama2021; 26 stay outside (bibliometric coverage comparisons). Q4: 4 missing, not repaired; Mateen2013 (titles-first screening) was in no Q4 session, a gap of q4b's wording.

### Method

Date 2026-11-23. Provider check (the agent's own run, credentials loaded): openalex ok; scopus ok (COMPLETE view); wos ok; ieee ok; s2 ok with key but rate-limited (429) through the day; arxiv answered all searches (429 at check time only); openalex-semantic ok; dblp down (anti-bot HTML, HTTP 202, not searched). The predecessor's check showed wos and s2 "key rejected" because it ran without the credentials file. PubMed is not a provider; OpenAlex, Scopus and WoS index the health methods journals. Every query ran with -l 0 on openalex (--in title-abstract), s2 (bulk), scopus (TITLE-ABS-KEY), wos (TS=), ieee and arxiv, same keywords. 35 queries, verbatim in queries.tsv (20, predecessor) and queries-added.tsv (15). Changes to the predecessor's set: s2 added to all; per question a second support wording and a counter query reusing every concept term (q1e, q1y, q2d, q2z, q3e, q3f, q3y, q4e, q4y, q4z); repair queries after the check by meaning or a missing known study (q1f, q1g, q2e, q3g, q3h). Known studies (named before searching by the predecessor, by citation chaining from two reviews' reference lists via OpenAlex): all came back except Hartling 2016 (found only by Q2's queries; cited in Q3 too) and Stevinson 2004 (no query; not cited).

Tiers: tier 0 = everything; tier 1 = (a) OpenAlex-TA and arXiv top 100 per query, run again with -l 100 into a -top session, (c) the check by meaning (openalex-semantic, 50 per question, after repairs), (d) known studies; (b) ">=3 providers" was screened in Q1 only; for Q2-Q4 (b) was taken at >=5 providers and a seeded sample of 60 drawn from the >=3 group (Q2, Q3). The budget messages crossed: Q2-Q4 were first screened under (a)+(c)+(d), and the >=5-provider records and samples were added afterwards.

Screening: by an agent from titles, and abstracts for anything about methods; no classifier (the permission arrived after screening). Decisions with `scholar sessions decide --source agent --reasons-file --by screenlit`, one reason per record, categories as briefed, exclusion tags not-screening-method / no-abstract / not-a-study and adjacent tags per question. Full texts fetched through the KTH tunnel (fetch_pdf.py, or curl for Springer, Europe PMC full-text XML, one repository copy); bot checks were stopping points.

### Query x provider x hits (openalex/s2/scopus/wos/ieee/arxiv; failed or incomplete as `sessions show` reports)

- Q1: q1a 71/38/35/25/2/6; q1b 35/33/20/15/1/3; q1c 58/45/47/26/6/4; q1d 36/34/26/20/3/1; q1e 193/105/116/73/37/11; q1f 148/113/123/86/8/7; q1g 224/127/91/117/5/3; q1x 29/10/7/9/0/0; q1y 14/8/4/6/0/0.
- Q2: q2a 907/538/479/509/11/6; q2b 332/222/211/331/0/0; q2c 322/191/113/66/1/0; q2d 469/336/274/180/3/0; q2e 220/321/165/79/0/1; q2x 619/510/275/343/2/0; q2y 197/132/80/73/4/4; q2z 42/22/21/16/0/0.
- Q3: q3a 6237/999 incomplete (429)/4266/3574/50/11; q3b 581/227/118/103/6/0; q3c 204/104/101/57/0/0; q3d 43/59/43/19/0/0; q3e 3973/2971/1721/1084/149/51; q3f 477/116/97/59/0/0; q3g 9978/7996 incomplete (429)/4991 incomplete (Scopus HTTP 400 past 5,000)/14448/172/34; q3h 6825/999 incomplete (429)/3867/4519/21/2; q3x 8296/9956 incomplete (429)/4924/6178/107/71; q3y 1001/1279/391/374/9/4.
- Q4: q4a 262/218/197/94/13/24; q4b 247/202/164/103/6/0; q4c 169/77/88/43/9/16; q4d 801/397/662/251/69/150; q4e 581/304/210/174/21/47; q4x 196/136/116/85/14/19; q4y 195/123/84/89/9/9; q4z 51/44/28/20/1/0.

Zeros on arxiv and ieee: both providers answered other queries in the same syntax, so the zeros are answers, not failures.

### Tier counts

| Question | Returned | Distinct | Tier 1 screened | Extra screened | Bearing (supports + qualifies) | Cited: read in full + abstract only | Unscreened tier 2 |
|---|---|---|---|---|---|---|---|
| Q1 | 2,264 | 931 | 454 | - | 23 + 30 | 8 + 3 | 477 |
| Q2 | 8,627 | 4,123 | 679 | 60 sample (incl. the one >=5-provider record) | 12 + 26 | 4 + 11 | 3,384 |
| Q3 | 113,942 | 61,348 | 1,003 | 17 (>=5) + 60 sample | 22 + 36 | 7 + 4 (+ Hartling) | 60,268 |
| Q4 | 6,818 | 2,574 | 652 | 12 (>=5) | 63 + 44 | 7 + 3 | 1,910 |

### Limitations

One screener (an agent), no human check, no sample reviewed by the user; clear off-topic rows judged from titles. Tier 1 exceeded the budgets in Q3 (1,003 against 900). Four Q3 Semantic Scholar cells are incomplete (429s) and one Scopus cell stopped at 5,000. The SOCKS tunnel died mid-run (the machine apparently slept, 09:45 to 12:17); it was reopened with the skill's ssh command, and the failed cells were redone. Two concurrent scholar processes on the 30,000+ record Q3 session hit the 10 s lock timeout and one overwrote the other's search records; those cells were redone one at a time before any Q3 decision (5 arXiv-only tier-1 records are decided in the -top session). Many full texts (Elsevier J Clin Epidemiol, Wiley Res Synth Methods) were behind bot checks or 403s; those claims rest on abstracts and are flagged as corroboration in the .bib. Several Q4 sources are preprints. The evidence is mostly health; computing has two or three studies per question, education two.

### Works wanted but not obtained (most load-bearing first; full list in not-obtained.tsv)

Marshall2019, Gartlehner2020, Rajit2025, Corso2026 (all J Clin Epidemiol, Cloudflare); Gusenbauer2020, Koenig2024, Pham2016, Stoll2019, Briscoe2023 (Wiley, 403); published versions of Xie2026 and Tran2024 (preprints read); Pena2024, Halladay2015, van Enst2014, Smela2024, Sandner2025, Wanyama2021, Sciurti2025.

### For the record

In this directory: screenlit.bib (51 entries); check_provenance.txt (quotes checked against the texts read); check_metadata.txt (two arXiv DataCite DOIs not in Crossref, benign); not-obtained.tsv; queries.tsv and queries-added.tsv; providers-check-2.txt; matrix-q*.md; exports/screenlit-q{1..4}{,-top}.csv; sheet-q*.tsv (tier-1 sheets), sheet-q2x/q3x.tsv and sample60-q*.txt (samples), dec_q*.py and decisions/*.tsv (every verdict with its reason); checks/ and check-q*.gaps.tsv (checks by meaning); fulltext/, plain/, abstracts/ (what was read); logs/. Sessions screenlit-q1..q4 and their -top sessions are in the private data directory `../data`.

### Addendum: seeded samples of the unscreened tier (sent by the agent after the report)

Method: for each question q = 1..4, unscreened tier 2 = distinct records of the full session still pending and not decided in the -top session (Q1 477, Q2 3,384, Q3 60,273, Q4 1,911). Draw: `random.Random(20261123 + q).sample(sorted(ids), 60)`. Screened by the agent as tier 1 was; decisions in the full sessions. Files: tier2-sample-q1..q4.tsv (id, providers, number of providers, best place in an OpenAlex-TA or arXiv answer and in which query). Best places come from re-running every query's OpenAlex-TA and arXiv answer without a limit and without a session (cache hits); 10 arXiv answers hit 429 in that re-run, so arXiv places are incomplete.

Bearing (supports + qualifies), sample against tier 1:

| Question | Tier-2 sample | Tier 1 |
|---|---|---|
| Q1 | 3 of 60 (5 %) | 53 of 454 (11.7 %) |
| Q2 | 0 of 60 | 38 of 679 (5.6 %) |
| Q3 | 0 of 60 | 58 of 1,003 (5.8 %) |
| Q4 | 0 of 60 | 105 of 652 (16.1 %) |
| Total | 3 of 240 (a count, not a share: see below) | 254 of 2,788 (9.1 %) |

The four samples are equal in size but were drawn from rests of 477, 3,384, 60,268 and 1,910 records, so the pooled 240 estimate no share of the unscreened records and get no interval (found in review, 2026-11-23; the per-question intervals are 1.4 to 13.7 % for 3 of 60 and 0 to 6.0 % for 0 of 60).

By number of providers (counts in the pooled samples, for the same reason no rates): 1 provider: 2 of 172 bearing; 2: 1 of 37; 3: 0 of 15; 4 or more: 0 of 16.

The three bearing records (all Q1, health methods, abstracts only; not added to the .bib):
1. "Natural language processing was effective in assisting rapid title and abstract screening when updating systematic reviews" (J Clin Epidemiol 2021). WoS only, with a malformed DOI. Supports: the classifier lost 8 of 180 eligible citations (4 %), none finally included.
2. "Can machine learning help accelerate article screening for systematic reviews? Yes, when article separability in embedding space is high" (Res Synth Methods 2025, 10.1017/rsm.2024.16; reviews in education). Scopus only in Q1. Qualifies: work saved at 95 % recall varied from 1.2 % to 75.6 % across datasets. OpenAlex returned it at place 254 for Q4's query q4e, but for no Q1 query.
3. "Sensitivity and specificity of alternative screening methods for systematic reviews using text mining tools" (J Clin Epidemiol 2023). WoS and Scopus. Supports: three text-mining tools found all relevant studies; dual screening was more sensitive than single.

No tier-1 rule would have caught any of them: none is in an OpenAlex-TA or arXiv answer for Q1, none has three or more providers, none is among the check by meaning's 50. No sentence of the report changes: they corroborate it.
