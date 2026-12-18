#!/usr/bin/env python3
"""Install the skills into a Claude Code skills folder.

Copies every skill in this library, and with --with-marketingskills also every
skill from Corey Haines' Marketing Skills (the vendor/marketingskills submodule),
into one folder. No name in this library clashes with a name in Marketing Skills;
if a clash ever appears, the script stops instead of overwriting.

Usage:
  python tools/install.py                                  # into ./.claude/skills
  python tools/install.py --target ~/.claude/skills        # every project
  python tools/install.py --with-marketingskills           # both libraries
  python tools/install.py --only positioning-statement ads # pick skills by name

If vendor/marketingskills is empty, run: git submodule update --init
"""
import argparse
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
VENDOR = ROOT / "vendor" / "marketingskills" / "skills"


def ours():
    return {p.parent.name: p.parent for p in ROOT.glob("*/*/SKILL.md") if p.parts[-3] != "vendor"}


def theirs():
    return {p.parent.name: p.parent for p in VENDOR.glob("*/SKILL.md")} if VENDOR.exists() else {}


def main(argv=None):
    ap = argparse.ArgumentParser(description="Install skills into a Claude Code skills folder.")
    ap.add_argument("--target", default=".claude/skills")
    ap.add_argument("--with-marketingskills", action="store_true")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--force", action="store_true", help="replace skills already in the target")
    a = ap.parse_args(argv)

    pool = ours()
    if a.with_marketingskills or (a.only and any(n not in pool for n in a.only)):
        extra = theirs()
        if not extra:
            print("error: vendor/marketingskills is empty. Run: git submodule update --init", file=sys.stderr)
            return 2
        clash = sorted(set(pool) & set(extra))
        if clash:
            print(f"error: names in both libraries: {', '.join(clash)}", file=sys.stderr)
            return 2
        pool.update(extra)

    names = a.only or sorted(pool)
    missing = [n for n in names if n not in pool]
    if missing:
        print(f"error: unknown skill(s): {', '.join(missing)}", file=sys.stderr)
        return 2

    target = pathlib.Path(a.target).expanduser()
    target.mkdir(parents=True, exist_ok=True)
    done = 0
    for n in names:
        dest = target / n
        if dest.exists():
            if not a.force:
                print(f"skip {n}: already installed (use --force to replace)")
                continue
            shutil.rmtree(dest)
        shutil.copytree(pool[n], dest, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        done += 1
    print(f"{done} skill(s) installed in {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
