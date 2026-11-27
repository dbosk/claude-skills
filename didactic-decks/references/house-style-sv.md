# Swedish house style for decks

**Load when the deck is written in Swedish.** These are the author's
review rules, in the author's own words where the wording is load-bearing.
They hold for prose, `\ltnote`s, abstracts and appendices alike. The
project's own names, deck titles and example data stay in the project's
`CLAUDE.md`; this file carries the rules, not the course's data.

**Load `wording.md` with this file.** It holds the rules that are the same
in every language: repeats and boilerplate, headings, position words,
backed claims, counts, example data, sources.

## The rules

**Swedish term first, English once.** Swedish throughout; the Swedish term
first, the English term once in parentheses at first use, then the Swedish
word: "spårutskrift (\foreignlanguage{english}{traceback})". With `acro`,
the Swedish word must be the `long` form and the English expansion rides
along inside it, because acro prints "long (short)" on first use. A
loanword with a Swedish equivalent is the Swedish word in the student
text: "sägen", not "folklore" (the author struck it, 2026-09-15).

**Never tie the text to weeks, lecture order or course events.** Not
"förra veckan", "vecka 38", "föreläsningens första halva", "på
laborationen", "veckans modul". Refer to topics, deck titles and
activities: "tidigare", "föreläsningen \emph{Funktioner}", "när du
programmerar". An `\ltnote` may still mention the lab; the student's text
may not. Naming an earlier deck by its title in natural first-person
plural is allowed and preferred: "som vi pratade om i föreläsningen
\emph{Funktioner}", "vi mötte den i föreläsningen \emph{Algoritmiskt
tänkande}" (author, 2026-09-20). Do not contort the sentence to avoid
"vi": "som föreläsningen \emph{Funktioner} namnger / kallade /
kontrasterade / tanglar" reads as contrived and is the wrong fix. The
title points at a document the reader can open in any week; "förra
veckan" does not, and that is the whole distinction.

**Address the student as "du".** Second person singular throughout the
student text — prose, exercises, learning objectives, appendices: "när du
programmerar", "din kod", "ditt program", "dina svar". Never "ni"/"er"
for the reader (the author, 2026-09-07: "use du"); a real plural — two
students in a pair — keeps "ni". Program strings and quoted sources keep
their own wording.

**Förkunskaper say "tagit del av".** "Studenten bör ha tagit del av
föreläsningen \emph{X}", never "ha sett".

**"Vi" does what we do.** When the text says what happens in the
material, the subject is "vi", not the document: "Vi börjar i det
enklaste", not "Den börjar i det enklaste" (author, 2026-09-23, "Vi"
written over "Den"). And a part is not its whole: "Övningen består av
sju uppgifter", not "är sju uppgifter".

**"Och till sist", not "och sist"**, at the end of an enumeration of
answers or steps (author, 2026-09-23).

**Exekverar, utför, köra.** "Ett program utför en uppgift;
processorn/datorn/tolken exekverar programmet." Whoever runs code
*exekverar* it (noun *exekvering*); a program or a person *utför* a task.
"Köra"/"körs" stays as the everyday word.

**The appendix pointer.** It reads "det vetenskapliga underlaget finns i
\cref{app:...}" and is a **footnote anchored at the claim** it backs,
**once** (author, 2026-09-20: "Make it a rule to put those statements in
a footnote"; before that date it stood in the body as a parenthesis or
clause, and older decks are converted when next revised). The claim stays
in the running text; the footnote never becomes a body sentence, never a
trailing sentence further away, and never appears twice for one appendix
in a paragraph. The pointer says what the appendix answers — "både var
principen kommer ifrån och om den håller, med sina förbehåll" — and the
claim is stated at the strength the appendix supports. For a claim backed
in another deck, `\cref` cannot cross documents, so name the deck: "det
vetenskapliga underlaget finns i föreläsningen \emph{Funktioner},
bilaga B". When the paragraph carries several principles, the pointer
names its own: "det vetenskapliga underlaget för DRY --- och de förbehåll
som hör till --- finns i …" (author, 2026-09-16, "för DRY").

