# Deck anatomy: files, drivers, preamble, abstract, appendices

Contents: [Files](#files) · [slides.tex](#slidestex) · [notes.tex](#notestex) ·
[preamble.tex](#preambletex) · [abstract.tex](#abstracttex) ·
[design.tex](#designtex-the-teachers-design-appendix) ·
[search-appendices.tex](#search-appendicestex-the-search-appendices) ·
[ltnotes.bib](#ltnotesbib)

## Files

One deck directory builds two PDFs from one source.

| File | Committed | Purpose |
|---|---|---|
| `contents.nw` | yes | the single source: prose, frames, chunks, `\ltnote`s |
| `contents.tex` | **no** | woven from `contents.nw`; never edit it |
| `examples/` | **no** | tangled from `contents.nw`; entirely generated |
| `slides.tex` | yes | beamer driver |
| `notes.tex` | yes | memoir + beamerarticle driver |
| `slides-body.tex`, `notes-body.tex` | yes | current template: the two documents, input by the drivers |
| `slides-sv.tex`, `notes-sv.tex` | yes | current template, bilingual deck: the Swedish edition's drivers |
| `preamble.tex` | yes | shared by both drivers |
| `abstract.tex` | yes | overview, learning objectives, prerequisites |
| `design.tex` | yes | the teacher's design appendix, input only with the `\ltnote`s |
| `search-appendices.tex` | yes | the appendices: method + one chapter per backed claim |
| `ltnotes.bib` | yes | sources, each with a provenance block |
| `literature-search/*.tex` | yes | generated hit-list tables, `\input` by the appendices |
| `figs/` | yes | figures the deck includes |
| `Makefile` | yes | see `build-and-gotchas.md` |
| `notes.pdf`, `slides.pdf` | **no** | symlinks into `ltxobj/` (`-sv` ones into `ltxobj-sv/`) |
| `latexmkrc` | **no** | tangled from the makefiles submodule's `tex.mk.nw` |
| `ltxobj/` | **no** | build directory, ignored repo-wide |

**Two layouts of the drivers.** A deck made from the current template
has thin drivers: `slides.tex` and `notes.tex` are four lines that choose
the edition (babel's main language and cleveref's languages) and input
`slides-body.tex` or `notes-body.tex`, which hold what the sections below
call `slides.tex` and `notes.tex`; a bilingual deck adds `slides-sv.tex`
and `notes-sv.tex` (`bilingual.md`). A deck made before has thick
drivers, `slides.tex` and `notes.tex` holding the whole document, and
keeps working as it is.

**File names are English in every deck**, whatever its language. A deck
made before 2026-11-27 calls the appendices `sokprotokoll.tex` and the
hit-list directory `litteratursokning/`; it keeps those names (renaming
means changing its `Makefile`, `notes.tex` or `notes-body.tex`, and every
`\input` of a hit list), and `scripts/build_deck.sh` reads both.

`.gitignore` must list the PDFs, `contents.tex`, `examples/`, `latexmkrc`
and PythonTeX's `*.pytxcode`, `pythontex-files-*`, and didactic's
`didactic_output_*.txt` and `didactic_pair_*.txt` (since didactic v2.18.1
these are written into the output directory, `ltxobj/`; older versions
wrote them beside the sources). Data files a deck *reads* (a directory of CSV files
under `examples/`, say) are tracked inputs and must be excluded from the
`examples/` ignore rule.

## slides.tex

(`slides-body.tex` in a deck from the current template.) After
`\input{preamble.tex}`:

```latex
\usepackage[minted]{noweb}
\noweboptions{breakcode,nomargintag,noxref}
```

Then neuter the chunk cross-referencing apparatus. Sub-page labels break
under beamer overlays, because `\pause` re-executes the frame body and the
labels come out multiply defined; the defines/uses lists are noise on a
slide.

```latex
\def\sublabel#1{}
\def\subpageref#1{}
\def\nwindexdefn#1#2#3{}
\def\nwindexuse#1#2#3{}
\def\nwidentdefs#1{}
\def\nwidentuses#1{}
\def\nwused#1{}
\def\nwnotused#1{}
\def\nwalsodefined#1{}
\def\nwusesondefline#1{}
\def\nwprevnextdefs#1#2{}
```

`\nwusesondefline` must go too: the "(used in ...)" tag resolves a
`\subpageref`, which is gutted above, so leaving it in produces undefined
references.

**Block titles in the document's language.** beamer names its
example/definition/theorem blocks through the `translator` package, which
takes its language from the class options, not from babel. didactic
(v2.17.1 or later) sets translator up for babel's Swedish itself, so the
titles follow babel's main language: Swedish in a Swedish deck or
edition, English in an English one. The slides document carries only the
house terms, **before** `\usetheme`:

```latex
\deftranslation[to=Swedish]{Example}{Exempel}
\deftranslation[to=Swedish]{Definition}{Definition}
\deftranslation[to=Swedish]{Theorem}{Sats}
\deftranslation[to=Swedish]{Lemma}{Lemma}
\deftranslation[to=Swedish]{Corollary}{Följdsats}
\deftranslation[to=Swedish]{Proof}{Bevis}
```

translator's own Swedish dictionary says Teorem and Korollarium, so the
`\deftranslation` lines keep Sats and Följdsats. Never the class option
`swedish`, which turns cleveref's names round. A deck made before this
template has `\uselanguage{Swedish}` and `\languagepath{Swedish}` above
the house terms (from when didactic did not set translator up); that keeps
a Swedish-only deck right, but would make an English edition Swedish, so
delete the two lines when making the deck bilingual. Add
`\deftranslation[to=Swedish]{Summary}{Sammanfattning}` if didactic's
`summary` block still shows "Summary" on the rendered slides.

didactic defines its theorem-style environments (`remark`, `idea`,
`question`, `exercise`, ...) as beamer blocks itself. Older decks map them
again with `\ProvideDocumentEnvironment` in `slides.tex`; since didactic
has defined them first, those blocks do nothing and may be deleted.

The bibliography frame stays commented out: the sources belong to the
notes, since the `\ltnote`s are instructor-facing and the search protocol
is an appendix of the notes.

## notes.tex

(`notes-body.tex` in a deck from the current template.) `memoir` with
`[a4paper,10pt,oneside,openright,oldfontcommands]`, then
`\input{preamble.tex}`, then `\usepackage[noamsthm,notheorems]{beamerarticle}`,
then:

```latex
\usepackage[minted]{noweb}
\noweboptions{breakcode}
\def\nwidentdefs#1{}
\def\nwidentuses#1{}
```

The notes keep the full noweb apparatus — margin sub-page tags,
`⟨chunk 2a⟩≡` headers, "used in" cross-references — because that is the
point of literate notes. Only the identifier index is hidden: it
recognises ASCII identifiers only and indexes every language with the same
machinery, so the lists come out inconsistent and read as errors
(dbosk/noweb#13).

Body order: `\maketitle`, the `abstract` environment wrapping
`\input{abstract.tex}`, `\clearpage`, `\tableofcontents*`, `\chapter{...}`,
`\input{contents.tex}`, then

```latex
\appendix
\crefalias{chapter}{appendix}
\ifbool{ltnote}{\input{design.tex}}{}
\input{search-appendices.tex}
\printbibliography
```

## preamble.tex

Requirements beyond the ordinary packages:

- `\usepackage{minted}` plain. **Never** `\usepackage[outputdir=...]{minted}`:
  minted v3 (TeX Live 2024+) errors on that option. noweb's `[minted]`
  option tolerates minted being loaded already.
- `\usepackage[makestderr]{pythontex}`, `\setpythontexoutputdir{.}`,
  `\setpythontexworkingdir{..}`. PythonTeX runs from `ltxobj` (the output
  directory), and `workingdir=..` moves it up to the deck directory so
  `examples/...` resolves.
- `\usepackage[marginparmargin=outer]{didactic}` followed immediately by:

  ```latex
  \extrafloats{200}
  \ifdefined\setsidecappos\setsidecappos{b}\fi
  ```

  didactic sets footnotes — and, under the verbose citation style, every
  `\autocite` — as margin notes, and LaTeX allocates `\marginpar` boxes
  from the same pool of eighteen boxes as floats. A citation-heavy chapter
  empties the pool and dies with "Too many unprocessed floats" pages after
  the cause. memoir places a side caption with `\rlap`, so it takes part in
  no collision avoidance and silently overprints an `\ltnote` at the same
  height; anchoring the caption at the bottom moves it below the notes.
  `\setsidecappos` is memoir's, so guard it with `\ifdefined` — beamer does
  not define it.
- cleveref's language comes from **its own** package options, not babel's,
  and its names from the last language among them. The current template
  loads `\usepackage{cleveref}` with no language and the driver passes it
  (`\PassOptionsToPackage{english,swedish}{cleveref}` for Swedish,
  `swedish,english,capitalise` for English); a deck made before has
  `\usepackage[swedish]{cleveref}` here, which stays right for it. Fix the
  names memoir and babel disagree about in an `\AtBeginDocument` hook
  registered after cleveref's own, so yours wins (in Swedish `appendix`
  → bilaga, `enumi` → rad, `footnote` → fotnot; in English `enumi` →
  Line); the template writes them as
  `\ensv{Appendix}{bilaga}` and so on, stamped, so they fit either
  edition (`bilingual.md`, "Reference names").
- The `lo` environment for learning objectives:

  ```latex
  \ProvideSemanticEnv{lo}{Learning Objective}
    [style=definition,numbered=yes]
    {LO}{LO}
    {Learning objective}{Learning objectives}
  ```

  plus `\ProvideTranslation` lines per language.
- `\usepackage{thmtools,thm-restate}` for the `restatable` objectives.
- `\DeclareUnicodeCharacter` mappings for Greek letters that appear in
  generated hit-list tables.

## abstract.tex

Three parts, marked with `\emph`, not `\section`, their headings in the
deck's language (the house style lists them: English *Overview*,
*Learning objectives*, *Prerequisites*; Swedish *Översikt*, *Lärandemål*,
*Förkunskaper*):

1. **Overview** — one paragraph: what question the deck opens with, what
   it takes the student through, where it stops.
2. **Learning objectives** — one `restatable` `lo` environment per
   objective, labelled `<Module>LO<Aspect>` so the notes can restate the
   objective where the prose meets it (`\ModuleLOFirst`). Objectives say
   what the student can do, in plain words, without restating the
   mechanism. Keep the course's own outcome codes in a LaTeX comment, not
   in the text.
3. **Prerequisites** — what the student should have met first, named by
   deck title, never by week or lecture number.

An optional **Reading** part points at supporting material.

## design.tex: the teacher's design appendix

The deck's design written down for whoever gives the lecture: the
analysis that the `variation-theory` skill's "Design before writing"
asks for, in the place a deck keeps it. It is written before the frames
and revised with them, and it is input only when the `\ltnote`s are
printed, since it analyses the deck the margin notes annotate; a
student edition (`\ltnoteoff`) drops both. The template's `design.tex`
has the shape:

1. `\chapter{How the lecture is designed}`, `\label{app:design}`, and a
   short opening: who the appendix is for, the theory the analysis
   follows (cited in the body, with `\autocite`), and what the two
   judgements below mean.
2. **One section per learning objective**, titled by it with a `\cref`
   to its `lo`, restating it (`\ModuleLOFirst*`), then one run-in
   `\paragraph` per critical aspect, its heading the aspect stated as
   what the student must discern. Not a `description` list: an aspect is
   a sentence, and a sentence-long `\item[...]` label is one unbreakable
   box that runs past the line (`latex-writing`, "Long labels"). Under
   each heading:
   - *Offered:* which activity varies the aspect (`\cref` to it), in
     which pattern, what varies and what stays invariant;
   - *Possible to learn:* yes, in part or hardly, and why. An aspect
     that is only told (a sentence, a definition, one case) is judged as
     such, with the reason it was accepted or the activity that would
     change the judgement.
3. A last section on the order of the sections and what to drop first
   when time runs short.

Here the variation analysis is body text, not `\ltnote`s: the teaching
design is the appendix's subject (`didactic-notes`, "Scope";
`variation-theory`, "Where the variation analysis goes"). The `\ltnote`
beside each activity in `contents.nw` names the same objective, aspect
and pattern at the point of use, and may `\cref` the appendix's
section. To point at one aspect, `\cref` its section: a label inside an
unnumbered `remark` prints `??` (`latex-writing`,
`references/cleveref-type-names.md`).

## search-appendices.tex: the search appendices

(`sokprotokoll.tex` in a deck made before 2026-11-27.) The section names
below are English; the house style of the deck's language gives them in
that language.

Appendix A is the method, written for the students: turn the claim into a
question, choose the right kind of source, search so you can be wrong, read
in full text and record how, draw the conclusion with its reservations.
It opens by listing the deck's claims that cannot be checked at the
keyboard, each `\cref`ed to the section that makes it.

Then **one chapter per backed claim**, in this shape:

1. Title = the question the chapter answers.
2. `\chapterprecis{...}` — a verbatim project sentence saying the author
   has not yet reviewed the results in full.
3. An opening paragraph: where the claim is made, what exactly is claimed
   (often two claims, establishment and origin), the question, and a road
   map of the sections.
4. `\section{Method}` — date, which databases answered and which refused,
   what the supporting and counter queries look for, then the query table
   (S-rows and M-rows, hits per database), then screening counts and how
   many sources were read in full text.
5. `\section{Results}` — what the sources say, supporting and qualifying
   alike, with quotes.
6. `\section{Discussion and limitations}`.
7. `\section{Conclusion}` — the **first sentence** answers the chapter's
   question.
8. `\section{Further work}` — what this search left undone and what the
   field would have to study for a surer answer.
9. `\section{Hits bearing on the claim}` with `\input` of the generated
   hit list from `literature-search/`.

A claim already backed in another deck is not searched again: cite the same
source, copy its provenance block, add `% FOUND-VIA (here): backed in
<deck>, Appendix <X>` (in the bibliography's language), and point at it
in prose. `\cref` cannot cross
documents, so the pointer names the other deck by title.

## ltnotes.bib

Every entry carries a provenance block (`CLAIM`, `FOUND-VIA`, `PICKED`,
`QUOTE`, `VERIFIED`, `COUNTER`, `DATE`). Load the `backing-claims` skill
before adding or reusing any entry; it owns the format, ships
`check_provenance.py`, and uses `scholar prov check --metadata` for the
entries' metadata.
