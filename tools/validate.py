#!/usr/bin/env python3
"""Check every skill in the library before a commit.

For each */*/SKILL.md:
  - frontmatter has `name` and `description`; name matches the folder, is lowercase
    with hyphens, 64 characters or fewer; description is 1024 characters or fewer
  - the body has the required sections
  - every file it mentions under scripts/ or assets/ exists
  - every skill it cross-references (`category/name` or `name` in backticks) exists
  - no em dashes anywhere in skill text
Usage: python tools/validate.py
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = ["## When to use", "## Inputs", "## Method", "## Checks before delivery", "## Output format", "## Worked example"]


def skills():
    return sorted(p for p in ROOT.glob("*/*/SKILL.md") if p.parts[-3] != "vendor")


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fm = {}
    for line in m.group(1).splitlines():
        k, _, v = line.partition(":")
        fm[k.strip()] = v.strip()
    return fm, text[m.end():]


def main():
    all_skills = skills()
    names = {p.parent.name for p in all_skills}
    paths = {f"{p.parent.parent.name}/{p.parent.name}" for p in all_skills}
    problems = []
    for p in all_skills:
        rel = p.relative_to(ROOT)
        text = p.read_text(encoding="utf-8")
        fm, body = frontmatter(text)
        if fm is None:
            problems.append(f"{rel}: no frontmatter")
            continue
        name, desc = fm.get("name", ""), fm.get("description", "")
        if name != p.parent.name:
            problems.append(f"{rel}: name '{name}' doesn't match folder '{p.parent.name}'")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
            problems.append(f"{rel}: bad name '{name}'")
        if not desc or len(desc) > 1024:
            problems.append(f"{rel}: description missing or over 1024 characters ({len(desc)})")
        if re.search(r"[<>]", desc):
            problems.append(f"{rel}: description contains angle brackets")
        for s in REQUIRED:
            if s not in body:
                problems.append(f"{rel}: missing section '{s}'")
        for f in set(re.findall(r"`((?:scripts|assets)/[\w.\-]+)`", body)):
            if not (p.parent / f).exists():
                problems.append(f"{rel}: mentions {f}, which doesn't exist")
        for ref in set(re.findall(r"`([a-z]+/[a-z0-9\-]+)`", body)):
            if ref.split("/")[0] in {"scripts", "assets", "tools", "tests"}:
                continue
            if ref not in paths:
                problems.append(f"{rel}: cross-reference `{ref}` not found")
        for ref in set(re.findall(r"`([a-z0-9]+(?:-[a-z0-9]+)+)`", body)):
            if ref not in names and not ref.startswith(("utm", "data-", "aria-", "font-")):
                problems.append(f"{rel}: cross-reference `{ref}` not found")
        if "\u2014" in text:
            problems.append(f"{rel}: contains an em dash")
    for p in problems:
        print("  - " + p)
    print(f"{len(all_skills)} skills checked, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
