#!/usr/bin/env python3
"""List the quotations of a text that its .bib files do not contain.

Every \\enquote{...} in the given .tex/.nw files is reduced to its letters
and digits and looked up in the given .bib files (the QUOTE lines of the provenance
blocks, and the title and abstract fields), reduced the same way.  \\textelp{} (words we left out) may stand for any
stretch of the source; \\textins*{x} stands for the letter x in either
case; \\textins{...} (words we added) is dropped.  A quotation that is
not found is printed with its line: it is a scare quote, a quotation
whose source text is not stored, or one that differs from the source.

Usage: check_quotations.py --bib a.bib [--bib b.bib ...] file ...
"""
import argparse
import re
import sys
import unicodedata

GAP = "\x00"


def fold(text):
    text = unicodedata.normalize("NFKD", text)
    return "".join(c for c in text.lower() if c.isalnum() or c == GAP)


def braced(text, start):
    """Return the index after the group that opens at text[start] == '{'."""
    depth = 0
    for i in range(start, len(text)):
        if text[i] == "{" and text[i - 1] != "\\":
            depth += 1
        elif text[i] == "}" and text[i - 1] != "\\":
            depth -= 1
            if depth == 0:
                return i + 1
    return len(text)


def quotations(text):
    for match in re.finditer(r"\\enquote\*?\{", text):
        end = braced(text, match.end() - 1)
        yield text.count("\n", 0, match.start()) + 1, text[match.end():end - 1]


def plain(quote):
    quote = re.sub(r"(?m)(?<!\\)%.*$", "", quote)
    quote = re.sub(r"\\textelp\{[^}]*\}", GAP, quote)
    quote = re.sub(r"\\textins\*\{([^}]*)\}", r"\1", quote)
    quote = re.sub(r"\\textins\{[^}]*\}", GAP, quote)
    quote = re.sub(r"\\(only|mode)<[^>]*>\{[^}]*\}", "", quote)
    quote = re.sub(r"\\(auto|paren|text|foot)cite(\[[^\]]*\])*\{[^}]*\}", "",
                   quote)
    quote = re.sub(r"\\[a-zA-Z]+\*?", " ", quote)
    return quote


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bib", action="append", required=True)
    parser.add_argument("--min", type=int, default=4,
                        help="shortest quotation checked, in words")
    parser.add_argument("files", nargs="+")
    args = parser.parse_args()
    corpus = ""
    for bib in args.bib:
        with open(bib, encoding="utf-8") as source:
            corpus += " ".join(
                line.lstrip("% ").replace('\\"', '"') for line in source
            )
    corpus = fold(corpus)
    missing = 0
    for path in args.files:
        with open(path, encoding="utf-8") as source:
            text = source.read()
        for line, quote in quotations(text):
            words = plain(quote)
            if len(words.split()) < args.min:
                continue
            parts = [p for p in fold(words).split(GAP) if p]
            position, found = 0, True
            for part in parts:
                position = corpus.find(part, position)
                if position < 0:
                    found = False
                    break
                position += len(part)
            if not found:
                missing += 1
                shown = " ".join(quote.split())
                print(f"{path}:{line}: {shown[:150]}")
    print(f"{missing} quotation(s) not found in the .bib files")


if __name__ == "__main__":
    main()
