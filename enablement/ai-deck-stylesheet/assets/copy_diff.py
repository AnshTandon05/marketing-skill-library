#!/usr/bin/env python3
"""Check that an AI-designed deck kept the copy exactly.

Compares the words in your source text (Markdown or plain text) with the visible
text of the generated HTML deck. Formatting, line breaks and order of slides are
ignored per slide; added, removed or changed words are reported.

Usage:
  python copy_diff.py source.md deck.html
Exit code 1 if any word differs.
"""
import difflib
import html
import re
import sys


def words_from_md(text):
    text = re.sub(r"[#*_>`|\-]+", " ", text)
    return re.findall(r"[\w'%.,:;?/&+()$₹€£]+", text)


def words_from_html(text):
    text = re.sub(r"(?is)<(script|style).*?</\1>", " ", text)
    text = re.sub(r"<[^>]+>", " ", text)
    return re.findall(r"[\w'%.,:;?/&+()$₹€£]+", html.unescape(text))


def norm(ws):
    return [w.strip(".,:;").lower() for w in ws if w.strip(".,:;")]


def main(argv=None):
    argv = argv or sys.argv[1:]
    if len(argv) != 2:
        print(__doc__)
        return 2
    src = norm(words_from_md(open(argv[0], encoding="utf-8").read()))
    out = norm(words_from_html(open(argv[1], encoding="utf-8").read()))
    diff = [d for d in difflib.ndiff(src, out) if d[:1] in "+-"]
    if not diff:
        print(f"Copy unchanged ({len(src)} words).")
        return 0
    print(f"{len(diff)} word differences (- source, + deck):")
    for d in diff[:80]:
        print("  " + d)
    return 1


if __name__ == "__main__":
    sys.exit(main())
