#!/usr/bin/env python3
"""Replace text in a file only if the anchor appears exactly once.

Big single-file HTML pages are easy to break with a find-and-replace that matches
twice, or nothing. This refuses both and keeps a backup.

Usage:
  python safe_replace.py page.html --old "<h1>Old headline</h1>" --new "<h1>New headline</h1>"
  python safe_replace.py page.html --old-file old.txt --new-file new.txt
"""
import argparse
import datetime as dt
import shutil
import sys


def replace_once(text, old, new):
    n = text.count(old)
    if n != 1:
        raise ValueError(f"anchor found {n} times; it must be exactly once")
    return text.replace(old, new)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Replace a unique anchor in a file.")
    ap.add_argument("file")
    ap.add_argument("--old")
    ap.add_argument("--new")
    ap.add_argument("--old-file")
    ap.add_argument("--new-file")
    ap.add_argument("--no-backup", action="store_true")
    a = ap.parse_args(argv)
    old = open(a.old_file, encoding="utf-8").read() if a.old_file else a.old
    new = open(a.new_file, encoding="utf-8").read() if a.new_file else a.new
    if old is None or new is None:
        ap.error("give --old and --new (or the -file versions)")
    text = open(a.file, encoding="utf-8").read()
    try:
        out = replace_once(text, old, new)
    except ValueError as e:
        print(f"error: {e}. Nothing changed.", file=sys.stderr)
        return 1
    if not a.no_backup:
        bak = f"{a.file}.bak-{dt.datetime.now():%Y%m%d-%H%M%S}"
        shutil.copy2(a.file, bak)
        print(f"backup: {bak}")
    open(a.file, "w", encoding="utf-8").write(out)
    print("replaced 1 occurrence")
    return 0


if __name__ == "__main__":
    sys.exit(main())
