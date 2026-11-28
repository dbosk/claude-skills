---
name: didactic-decks
description: >-
  Build and revise lecture decks: slides.pdf (beamer) and notes.pdf (memoir +
  beamerarticle) from one literate contents.nw (didactic, PythonTeX,
  noweb/minted). A new or converted deck starts from its learning objectives
  and their variation-theory design (design.tex), written before any frame.
  Use proactively when (1) creating, converting or revising a directory of
  contents.nw, slides.tex and notes.tex, (2) such a build fails or the PDFs
  disagree (wrong transcripts, literal MINTED, blank ToC frames, "Float(s)
  lost", stuck latexmk, stray margin notes), (3) running the pre-review
  checks, (4) the user mentions deck, lecture notes, ltnote, runpython,
  beamerarticle or sidecaption, (5) writing or reviewing a deck in any
  language, or a bilingual one (house styles, onlyin, \ensv, stamps), (6)
  briefing agents that convert or sweep decks, (7) binding decks into a book.
  Pair with literate-programming, didactic-notes, variation-theory,
  try-first-tell-later, backing-claims; course facts stay in the project's
  CLAUDE.md.
---

# Didactic decks: one source, two PDFs

A deck directory builds two documents from one literate source:

- `slides.pdf` — beamer, for the lecture;
- `notes.pdf` — memoir + beamerarticle: full lecture notes with the
  slides' content woven into flowing prose, instructor notes in the
  margin, and appendices backing the deck's claims.

Both `\input` the same `contents.tex`, which is **woven** from
`contents.nw`. The example programs are **tangled** from the same file into
`examples/`, so the program on a slide, the program in the notes and the
program that actually ran to produce the printed output are one text.

## When to use this skill

Load it before touching a directory that holds `contents.nw` together with
`slides.tex` and `notes.tex`, and whenever:

- starting a new deck, or converting an old `contents.tex` deck to the
  literate pattern;
- a build fails, hangs, or the two PDFs disagree;
- running the checks before a deck is reviewed;
- writing a brief for agents that convert or sweep decks.

Load it **with**, not instead of, the skills that own the neighbouring
concerns. This skill owns the composition, the build and the checks.

## Where the general rules live

A rule that would hold in another repository lives in a skill; a rule that
is a fact about one course lives in that project's `CLAUDE.md`. A rule in
two places is a defect.

| Subject | Where |
|---|---|
| Toolchain, build, checks, deck anatomy | this skill |
| Wording rules for every language | `references/wording.md` (this skill) |
| Swedish house style for decks | `references/house-style-sv.md` (this skill) |
| English house style for decks | `references/house-style-en.md` (this skill) |
| Bilingual decks: editions, block pairs, stamps | `references/bilingual.md` (this skill) |
| Editing `.nw` files, chunk discipline, tangling | `literate-programming` |
| LaTeX markup, cleveref, csquotes, dual beamer/article | `latex-writing` |
| Instructor notes: what belongs in an `\ltnote` | `didactic-notes` |
| Design before writing (objectives, critical aspects, variation, what can be learned); contrast, generalisation, fusion | `variation-theory` |
| Try-first questions, exercise design | `try-first-tell-later` |
| Citations, provenance blocks, the claim audit | `backing-claims` |
| Review rounds on the tablet | `remarkable`, section "Transcribing a review round" |
| Agent briefs, parallel worktrees, resuming | `worktree-subagents`, sections "Reader and fix agents from a brief on disk" and "Session limits, resume and unreachable agents" |
| Course data: deck titles, example names, claim ledger | the project's `CLAUDE.md` |

## Reference files

Read the one you need; do not read them all.

| File | Read it for |
|---|---|
| `references/deck-anatomy.md` | which files exist, driver wiring, preamble requirements, `abstract.tex`, the appendices |
| `references/build-and-gotchas.md` | Makefile wiring, the convergence loop, every build symptom and its fix |
| `references/chunk-authoring.md` | chunks in frames, recaps, mode splits, `\cref` traps, citations |
| `references/runpython-and-output.md` | `\runpython` options, verifying transcripts |
| `references/floats-and-margins.md` | float placement, captions, the side-caption decision, no manual page breaks |
| `references/review-checklist.md` | the checks with their exact commands and thresholds |
| `references/wording.md` | wording rules that hold in every language: load with either house style |
| `references/house-style-sv.md` | Swedish wording rules (load only for a Swedish deck, or the Swedish blocks of a bilingual one) |
| `references/house-style-en.md` | English wording rules: every English deck, and the English blocks of a bilingual one |
| `references/bilingual.md` | a bilingual deck: the four edition drivers and two output directories, writing `onlyin` pairs and `\ensv` (didactic v2.18), migrating a v2.17 source, the `.nw` rules, stamping with `didactic-sync.py`, reference names, the script's limits |
| `references/book-binding.md` | binding a set of decks into one book: layout, the `\deck` macro, paths, unique names, Makefile, adding a deck |

Quick ways in: `grep -n 'MINTED\|pytxcode\|_minted\|fdb_latexmk\|Mentipy' references/build-and-gotchas.md`
for a build symptom; `grep -n 'sidecaption\|extrafloats\|Float(s) lost' references/*.md`
for a margin or float problem.

## Anatomy of a deck

| File | Committed | Purpose |
|---|---|---|
| `contents.nw` | yes | the single source: prose, frames, chunks, `\ltnote`s |
| `contents.tex` | **no** | woven from `contents.nw` |
| `examples/` | **no** | tangled from `contents.nw` |
| `slides.tex` | yes | beamer driver |
| `notes.tex` | yes | memoir + beamerarticle driver |
| `slides-body.tex`, `notes-body.tex` | yes | in a deck from the current template: the documents, which the drivers above (four lines each, choosing the edition) input |
| `slides-sv.tex`, `notes-sv.tex` | yes | a bilingual deck's Swedish edition drivers (`references/bilingual.md`) |
| `preamble.tex` | yes | shared by both drivers |
| `abstract.tex` | yes | overview, learning objectives, prerequisites |
| `design.tex` | yes | the teacher's design appendix: per objective, its critical aspects, what the deck offers for each and whether it can be learned (a deck made before 2026-11-27 may have none) |
| `search-appendices.tex` | yes | method appendix plus one chapter per backed claim (`sokprotokoll.tex` in a deck made before 2026-11-27) |
| `ltnotes.bib` | yes | sources, each with a provenance block |
| `literature-search/*.tex` | yes | generated hit-list tables, `\input` by the appendices (`litteratursokning/` in a deck made before 2026-11-27) |
| `Makefile`, `.gitignore`, `figs/` | yes | |
| `notes.pdf`, `slides.pdf`, `latexmkrc`, `ltxobj/` (and `-sv`) | **no** | build outputs |

**Never edit `contents.tex` or anything under `examples/`.** They are
regenerated on every build; an edit there is lost and misleads the next
reader. Data files a deck *reads* are tracked inputs and must be excluded
from the `examples/` ignore rule.

The two drivers are not interchangeable boilerplate (in a deck from the
current template, read `slides-body.tex` and `notes-body.tex` for them).
`slides.tex` guts the noweb cross-referencing apparatus, because beamer
overlays re-execute frame bodies and would define the sub-page labels
twice; `notes.tex` keeps that apparatus and hides only the identifier
index. `preamble.tex` must
carry `\extrafloats{200}` and `\ifdefined\setsidecappos\setsidecappos{b}\fi`
right after loading didactic, and must load minted **without**
`[outputdir=...]`. Details in `references/deck-anatomy.md`.

## Starting or converting a deck

**Design before any frame.** Before the first frame, exercise or
example, and without being asked, do the design that the
`variation-theory` skill states under "Design before writing"; a
converted or revised deck gets it for what it already has, before its
frames are touched. This skill says only where a deck writes it down:
the learning objectives in `abstract.tex`, everything else in the
teacher's design appendix `design.tex` (its shape:
`references/deck-anatomy.md`, "design.tex"), and the per-activity
`\ltnote`s in `contents.nw`.

