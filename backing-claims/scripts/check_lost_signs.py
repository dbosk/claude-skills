#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pymupdf"]
# ///
"""List the characters before a number that a PDF does not name.

    check_lost_signs.py FILE.pdf ...

A PDF can draw a minus, "=" or "<" with a font that does not say which
character it is. Its text then lacks the sign, or holds a control character,
and "-0.39" reads "0.39". Some such signs are missing from pdftotext as well
as from scholar's text. This looks at the glyphs drawn on the page: for each
unnamed one directly before a number it prints font, glyph number and places.
One glyph number of a font is one sign: look at one place of each on the page
(pdftoppm -r 150 -f PAGE -l PAGE -png FILE.pdf out), then you know them all.

Exit 0: none found; 1: some found; 2: a file could not be read. A sign that
is part of a picture is not seen.
"""
import collections
import sys

import pymupdf

# Latin-1 letters and fractions that some symbol fonts give for = + ( )
POSING = {188, 189, 190, 222, 240, 254}


def unnamed(code):
    return (code == 0xFFFD or code < 32 or code in POSING
            or 0xE000 <= code <= 0xF8FF)


def near(chars, origin, low, high):
    """The characters on the same line, low to high points to the right."""
    x, y = origin
    found = [c for c in chars
             if abs(c[3][1] - y) < 2.5 and low < c[3][0] - x < high]
    return "".join(chr(c[1]) if c[1] >= 32 else "?"
                   for c in sorted(found, key=lambda c: c[3][0]))


def signs(path):
    found = collections.defaultdict(list)
    with pymupdf.open(path) as document:
        for number, page in enumerate(document, 1):
            chars = [(span["font"].split("+")[-1], *char[:3])
                     for span in page.get_texttrace()
                     for char in span["chars"]]
            for font, code, glyph, origin in chars:
                if not unnamed(code):
                    continue
                after = near(chars, origin, 0, 40).strip()
                if after[:1].isdigit() or (after[:1] == "."
                                           and after[1:2].isdigit()):
                    before = near(chars, origin, -70, 0)
                    found[font, glyph].append(
                        f"p. {number}: {before}[?]{after}")
    return found


def main(paths):
    if not paths or paths[0] in ("-h", "--help"):
        print(__doc__)
        return 0 if paths else 2
    status = 0
    for path in paths:
        try:
            found = signs(path)
        except Exception as error:
            print(f"{path}: cannot be read ({type(error).__name__})")
            status = 2
            continue
        total = sum(map(len, found.values()))
        print(f"{path}: {total} unnamed sign(s) before a number")
        if total:
            status = max(status, 1)
        for (font, glyph), places in found.items():
            print(f"  {font} glyph {glyph}, {len(places)}:")
            for place in places if len(places) <= 12 else places[:6]:
                print(f"    {place}")
            if len(places) > 12:
                print(f"    ... and {len(places) - 6} more")
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
