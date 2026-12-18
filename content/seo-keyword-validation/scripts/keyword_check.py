#!/usr/bin/env python3
"""Check a draft against its keyword map before it ships.

Reads a Markdown or plain-text draft and reports:
  - word count
  - how often the primary keyword appears (target 4-5 by default)
  - which secondary and related (LSI) terms are present or missing
  - title tag length (60 characters or fewer) and meta description length (100-155)
  - internal links: at least 3 unique targets, no repeats, no "click here" anchors

Usage:
  python keyword_check.py draft.md --primary "store network uptime" \
      --secondary "retail sd-wan" "branch connectivity" \
      --lsi "failover" "4g backup" "pos downtime" \
      --title "Why store networks fail and how to stop it" \
      --meta "Most store outages start with one link. Here is how chains keep every till online." \
      --site example.com

Exit code is 1 if any hard check fails, so it can gate a pipeline.
"""
import argparse
import json
import re
import sys

GENERIC_ANCHORS = {"click here", "here", "read more", "this", "this page", "link", "learn more"}


def words(text):
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-]*", text)


def count_phrase(text, phrase):
    """Whole-phrase, case-insensitive count. Hyphens and spaces are treated alike."""
    tokens = [re.escape(t) for t in re.split(r"[\s\-]+", phrase.strip()) if t]
    if not tokens:
        return 0
    pattern = r"(?<![A-Za-z0-9])" + r"[\s\-]+".join(tokens) + r"(?![A-Za-z0-9])"
    return len(re.findall(pattern, text, flags=re.IGNORECASE))


def strip_markup(text):
    text = re.sub(r"```.*?```", " ", text, flags=re.S)          # code blocks
    text = re.sub(r"<[^>]+>", " ", text)                        # html tags
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)            # images
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)         # links -> anchor text
    return text


def links(text, site=None):
    found = re.findall(r"\[([^\]]+)\]\(([^)\s]+)\)", text)
    found += [(a, h) for h, a in re.findall(r'<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', text, flags=re.S)]
    out = []
    for anchor, href in found:
        internal = href.startswith("/") or (site and site in href)
        if internal:
            out.append((re.sub(r"<[^>]+>", "", anchor).strip(), href.split("#")[0].rstrip("/") or "/"))
    return out


def check(text, primary, secondary=(), lsi=(), title=None, meta=None, site=None,
          primary_min=4, primary_max=5, min_links=3):
    body = strip_markup(text)
    report = {"word_count": len(words(body)), "checks": [], "passed": True}

    def add(name, ok, detail, hard=True):
        report["checks"].append({"check": name, "ok": ok, "detail": detail, "hard": hard})
        if hard and not ok:
            report["passed"] = False

    n = count_phrase(body, primary)
    add("primary keyword", primary_min <= n <= primary_max,
        f'"{primary}" appears {n}x (target {primary_min}-{primary_max})')
    for term in secondary:
        c = count_phrase(body, term)
        add("secondary keyword", c > 0, f'"{term}" appears {c}x')
    if lsi:
        present = [t for t in lsi if count_phrase(body, t)]
        missing = [t for t in lsi if t not in present]
        cover = len(present) / len(lsi)
        add("related terms", cover >= 0.6,
            f"{len(present)}/{len(lsi)} present" + (f"; missing: {', '.join(missing)}" if missing else ""),
            hard=False)
    if title is not None:
        add("title tag", len(title) <= 60, f"{len(title)} characters (60 or fewer)")
        add("primary in title", count_phrase(title, primary) > 0, "primary keyword in title", hard=False)
    if meta is not None:
        add("meta description", 100 <= len(meta) <= 155, f"{len(meta)} characters (100-155)")

    ls = links(text, site)
    targets = [h for _, h in ls]
    unique = sorted(set(targets))
    dupes = sorted({h for h in targets if targets.count(h) > 1})
    generic = [a for a, _ in ls if a.lower() in GENERIC_ANCHORS]
    add("internal links", len(unique) >= min_links, f"{len(unique)} unique (at least {min_links})")
    add("no repeated link targets", not dupes, "repeats: " + ", ".join(dupes) if dupes else "none")
    add("descriptive anchors", not generic, "generic: " + ", ".join(generic) if generic else "all descriptive")
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("file")
    ap.add_argument("--primary", required=True)
    ap.add_argument("--secondary", nargs="*", default=[])
    ap.add_argument("--lsi", nargs="*", default=[])
    ap.add_argument("--title")
    ap.add_argument("--meta")
    ap.add_argument("--site", help="your domain, so absolute links to it count as internal")
    ap.add_argument("--primary-min", type=int, default=4)
    ap.add_argument("--primary-max", type=int, default=5)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    text = open(a.file, encoding="utf-8").read()
    r = check(text, a.primary, a.secondary, a.lsi, a.title, a.meta, a.site, a.primary_min, a.primary_max)
    if a.json:
        print(json.dumps(r, indent=2))
    else:
        print(f"Words: {r['word_count']}")
        for c in r["checks"]:
            mark = "PASS" if c["ok"] else ("FAIL" if c["hard"] else "WARN")
            print(f"  {mark:4}  {c['check']}: {c['detail']}")
        print("Result:", "ready for sign-off" if r["passed"] else "fix the FAIL lines first")
    return 0 if r["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
