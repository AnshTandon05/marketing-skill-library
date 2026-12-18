#!/usr/bin/env python3
"""Zip each skill for upload to claude.ai.

Writes dist/<skill-name>.zip for every skill, with the skill's folder at the top of
the zip (SKILL.md, scripts/, assets/ inside it), plus dist/all-skills.zip with
every skill folder for unpacking into .claude/skills/.

With --with-marketingskills it also writes dist/all-skills-plus-marketingskills.zip,
which adds every skill from the vendor/marketingskills submodule (Corey Haines,
MIT licence) and that project's LICENSE as marketingskills-LICENSE.

Usage: python tools/package.py [--with-marketingskills]
"""
import sys
import pathlib
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SKIP = {"__pycache__", ".DS_Store"}


def add_folder(z, folder, arc_root):
    for f in sorted(folder.rglob("*")):
        if f.is_file() and not (SKIP & set(f.parts)) and not f.name.endswith((".pyc", ".bak")):
            z.write(f, arc_root / f.relative_to(folder))


def main():
    DIST.mkdir(exist_ok=True)
    skills = sorted(p.parent for p in ROOT.glob("*/*/SKILL.md") if p.parts[-3] != "vendor")
    with zipfile.ZipFile(DIST / "all-skills.zip", "w", zipfile.ZIP_DEFLATED) as everything:
        for s in skills:
            with zipfile.ZipFile(DIST / f"{s.name}.zip", "w", zipfile.ZIP_DEFLATED) as z:
                add_folder(z, s, pathlib.Path(s.name))
            add_folder(everything, s, pathlib.Path(s.name))
    print(f"{len(skills)} skill zips and all-skills.zip written to {DIST.relative_to(ROOT)}/")
    if "--with-marketingskills" in sys.argv:
        vendor = ROOT / "vendor" / "marketingskills"
        theirs = sorted(p.parent for p in (vendor / "skills").glob("*/SKILL.md"))
        if not theirs:
            print("vendor/marketingskills is empty. Run: git submodule update --init")
            return
        clash = {s.name for s in skills} & {t.name for t in theirs}
        if clash:
            raise SystemExit(f"name clash: {sorted(clash)}")
        with zipfile.ZipFile(DIST / "all-skills-plus-marketingskills.zip", "w", zipfile.ZIP_DEFLATED) as z:
            for s in skills + theirs:
                add_folder(z, s, pathlib.Path(s.name))
            z.write(vendor / "LICENSE", "marketingskills-LICENSE")
        print(f"all-skills-plus-marketingskills.zip: {len(skills)} + {len(theirs)} skills")


if __name__ == "__main__":
    main()