Copy the template and replace its placeholders:

```bash
cp -r ~/.claude/skills/didactic-decks/assets/deck-template <module>/slides
```

`assets/deck-template/README.md` lists the placeholders (`TITLE`,
`AUTHOR`, `INSTITUTE`, the module name in the learning-objective labels,
the makefiles path) and the placeholder files it carries so that it
builds as it is (`ltnotes.bib`, `figs/example.png`, `design.tex`,
`literature-search/claim-full.tex`). Lines marked `% PROJECT:` are
language- or project-specific.

**The deck's language is chosen, not inherited.** The template's
headings, captions, example payload and file names are English; a deck
in English keeps them, a deck in another language translates the
`% PROJECT:` lines from that language's house style
(`references/house-style-sv.md` has the Swedish ones) and deletes the
edition drivers it does not need (the template README, "Two layouts").
File names stay English whatever the language. The deck's prose,
`\ltnote`s, chunk names and example data are written in the deck's
language from the first line (a bilingual deck: `references/bilingual.md`):
never carry another deck's language over by copying from it.

When converting an existing deck, keep the old `contents.tex` only as a
reading copy until `contents.nw` reproduces it, then delete it and add it
to `.gitignore`. Every `\inputminted[firstline=...,lastline=...]` becomes a
chunk named after the file it tangles to, placed at its point of
presentation.