**Numbers: ett till tolv i ord, 13 och uppåt i siffror** (Språkrådet's
rule; author, 2026-09-29, beside "åttioen": "Skrivregler: ett till tolv,
13 till oändligheten."). A round number (femtio, hundra, tusen) may stay
in words past twelve — the author's choice when asked. A literal value a
program reads or prints keeps its code markup regardless of magnitude:
`\texttt{13}`, not "13" or "tretton" set as running text.

**"En range", not "ett range".** Common gender (author, 2026-09-29).

**A qualification lives in the pointer footnote**: the rule is in
`backing-claims/references/appendix-guide.md`; in Swedish it reads
"… säger.⁷,⁸" with footnote 8 holding "guiden som helhet har det inte …"
and the pointer.

**A measured claim is cited where it stands.** "erfarna utvecklare är
mätbart oense om den\autocite{Alkharabsheh2021Analysing,Hall2014Some}"
carries its sources in the sentence even though the bilaga pointer follows
a sentence later (author, 2026-09-15: "Ref!" beside the highlighted
clause). Never `\autocite` inside a float.

**The chapter precis.** Every appendix chapter opens with the verbatim
sentence

```latex
\chapterprecis{Författaren har ännu inte granskat resultaten i den här
  bilagan i sin helhet.}
```

*Project-overridable*: it states who has reviewed what, so a project with
a different review practice writes its own sentence — but writes the same
sentence in every chapter.

## Wording set elsewhere in the build

- **Block titles.** beamer's `translator` package takes its language from
  the class options, not from babel; didactic v2.17.1 or later sets it up
  for babel's Swedish itself, and the slides document carries the
  `\deftranslation[to=Swedish]` house terms (Sats, Följdsats) before
  `\usetheme`. The current template has them in `slides-body.tex`; an
  older deck has its own `\uselanguage`/`\languagepath` block, which keeps
  working; see `deck-anatomy.md`.
- **cleveref names.** Swedish without `capitalize` — Swedish typography
  wants lowercase mid-sentence references, and `\Cref` for a
  sentence-initial one. cleveref reads its own package options, not
  babel's: in a deck from the current template the driver passes
  `english,swedish` (Swedish last); a deck made before has
  `\usepackage[swedish]{cleveref}` in its preamble. Then override
  `appendix` → "bilaga", `enumi` → "rad", `footnote` → "fotnot" in an
  `\AtBeginDocument` hook; the template's preamble already does, through
  `\ensv` (`bilingual.md`, "Reference names").
- **The abstract's parts**: *Översikt*, *Lärandemål* (lead-in "Efter
  denna modul ska studenten kunna:"), *Förkunskaper*, optionally
  *Läsning*. The template's `abstract.tex` is English: translate its
  `% PROJECT:` lines.
- **Section headings in the appendices**: Metod, Resultat, Diskussion och
  begränsningar, Slutsats, Fortsatt arbete, Träffar som rör påståendet.
  The method chapter (Appendix A): Att kontrollera ett påstående; Gör
  påståendet till en fråga; Välj rätt sorts källa; Sök så att du kan ha
  fel; Läs i fulltext, och skriv ner hur; Dra slutsatsen --- med
  förbehåll; En anmärkning om språkmodeller. The template's
  `search-appendices.tex` is English: translate its `% PROJECT:` lines
  with these.
- **The query table's caption**: "Sökfrågor och antal träffar per
  databas, DATE, verktyget \texttt{scholar}. S = stödfråga, M =
  motfråga. Databaser: OpenAlex (OA; inte
  \foreignlanguage{english}{open access}), …"; the query labels are S and
  M. The hit-list table: `scholar sessions export … -f table --lang sv`.
