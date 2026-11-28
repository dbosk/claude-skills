# didactic footnotes & citations in dual beamer/article documents

This covers footnotes and citations when a single source builds **both** beamer
slides and a memoir article (the `beamerarticle` + memoir + didactic setup), and
the one real pitfall that wastes hours if you don't know it.

## What didactic does to footnotes

didactic auto-detects the document class:

- **beamer** (slides): footnotes render at the **bottom of the slide** (beamer's
  native handling). It never uses margin footnotes.
- **memoir** (article/book): didactic's memoir branch calls `\footnotesinmargin`
  — footnotes become **margin floats** (the Tufte look, alongside `\ltnote`
  margin notes and side-captions).

This split is automatic and is usually what you want: beamer never puts
footnotes in the margin, the article does.

## Citations inside *ordinary* frames are fine

A footnote, `\footnote`, `\autocite`, or csquotes `\textcquote`/`\blockcquote`
inside an **ordinary** `\begin{frame}` (one shown in both builds) works
correctly: it is a margin footnote in the article and a slide footnote in
beamer. Block titles, description items, and frame bodies are all fine. Do **not**
mode-split these or route them to the foot — they just work.

## The pitfall: a citation inside a `<presentation>`-only frame → "Float(s) lost"

A `\begin{frame}<presentation>` is a **slide-only** frame. In the article build,
`beamerarticle` suppresses the frame's visible content — but a citation/footnote
inside it **still executes** and emits a margin float (`\marginpar`) that has no
containing page context, so it is orphaned and lost. The result is a fatal,
location-less error at the end of the article build:

```
! LaTeX Error: Float(s) lost.
l.NNN \end{document}
```

The slides build is unaffected. The error names nothing and only appears after
all pages ship, so it is easy to misattribute to PythonTeX, page count, margin
overflow, or "footnotes in frames in general" — **none of which are the cause**.
Verify by minimal reproduction: an `\autocite` in an *ordinary* frame builds; the
same in a `\begin{frame}<presentation>` frame loses a float.

### Why `\begin{frame}<presentation>` leaks, and the fix

`\begin{frame}<presentation>` is **not a true exclusion** in article mode: it
drops the frame's typeset *output* but still *executes* the body, so an
`\autocite`/footnote inside runs and emits an orphaned margin float. `\mode<presentation>{...}`,
by contrast, is a genuine mode gate — the wrapped tokens are not executed at all
in the article.

**Preferred fix — make the whole frame a true mode gate.** Wrap the entire
slide-only frame in `\mode<presentation>{...}` instead of using
`\begin{frame}<presentation>`; then plain `\autocite` inside is fine (nothing
leaks):

```latex
\mode<presentation>{%
\begin{frame}
  \begin{block}{Variation theory~\autocite{VariationTheory}}
    ...
  \end{block}
\end{frame}%
}
```

`\mode`'s spurious-paragraph caveat only applies to *inline* use; wrapping a
whole block-level frame is exactly what `\mode<presentation>{...}` is for.

**Alternative — keep `\begin{frame}<presentation>` and filter each citation**
with `\only<presentation>{...}` (inline, overlay/mode-aware — and *not*
`\mode<presentation>{...}` inline, which inserts spurious paragraph breaks):

```latex
\begin{frame}<presentation>
  \begin{block}{Variation theory\only<presentation>{~\autocite{VariationTheory}}}
    ...
  \end{block}
\end{frame}
```

Prefer the whole-frame `\mode<presentation>` wrap: it fixes the root cause once
per frame rather than per citation.

### Do NOT "fix" it with a frame foot-hook

It is tempting to force footnotes to the foot inside frames:

```latex
\AtBeginEnvironment{frame}{\footnotesatfoot}   % AVOID
\AtEndEnvironment{frame}{\footnotesinmargin}
```

This compiles, but it is unnecessary (ordinary in-frame footnotes already work as
margin floats) and it drops the *article's* in-frame footnotes — the ones you
want in the margin — to the foot, since the frame material is shared. Filter only
the `<presentation>`-only citations with `\only<presentation>` instead.

## Citations: mode-adaptive commands and verbose margin references

For a shared beamer/article source, use citation commands that render
**differently per mode** rather than hard-coding one form. `\autocite` is the key
one: with didactic's memoir branch (`autocite=footnote`, `\SetCiteCommand{\autocite}`)
it is a footnote citation — hence a margin footnote in the article — and a
footnote at the slide's foot in beamer. Use it between frames and inside
them alike; the one exception, a frame with overlays, is the next section.
Avoid `\footcite` (hard-codes a footnote everywhere).

For **verbose references in the margin** (full bibliographic data as a margin
footnote, à la the literate-programming book — full on first use, short on
repeats), configure biblatex with the verbose style:

```latex
\usepackage[
  natbib, backend=biber,
  style=verbose, citestyle=verbose,
  singletitle=false, maxbibnames=99,
]{biblatex}
```