### Definition of done

1. `abstract.tex` with the overview, the learning objectives as
   `restatable` `lo` environments labelled `<Module>LO<Aspect>` and
   restated where the notes meet them, and the prerequisites, written
   before the frames.
2. `design.tex`, written before the frames and revised to match them:
   one section per objective, one `\paragraph` per critical aspect
   saying what the deck offers for it and whether a student can learn it
   from that (`references/deck-anatomy.md`, "design.tex"). It is input
   only when the `\ltnote`s are printed (`\ifbool{ltnote}` in
   `notes-body.tex`).
3. `contents.nw` with prose lecture notes between the frames, try-first
   questions before explanations, and one `example` or `exercise`
   environment per case, each activity following from `design.tex`.
4. An `\ltnote` for every activity and design choice: which objective
   and critical aspect, the pattern (what varies and what stays
   invariant), which misconception the activity targets.
   `\parencite` appears only inside `\ltnote`s.
   A claim on a slide carries its source on the slide: `\autocite`
   inside the frame prints the reference at the slide's foot and in the
   notes' margin (rule below).
5. `ltnotes.bib` where every entry carries a provenance block, checked
   with the `backing-claims` scripts.
6. A **claim audit** before the appendices are called done: every
   imperative in the deck asserts a benefit, and that benefit is an
   empirical claim to back two-sidedly. An appendix sentence saying the
   deck makes no claims that needed a search is itself a claim, and is
   tested the same way.
7. `search-appendices.tex`: the method appendix, then one chapter per backed
   claim, each opening with the project's `\chapterprecis` sentence, its
   title the question it answers, and its conclusion answering that
   question in its first sentence.
8. A claim already backed in another deck is not searched again: cite the
   same source with the provenance block copied plus a `FOUND-VIA (here)`
   line, and point at the other deck's appendix in prose, saying what that
   appendix answers.
9. All the checks below passing, and every page read.

## Authoring rules

Each line points at the reference that explains it.

- A chunk replaces every `\inputminted` line range, is named after the file
  it tangles to, and sits at its point of presentation. `chunk-authoring.md`
