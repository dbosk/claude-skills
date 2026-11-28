#!/usr/bin/env python3
"""List the frames of a deck that state something and cite nothing.

A frame is a candidate when it quotes (\\enquote), gives a number with a
unit of evidence (a percentage, "N of M", a count of people or studies)
or uses a word of reported findings (study, found, researchers, showed),
and has no citation command in it.  The list is for reading, not a
verdict: a frame that only sums up frames before it, or that shows the
deck's own program or recording, is a candidate that needs no source.

Usage: frames_without_source.py [contents.nw ...]   (default: contents.nw)
Exit status 0 always; the number of candidates is on the last line.
"""
import re
import sys

CITE = re.compile(r"\\(auto|paren|text|foot|footfull|full)cite|\\cite\b")
SIGNS = [
    ("quotation", re.compile(r"\\enquote\{")),
    ("percentage", re.compile(r"\d\s*\\%")),
    ("count", re.compile(r"\b\d[\d\\,~ ]*(of \d|staff|people|developers|"
                         r"participants|students|studies|models|programs)")),
    ("finding", re.compile(r"\b(stud(y|ies)|found|researchers|showed|"
                           r"experiment|trial|tribunal|court)\b", re.I)),
    ("year", re.compile(r"\bIn (19|20)\d\d\b")),
]
TITLE = re.compile(
    r"\\begin\{(example|definition|remark|exercise|activity|question|"
    r"summary|block|theorem|table|figure)\}(\[([^\]]*)\]|\{([^}]*)\})?"
)


def frames(lines):
    """Yield (first line number, text) for each frame in `lines`."""
    start = None
    for number, line in enumerate(lines, 1):
        if start is None and re.match(r"\s*\\begin\{frame\}", line):
            start = number
        elif start is not None and re.match(r"\s*\\end\{frame\}", line):
            yield start, "".join(lines[start - 1:number])
            start = None


def main(paths):
    candidates = 0
    for path in paths or ["contents.nw"]:
        with open(path, encoding="utf-8") as source:
            lines = source.readlines()
        for number, text in frames(lines):
            if CITE.search(text):
                continue
            signs = [name for name, pattern in SIGNS if pattern.search(text)]
            if not signs:
                continue
            match = TITLE.search(text)
            kind = match.group(1) if match else "frame"
            title = (match.group(3) or match.group(4) or "") if match else ""
            print(f"{path}:{number}: {kind} [{title}]: {', '.join(signs)}")
            candidates += 1
    print(f"{candidates} frame(s) to read")


if __name__ == "__main__":
    main(sys.argv[1:])