Then drive citations with `\autocite`. Caveats:

- Under `verbose`, the *inline* forms print the full reference inline, so
  `\parencite` becomes a long inline citation — **in body text, convert
  parenthetical references to `\autocite`** to move them to the margin.
- **Keep `\textcite`** for sentence-integrated citations ("According to
  \textcite{X}, …"); don't convert those to `\autocite` (it breaks the
  sentence). `\textcite` stays textual in the running text.
- **Inside `\ltnote` (or any other `\marginpar`), and inside a float's
  caption or `sidecaption`, use `\parencite` — never `\autocite`.** The
  caption keeps its citation, inline; do not move it out to the prose. Under `verbose`, `\autocite` is a footnote, and a footnote
  emitted inside a margin float is orphaned: the article/memoir job dies
  with the fatal, location-less `! LaTeX Error: Float(s) lost.` at
  `\end{document}`. `\parencite`'s long inline citation is exactly right
  for a margin note — the full reference lands in the margin, no footnote
  involved. `\textcite` also carries a footnote under `citestyle=verbose`,
  so prefer rephrasing the note to end in `\parencite[pages]{key}`.
  (Diagnosed 2026-07-20 in intropy's computational-thinking deck: two
  `\textcite` + one `\autocite` inside `\ltnote`s → Float(s) lost;
  replacing all three with `\parencite` fixed it. The files deck's ltnotes
  use `\parencite` throughout for the same reason.)

## A source on a slide: `\autocite` in the frame, and the overlay trap

A claim on a slide carries its source on that slide, cited with the same
command as in the prose: `\autocite` inside the frame (author's rule,
2026-11-28). The slide then prints the whole reference at its foot, the
same one the notes print in the margin. Under `style=verbose` the first
citation of a source is full and later ones are short, on slides as in
the notes, and that is fine. Do not build an author-and-year macro for
slides, and do not reach for `\footfullcite` by default.

```latex
\begin{frame}
  \begin{example}[Where the least experienced gain most]
    \begin{itemize}
      \item In customer support the newest improved
        most\autocite{Brynjolfsson2025Generative}.
      \item The same was found for writing and programming
        tasks\autocite{Noy2023Experimental,Cui2026Effects}.
    \end{itemize}
  \end{example}
\end{frame}
```

`\autocite` moves its mark past the full stop that follows it, and
several keys give one footnote each (marks `2,3`).

**The trap is a frame with overlays.** beamer typesets the frame once
per step, and each step cites again. When the frame holds the *first*
citation of a source, step 1 prints the full reference and every later
step prints the short form: the reference changes on the same slide
while the lecturer steps through it. Run in a beamer test document,
2026-11-28:

| In a frame with `\pause` | Step 1 | Steps 2, 3, … |
|--------------------------|--------|----------------|
| `\autocite`, first citation of the source | full | **short** |
| `\autocite`, source already cited on an earlier slide | short | short |
| `\footfullcite` | full | full |

So in a frame with overlays, cite a source that has not been cited
before with `\footfullcite{key}`. It prints the full reference on every
step, counts as the first citation (a later `\autocite` is short), and
is a margin footnote in the notes. It does not move its mark: write
`most.\footfullcite{key}`, never `most\footfullcite{key}.`

A second effect of overlays: the footnote of an item that is still
covered is already printed at the foot. To let a reference appear with
its item, give it the item's overlay specification:
`\only<2->{\footfullcite{key}}` (the notes print it as usual).

Three things about room:

- **Small footnotes on slides.** Several full references fit a frame only
  in the smallest size; the deck template sets
  `\setbeamerfont{footnote}{size=\tiny}` for beamer.
- **No navigation symbols.** They sit where the last line of a long
  footnote ends and overprint it; the template turns them off
  (`\setbeamertemplate{navigation symbols}{}`).
- **A frame that overflows is split, and keeps its sources.** About four
  references fit under three short bullets; five were 36pt too tall in the
  deck this comes from. `Overfull \vbox` in the slides' log says so. Give
  one finding a frame of its own before shortening a reference or
  dropping a source.

The frame must be an ordinary one: in a `<presentation>`-only frame the
footnote is lost in the notes (the pitfall above). A source inside a
float's caption or an `\ltnote` still takes `\parencite` (above).

## Loading didactic (recap)

Load didactic **last** (after `biblatex`, `csquotes`, `cleveref` — it adapts them
only if already loaded) with margin options as needed:

```latex
\usepackage[marginparmargin=right]{didactic}   % or =outer for a book
```

It requires `minted` and `pythontex` (so `-shell-escape`), and re-`\RequirePackage`s
`amsthm`, `thmtools`, `xparse`, `unique`, etc. — load those earlier if you need
specific options on them. didactic's memoir branch also sets `autocite=footnote`,
`\SetCiteCommand{\autocite}`, and `isbn/doi/url=false`.