- Frames holding a chunk or any minted output are `[fragile]`. `chunk-authoring.md`
- A class file's tests are named test functions in `<<test functions
  for X>>`, called from `tests()` via `<<run tests for X>>` (named in
  the deck's language: `<<testfunktioner för X>>` and `<<kör tester för
  X>>` in a Swedish deck); the output
  beside a test comes from running just that function. `runpython-and-output.md`
- Avoid `\frametitle`: a frame is titled by its block (`example`,
  `exercise`, `solution`, `definition`, `block`, …) with the title as the
  block's argument. `chunk-authoring.md`
- **Never** open a theorem-style environment with a chunk or a minted
  block: put a lead-in sentence first. `chunk-authoring.md`
- Recaps re-display the tangled file with `\inputminted{python}{examples/foo.py}`,
  the whole file, never a second chunk definition. `chunk-authoring.md`
- Python chunks are black-clean and every source line is at most 79
  characters. `chunk-authoring.md`
- Block and frame titles use `\texttt`, never `\mintinline`; an
  overflowing headline gets `\section[short]{long}`. `chunk-authoring.md`
- Notes-only structure goes in `\mode<article>{...}`, slide-only tweaks in
  `\mode<presentation>{...}`; verbatim does not survive the latter. `chunk-authoring.md`
- Overlay staging that hides an answer collapses in the notes: stage
  structurally instead. `chunk-authoring.md`
- `\cref` to an unnumbered didactic environment prints `??`, and to an
  `example` prints "sats" on slides: wrap it in `\only<article>{...}`. `chunk-authoring.md`
- An `example` shows its own output, as a terminal run with the command
  line first; an `exercise` keeps its answer separate. `runpython-and-output.md`
- Never combine `\pause` with PythonTeX content (`\runpython`, `pycode`, a
  Mentipy question) in one frame; after any change to such content, rebuild
  clean. `runpython-and-output.md`, `build-and-gotchas.md`
- Exercises as live Mentipy polls (QR on the slide, plain in the notes):
  load the `mentipy` skill (venv, placement, notes layout, checks in its
  `references/beamer-decks.md`).
- Floats sit right after the paragraph that references them, never on a
  float page, and their captions explain enough to stand alone; a figure
  that depicts code sits beside that code, on the slide and in the notes. `floats-and-margins.md`
- An open exercise (no single right answer) gets its model solution in
  the notes only; the slides go through the class's answers. `chunk-authoring.md`
- Side captions only when the margin is free **and** the caption is not
  taller than the float; otherwise a normal caption with the same text. `floats-and-margins.md`
- `\textcite` and `\autocite` never go inside a float. `floats-and-margins.md`
- A source cited inside a frame is cited with `\autocite`, as in the
  prose: the slide prints the whole reference the first time and the
  short form later, like the notes' margin. No author-and-year macro
  for slides. **Overlays are the exception**: a frame stepped through
  cites again on every step, so a first citation turns from full to
  short on the same slide; there use `\footfullcite`, mark after the
  full stop. A frame that overflows with references is split, not
  stripped of sources. `didactic-notes`, `references/footnotes-and-citations.md`
- Never scale a figure that holds text (`\resizebox`, `\scalebox`,
  `width=` on TikZ): its text is set at the size around it; tighten or
  move a figure that does not fit. `floats-and-margins.md`
- The notes' table of contents lists every chapter, appendices included,
  with its sections: memoir's default depth. Never change `tocdepth` to
  save a page; a table of contents that spills onto a short page is not a
  mostly blank page to fix (author, 2026-09-23: "List all chapters with
  sections, everywhere, the standard way").
- A literate solution unfolds top-down: the file's layout with
  per-program buckets first, then the main program sketched as
  pseudocode, helpers appended to the bucket when the discussion needs
  them; single blank lines group chunk references, black spaces the
  tangled file. `chunk-authoring.md`
- No manual page breaks for layout: no `\needspace`, `\pagebreak`,
  `\newpage`, `\enlargethispage`, `\nopagebreak`, `\goodbreak`,
  `\filbreak` or `\clearpage` in `contents.nw` (author, 2026-10-22:
  "Remove manual page breaks everywhere."). They were workarounds for
  margin notes on the wrong page, which didactic 2.6 (`notepriority=split`
  with marginfix 1.5) resolved. A poor page is fixed in the content:
  shorten, split or re-anchor a note, move or reword prose.
  `floats-and-margins.md`, "No manual page breaks"
- The material practises what it has taught. Once a practice is
  introduced (functions, modules, exceptions, files), every later program
  in every later deck follows it: a later deck that ignores a taught
  practice teaches that the practice was optional. Once modules are
  taught, a program that needs a function an earlier deck wrote imports
  that file instead of re-implementing it. `build-and-gotchas.md`,
  "Reusing a program another deck tangles"

## Building

**One job at a time. Never build both PDFs of one deck concurrently** —
they share `ltxobj`. A bilingual deck has two more jobs, `notes-sv` and
`slides-sv`, which share `ltxobj-sv`; the script builds them whenever
their drivers exist.

```bash
~/.claude/skills/didactic-decks/scripts/build_deck.sh --deck <dir>
```

The script pre-cleans `ltxobj/_minted`, builds each job, converges the
cross references where latexmk stops short, runs every mechanical check
and exits non-zero on a hard failure. Before it rebuilds a job whose
output directory was last used by the other job's PythonTeX run, it
moves the job's `.pytxmcr` aside, so latexmk runs PythonTeX again and the job
cannot print the other job's transcripts. `--check-only` runs the checks on
existing PDFs; `--jobs notes` builds one job (`notes-sv` names a
Swedish one); `--exempt GLOB` excludes hand-written inputs from `black
--check`; `--makefiles DIR` sets
`INCLUDE_MAKEFILES`; `--log FILE` puts the build log somewhere other than
`ltxobj/`; `--overfull-pt N` sets the overfull-line threshold (default
5); `--draft` reports the overfull lines without failing on them, for a
quick compile for review (never for the build that clears a deck).

By hand it is:

```bash
make notes.pdf LATEXFLAGS="-shell-escape -interaction=nonstopmode"
```

`-interaction=nonstopmode` is not optional in an agent session: the shared
makefiles omit it so a human gets the interactive prompt, and a LaTeX
error would otherwise leave `pdflatex` hung at its `?` prompt.

For several decks, or a build longer than one tool call allows, run
`scripts/build_decks_detached.sh` under `nohup ... &` and watch its logs
for the `##### all done` marker.

