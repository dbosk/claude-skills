# Verification checklist

Use this before recording any reference. The question is never "is this paper
about the topic?" but **"does this specific passage entail this specific claim,
at its scope and strength?"** If you cannot answer yes with a verbatim quote,
the reference does not back the claim — find a better one.

## Table of contents

- [The applicability tests](#the-applicability-tests)
- [Strength words that must match](#strength-words-that-must-match)
- [Source-quality red flags](#source-quality-red-flags)
- [What "verified" requires](#what-verified-requires)
- [Machine summaries screen, never verify](#machine-summaries-screen-never-verify) (also machine screening decisions)
- [Choosing among supporting sources: compare evidence grades](#choosing-among-supporting-sources-compare-evidence-grades)
- [Reading `prov check --metadata` output](#reading-prov-check---metadata-output)

## The applicability tests

Run each test against the candidate source and its supporting quote:

1. **Scope match.** Does the source's population/domain/setting cover the claim?
   A result about *expert* programmers does not back a claim about *novices*; a
   lab study does not automatically back a field claim. Narrow the claim or find
   a source whose scope contains it. **Time and version are scope** when the
   claim is about something that is replaced (software, a model, a price, a
   law): note when the data were collected and with which version, and
   whether the authors tie the result to it. A result of the 2023 version
   backs "in 2023, with …", not a sentence in the present tense
   (`appendix-guide.md`, "A claim about something that changes").

2. **Strength match.** Does the evidence support the verb? *Correlated* is not
   *causes*; *can improve* is not *improves*; *in one trial* is not *robustly*.
   See the strength table below.

3. **Primary vs secondary.** Is this the source that actually established the
   finding, or is it citing someone else for it? Citing a survey or a textbook
   for a specific empirical result is a "citation of a citation" — chase it to
   the primary source and cite that, keeping the survey only for consensus
   claims.

4. **Direction and sign.** Confirm the quote supports the claim, not its
   opposite or a qualified version ("X helped, *but only when* Y"). Read enough
   surrounding text to catch a reversing clause.

5. **Currency.** Has the finding been superseded, replicated, or contested?
   Prefer the most recent authoritative statement; if the claim is contested,
   say so in the prose and cite both sides, or escalate to `deep-research`.
   For a source that carries a claim in the text, this is a search, not a
   recollection: its citing works by the same authors, its other citing
   works, the authors' own site (`appendix-guide.md`, "Follow each cited
   source forward"). `scholar verify` (test 6) does not find a repeat.

6. **Retraction / correction.** Check the source is not retracted or corrected
   in a way that affects the claim (publisher page, Retraction Watch, Crossref
   `update-to` metadata). For a whole session, `scholar verify "<session>"`
   runs tests 5–6 via Crossref and flags retracted/corrected/superseded papers.

7. **Venue credibility.** Is it a peer-reviewed venue or a reputable preprint
   with corroboration? Be wary of predatory journals and of preprints whose
   only support is themselves. A single un-replicated preprint backs "it has
   been proposed that…", not "it is established that…".

8. **Quote entailment.** Read the quote in isolation: does it, by itself, make
   the claim true? If it needs you to fill gaps, it is too weak — quote more, or
   pick a source that states the claim directly.

## Strength words that must match

| Claim says | Evidence must show | Not enough |
|------------|--------------------|------------|
| causes / improves | controlled/experimental effect, stated direction | correlation, association |
| always / in general | result across the claimed range or a general proof | one study, one dataset |
| is established / well known | survey, meta-analysis, or replicated consensus | a single primary paper |
| can / is possible | one credible demonstration | (this is the easy case) |
| reduces / increases by N | a measured effect size at that magnitude | qualitative "helps" |

When the evidence is weaker than the claim, **soften the prose** rather than
overstate the source.

## Source-quality red flags

- Venue you cannot identify, or one on known predatory lists.
- Citation count and venue wildly inconsistent with the claim's importance.
- The "finding" appears only in the abstract/intro, not the results.
- The paper attributes the claim to a reference (follow it).
- Numbers in the quote differ from the numbers in your claim.

## What "verified" requires

- **Minimum:** the abstract or the specific passage was actually read (via
  `scholar enrich`, `scholar pdf fetch --text`, or WebFetch of the
  source page; `scholar pdf open` only at the user's own terminal, since
  it launches a viewer).
  `scholar pdf quote "<url>" --claim "<claim>"` proposes candidate passages to
  read — it does not verify; you still read and confirm entailment.
- **For a precise quantitative or causal claim:** the relevant results section
  was read in full text, not just the abstract.
- **Never acceptable:** title-only, snippet-only, a machine summary (a
  provider's `tldr`), or "the model recalls this paper says…". Record in
  `VERIFIED` exactly what you read, as its first word (`full-text` or
  `abstract`), so the record is honest; `scripts/check_provenance.py` fails
  any other level, and an `abstract` level on a causal or quantitative claim
  (see `provenance-format.md`, "Validating").
- **Validate the `.bib`:** `scholar prov check refs.bib --quotes --metadata`,
  then `scripts/check_provenance.py refs.bib`. A QUOTE "not checked" (no
  cached full text) is not verified: fetch the text (`scholar pdf fetch
  --text`, `scholar pdf import`) and run again, or check it by hand. A DOI
  Crossref does not know leaves the metadata to be checked by hand.

## Machine summaries screen, never verify

A machine-written summary of a paper (a `tldr` field, a model's
digest) may help decide what to read. It is marked as a machine summary
wherever it appears in screening notes, and it is never quoted, never the
basis of a `VERIFIED` level and never evidence for or against a claim.
Observed in the MFA review (2026-11-18): one record with no author, no
year and no venue carried a summary that, taken as evidence, would have
contradicted a result of the review; nothing about the record could be
checked against the paper.

The same holds for a screening decision. A classifier's or an agent's
keep (`llm`, `agent` in the session) says a paper may bear on the claim;
it is not a reading of the paper, and scholar never shows it as *cited*
until the author confirms it. The reason the model stored (`llm_reason`)
screens like a `tldr`: it is never quoted and never evidence.

## Choosing among supporting sources: compare evidence grades

Before picking which supporting source to cite, line up **the whole
supports pile** by the kind of evidence each source offers (a refereed
controlled experiment, a field study, a survey, a vendor's demonstration or
white paper, an opinion) and cite the strongest for the point, not the one
found first. Re-run the comparison when a new source joins the pile.
Observed in the MFA review (2026-11-18): a refereed experiment sat uncited
in the supports pile for six days while the report cited a vendor's
demonstration for the same point.

## Reading `prov check --metadata` output

`scholar prov check refs.bib --metadata` compares title, author surnames and
year of each entry with a DOI against Crossref, so some of what it reports
is a defect in the *deposited* metadata, not in the entry. Recognise these
before rewriting anything:

- **"not checked: DOI … is not known to Crossref"** — there is no DataCite
  fallback. arXiv and Zenodo DOIs resolve through DataCite, whose records
  are sparse and shaped differently: check title, authors and year by hand
  (`api.datacite.org/dois/<doi>` or the arXiv page). Until then the
  metadata is not verified.
- **Name particles and compound surnames** split differently between Crossref
  and BibTeX ("de Moura", "van der Linden", double-barrelled names).
- **Letters without a decomposition** — accents are folded (é = e), but ø
  or æ is not: a deposit that writes "Orsted" for "Ørsted" differs.
- **An IEEE deposit year two years after the conference** — the deposit date,
  not the publication year.
- **Crossref short titles** with the subtitle dropped: reported as a note
  ("subtitle not in Crossref's record"), not an error. Any other title
  difference is an error: titles must be equal after folding case, accents
  and punctuation.

Everything else — a name that is not the author's, a year with no deposit
explanation, a title that is a different work — is a real defect and must be
fixed against the source itself.
