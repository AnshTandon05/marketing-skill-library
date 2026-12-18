#!/usr/bin/env python3
"""Build consistent UTM links, one per channel and creative, from a small plan file.

Naming rules it enforces, so reports group cleanly:
  - everything lowercase
  - spaces and punctuation become hyphens
  - utm_source and utm_medium must come from the allowed lists below (or --allow-new)
  - an existing query string on the URL is kept

Usage:
  python utm_builder.py https://example.com/retail/ --source meta --medium paid-social \
      --campaign "Retail Q1 2027" --content a1-store-offline
  python utm_builder.py --plan plan.csv > links.csv

plan.csv columns: url,source,medium,campaign,content,term
"""
import argparse
import csv
import re
import sys
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode

SOURCES = {"google", "meta", "linkedin", "chatgpt", "whatsapp", "email", "newsletter", "youtube", "reddit", "partner", "qr"}
MEDIUMS = {"cpc", "paid-social", "display", "organic-social", "email", "referral", "broadcast", "message", "offline"}


def slug(v):
    v = (v or "").strip().lower()
    v = re.sub(r"[^a-z0-9]+", "-", v)
    return v.strip("-")


def build(url, source, medium, campaign, content=None, term=None, allow_new=False):
    s, m = slug(source), slug(medium)
    if not allow_new:
        if s not in SOURCES:
            raise ValueError(f"utm_source '{s}' is not in the allowed list: {', '.join(sorted(SOURCES))}")
        if m not in MEDIUMS:
            raise ValueError(f"utm_medium '{m}' is not in the allowed list: {', '.join(sorted(MEDIUMS))}")
    if not slug(campaign):
        raise ValueError("utm_campaign is required")
    parts = urlsplit(url)
    if parts.scheme not in ("http", "https"):
        raise ValueError(f"not a web URL: {url}")
    q = [(k, v) for k, v in parse_qsl(parts.query, keep_blank_values=True) if not k.startswith("utm_")]
    q += [("utm_source", s), ("utm_medium", m), ("utm_campaign", slug(campaign))]
    if content:
        q.append(("utm_content", slug(content)))
    if term:
        q.append(("utm_term", slug(term)))
    return urlunsplit((parts.scheme, parts.netloc, parts.path or "/", urlencode(q), parts.fragment))


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build consistent UTM links.")
    ap.add_argument("url", nargs="?")
    ap.add_argument("--source")
    ap.add_argument("--medium")
    ap.add_argument("--campaign")
    ap.add_argument("--content")
    ap.add_argument("--term")
    ap.add_argument("--plan", help="CSV with url,source,medium,campaign,content,term")
    ap.add_argument("--allow-new", action="store_true", help="allow sources and mediums outside the lists")
    a = ap.parse_args(argv)
    try:
        if a.plan:
            w = csv.writer(sys.stdout)
            w.writerow(["url", "source", "medium", "campaign", "content", "term", "tagged_url"])
            with open(a.plan, newline="", encoding="utf-8") as f:
                for row in csv.DictReader(f):
                    tagged = build(row["url"], row["source"], row["medium"], row["campaign"],
                                   row.get("content"), row.get("term"), a.allow_new)
                    w.writerow([row["url"], row["source"], row["medium"], row["campaign"],
                                row.get("content", ""), row.get("term", ""), tagged])
        else:
            if not (a.url and a.source and a.medium and a.campaign):
                ap.error("give a url with --source, --medium and --campaign, or use --plan")
            print(build(a.url, a.source, a.medium, a.campaign, a.content, a.term, a.allow_new))
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