| Symptom | Fix |
|---|---|
| Literal `<MINTED>` on every slide, or blank ToC frames | one more `pdflatex` pass |
| Notes show old output after a chunk changed | `rm -f ltxobj/*.pytx* ltxobj/*.fdb_latexmk ltxobj/didactic_output_*.txt; touch contents.nw` (the same for `ltxobj-sv/` in a bilingual deck; before didactic v2.18.1 the transcripts were `didactic_output_*.txt` in the deck directory) |
| Transcripts gone after an incremental build (`check_transcripts.py` fails) | the same clean rebuild |
| Notes transcripts belong to the wrong example | a `\pause` in a `\runpython` frame; split it |
| One edition prints the other's transcripts | the editions share an output directory: `notes-sv.pdf slides-sv.pdf: export TEX_OUTDIR=ltxobj-sv` in the `Makefile`, then rebuild from clean |
| The `-sv` jobs' transcripts are empty, `make` has "No rule to make target 'ltxobj-sv/…pytxmcr'" | the same line lacks `export` |
| "Nothing to do", nothing rebuilds | `rm ltxobj/notes.fdb_latexmk` |
| `<MINTED>` in the notes, stray `notes.pytxmcr` beside the sources | PythonTeX ran from the deck directory; delete the strays and `ltxobj/notes.*`, rebuild |
| Build hangs immediately | `rm -rf ltxobj/_minted` |
| "empty citation" or `??` after new bib keys | run biber by hand, touch a source, make again |
| "Too many unprocessed floats" | `\extrafloats{200}` missing from `preamble.tex` |
| "Float(s) lost", a `\label` gone with it | a citation inside a float |
| `marginfix Error: lost some margin notes`, the margin check finds no note | too many `\ltnote`s for the margin; shorten, split or re-anchor them |
| minted errors on `outputdir` | drop the package option |
| Submodule missing in a fresh worktree | `git submodule update --init --checkout makefiles` |

Each of these is spelled out, with its command, in
`references/build-and-gotchas.md`.

## Checks before review

These `scripts/build_deck.sh` runs itself:

| Check | Threshold |
|---|---|
| `^!` lines in `ltxobj/*.log` | 0, every job (`ltxobj-sv/` for the `-sv` jobs) |
| `??` in `pdftotext` of both PDFs | 0 |
| "empty citation" in the logs | 0 |
| `Overfull \vbox` in `ltxobj/slides.log` | 0 |
| `MINTED` in `pdftotext` of both PDFs | 0 (in the notes it means a PythonTeX run from the wrong directory) |
| `wc -l ltxobj/*.pytxcode`, the two jobs | nearly equal (per edition) |
| `black --check` on the tangled `.py` files | clean, `--exempt GLOB` for hand-written inputs |
| source lines over 79 characters | none; a trailing `% sync` stamp does not count |
| `didactic-sync.py` on the deck's `.nw` and `.tex` sources (bilingual decks) | exit 0: every pair stamped and in step; exit 1 or 2, or no script, fails |
| bilingual: the logs of two editions in one output directory | none |
| `check_provenance.py` on `ltnotes.bib` | `Result: OK` |
| `check_margin_notes.py` on the notes | no note printed away from its marker unless a didactic warning names it; a run that checked nothing fails too |
| `check_overfull.py` on `ltxobj/notes.log` | no line more than 5pt too wide (`--overfull-pt N`); `--draft` lists them without failing |
| `check_transcripts.py`, each job right after its build | every `\runpython` has a non-empty transcript of its own program in the PDF, and the job's last pass read its own PythonTeX run's output (not the other job's, nor the other edition's) |
| blank-ish slides | reported, not failed: poster and section frames are legitimately sparse |

Every row but the last makes the script exit non-zero. It prints the
counts either way, so read its output rather than only its exit status.

The margin check takes the margin column from the `didactic-margin:` line
didactic writes to `ltxobj/notes.log`; without it (an older didactic) it
guesses the column and says GUESSED. Under didactic v2.19 a note off its
marker's page passes only when a didactic warning names it (CARRIED:
shorten the note or move its callout); PAST FOOT and LOOK lines are
reported for the author to read, UNFORESEEN, LOST and INSTALL fail. A
log from an older didactic is judged by its `marginfix-spill` records.
A deck whose notes really have no
margin notes opts out with a committed `.no-margin-check` file whose first
line says why.

