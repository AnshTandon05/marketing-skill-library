#!/usr/bin/env python3
"""Scan copy for banned phrases, em dashes, exclamation marks and claims that need sign-off.

Works on .md, .txt, .html, .css, .js, .json and .csv files, or on folders of them.
Comments count: a banned word in a CSS comment still ships.

Usage:
  python banned_phrases.py copy.md
  python banned_phrases.py site/ --rules my-rules.json
  python banned_phrases.py ad.txt --no-exclaim-check

Rules file (JSON), all keys optional:
  {
    "banned": ["seamless", "leverage"],             # replaces the default list
    "extra_banned": ["disrupt"],                    # adds to it
    "allow": ["next-generation firewall"],          # phrases to ignore even if they contain a banned word
    "needs_signoff": ["99.9%", "\\\\d+x cheaper"],    # regexes for claims someone must approve
    "check_em_dash": true,
    "check_exclamation": true
  }

Exit code is 1 when anything is found, so it can block a deploy.
"""
import argparse
import json
import os
import re
import sys

DEFAULT_BANNED = [
    "robust", "seamless", "seamlessly", "leverage", "leverages", "leveraging", "synergy", "synergies",
    "cutting-edge", "cutting edge", "world-class", "best-in-class", "mission-critical", "streamline",
    "streamlines", "empower", "empowers", "empowering", "digital transformation", "holistic",
    "next-generation", "next-gen", "end-to-end", "turnkey", "elevate", "elevates", "harness",
    "utilize", "utilise", "revolutionize", "revolutionise", "future-ready", "future-proof",
    "high-performance", "game-changer", "game-changing", "state-of-the-art", "unlock", "unleash",
    "in today's digital landscape", "more important than ever", "look no further", "take it to the next level",
]
TEXT_EXT = {".md", ".txt", ".html", ".htm", ".css", ".js", ".json", ".csv", ".svg"}


def load_rules(path):
    rules = {"banned": DEFAULT_BANNED, "allow": [], "needs_signoff": [], "check_em_dash": True, "check_exclamation": True}
    if path:
        with open(path, encoding="utf-8") as f:
            user = json.load(f)
        if "banned" in user:
            rules["banned"] = user["banned"]
        rules["banned"] = list(rules["banned"]) + list(user.get("extra_banned", []))
        for k in ("allow", "needs_signoff", "check_em_dash", "check_exclamation"):
            if k in user:
                rules[k] = user[k]
    return rules


def phrase_regex(p):
    parts = [re.escape(x) for x in re.split(r"[\s\-]+", p.strip())]
    return re.compile(r"(?<![A-Za-z])" + r"[\s\-]+".join(parts) + r"(?![A-Za-z])", re.IGNORECASE)


def prose_lines(text, ext):
    """Yield (line_no, line, is_prose). Exclamation checks only apply to prose, not code."""
    for i, line in enumerate(text.splitlines(), 1):
        yield i, line, ext in {".md", ".txt", ".html", ".htm", ".csv"}


def scan_text(text, rules, ext=".txt"):
    hits = []
    allow = [phrase_regex(a) for a in rules["allow"]]
    banned = [(b, phrase_regex(b)) for b in rules["banned"]]
    signoff = [re.compile(s, re.IGNORECASE) for s in rules["needs_signoff"]]
    for n, line, prose in prose_lines(text, ext):
        masked = line
        for a in allow:
            masked = a.sub(lambda m: " " * len(m.group(0)), masked)
        for word, rx in banned:
            for m in rx.finditer(masked):
                hits.append((n, "banned phrase", m.group(0)))
        if rules["check_em_dash"]:
            for m in re.finditer("\u2014|&mdash;|&#8212;", line):
                hits.append((n, "em dash", "near: " + line[max(0, m.start() - 20):m.start()].strip()[-20:]))
        if rules["check_exclamation"] and prose:
            visible = re.sub(r"<!--.*?-->|<[^>]+>", "", line)
            if re.search(r"[A-Za-z0-9)\"']!(\s|$)", visible):
                hits.append((n, "exclamation mark", visible.strip()[:60]))
        for rx in signoff:
            for m in rx.finditer(line):
                hits.append((n, "needs sign-off", m.group(0)))
    return hits


def files_in(path):
    if os.path.isfile(path):
        yield path
        return
    for root, dirs, names in os.walk(path):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d not in {"node_modules", "dist"}]
        for name in names:
            if os.path.splitext(name)[1].lower() in TEXT_EXT:
                yield os.path.join(root, name)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Scan copy for banned phrases and risky claims.")
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--rules")
    ap.add_argument("--no-exclaim-check", action="store_true")
    ap.add_argument("--no-dash-check", action="store_true")
    a = ap.parse_args(argv)
    rules = load_rules(a.rules)
    if a.no_exclaim_check:
        rules["check_exclamation"] = False
    if a.no_dash_check:
        rules["check_em_dash"] = False
    total = 0
    for p in a.paths:
        for f in files_in(p):
            text = open(f, encoding="utf-8", errors="replace").read()
            for n, kind, what in scan_text(text, rules, os.path.splitext(f)[1].lower()):
                print(f"{f}:{n}: {kind}: {what}")
                total += 1
    print(f"{total} issue(s) found" if total else "Clean: no banned phrases, em dashes or unflagged claims")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