The overfull check lists each line with its width, the file and line
range TeX logged (usually the woven `contents.tex`: grep the `.nw` for the
quoted text), and the approximate page. 5pt sits under the 7pt
`marginparsep`: a body line more than 7pt too wide runs into the margin
column. A box TeX set but never printed (a `<presentation>` frame) is
listed as not in the PDF and does not count. Details in
`references/review-checklist.md`, "Overfull lines in the notes".

The transcript check reads what the job's last pass read
(`ltxobj/<job>.fls`): an incremental build that skips PythonTeX can drop
transcripts with no `??`, error or `MINTED`, because the slides'
PythonTeX run deletes the `.stdout` files of notes-only runs
(`references/build-and-gotchas.md`, "The shared PythonTeX cache"). Its
warnings name files changed since the pass: the PDF is right, the next
incremental build of that job is not. It also fails a job whose last
pass read the output of another job's PythonTeX run that runs other
code there (the other edition built into the same directory, or the
slides' shifted instances), and reads the `-sv` jobs in `ltxobj-sv/`.

**Five checks it does not run.** Do them yourself before calling a deck
reviewed:

0. **Clipped and overflowing verbatim lines.** A long program or
   transcript line runs off a slide, or out of the notes' text block into
   the margin column, and LaTeX logs nothing (minted pads each line with
   `\hss`, so no Overfull `\hbox`). `scripts/cutcheck.py <deck dir>
   slides notes` (`notes-sv slides-sv` for a bilingual deck's other
   edition, read in `ltxobj-sv/`), on a built deck, reports a printed line that is a
   strict prefix of a tangled or transcript line, a word past the page
   edge, words printed over a margin note (OVERPRINT), and a body line
   ending more than 5pt past the text block (MARGIN). It cannot judge a
   line inside a full-width block; read those pages. Fix by shortening
   the text or `shrink`; a chunk frame at the decks' minted size shows
   about 69 characters, a notes line about 88.

1. **`scholar prov check ltnotes.bib --metadata`** — left out of the script
   because it queries Crossref over the network. Run it once per revision
   (see the `backing-claims` skill).
2. **Running the tangled examples.** The build already ran every program
   carrying a `\runpython`, so for those the check is to read the
   transcripts against the tangled files. Programs without one are run by
   hand, with the input the deck feeds them —
   `python3 x.py < /dev/null` reports a false failure for anything that
   reads input. `references/review-checklist.md` has the recipe.
3. **Reading every slide and every notes page** — contact sheets with
   `pdftoppm -r 40` plus `montage`, then close reads of anything that
   looks wrong. No script replaces this.
4. **Reading each box for what a reviewer will mark**: a source in
   every box that states a finding or a quotation
   (`scripts/frames_without_source.py contents.nw` lists the
   candidates), no lead-in that answers its exercise, results right
   after their activity, titles that run into a sentence, nothing
   room-only in the notes. A mark on one box is a mark on its kind:
   fix every other place in the same round.
   `references/review-checklist.md`, "Reading each box for what a
   reviewer will mark".

`references/review-checklist.md` has every command in full, and the
warnings that are known to be harmless.

## Keeping the template in sync

`assets/deck-template/PROVENANCE.md` records where the build files came
from and carries a `diff -ru` one-liner. Re-sync when a project's build
wiring changes, and carry over build wiring only: content differences are
expected and must not be copied back.

## Binding decks into a book

A set of finished decks can be bound into one memoir book, a teacher
edition with the `\ltnote`s and a student edition with `\ltnoteoff`,
one chapter per deck, the backing appendices gathered in a final part
with their standalone letters. The book `\subimport`s the decks' own
woven files, so each deck keeps building standalone; the deck-side
changes (weave under the deck's path, per-deck labels, reconciled bib
keys) go into the deck itself. Everything is in
`references/book-binding.md`.

## The review loop lives elsewhere

Once a deck builds and passes the checks it goes to the author for review.
That loop is documented in two other skills, and nothing about it is
repeated here:

- `remarkable`, section "Transcribing a review round" — uploading the
  notes PDF, reading the annotations back, and turning them into a fix
  list.
- `worktree-subagents`, sections "Reader and fix agents from a brief on
  disk" and "Session limits, resume and unreachable agents" — running the fix agents
  in isolated worktrees, resuming them after a session limit, and cleaning
  up afterwards.

Load those when the deck reaches that stage.
