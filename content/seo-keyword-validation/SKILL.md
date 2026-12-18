---
name: seo-keyword-validation
description: Validate a draft against its keyword map with a script that checks primary keyword frequency, secondary and related-term coverage, title tag and meta description length, and internal links. Use as the final SEO gate before publishing an article or landing page, or to check an existing page before a refresh.
---

# SEO keyword validation

A repeatable check that takes the opinion out of "is this optimised". It doesn't write content; it tells you what's missing or overdone.

## When to use
- The last step before a draft goes to sign-off (Mode 5 in `content-pipeline`).
- Auditing an existing page for a refresh.

## Inputs
- The draft as Markdown or HTML.
- The keyword map: one primary keyword, 2-4 secondaries, 5-10 related terms.
- The planned title tag and meta description.
- Your domain, so absolute links to your site count as internal.

## Method
1. **Run the script:**
   ```
   python scripts/keyword_check.py draft.md --primary "<primary>" \
     --secondary "<s1>" "<s2>" --lsi "<t1>" "<t2>" "<t3>" \
     --title "<title tag>" --meta "<meta description>" --site yourdomain.com
   ```
2. **Fix FAIL lines first:**
   - Primary keyword outside 4-5 times: add it to a heading and the first 100 words, or cut repeats. Never force it into awkward sentences.
   - Title over 60 characters, or meta outside 100-155.
   - Fewer than 3 unique internal links, a target linked twice, or "click here" anchors.
3. **Then the WARN lines:** related terms under 60% coverage usually means a missing subtopic, not missing words.
4. **Re-run until it passes,** and attach the output to the draft.

The 4-5 frequency suits articles of about 1,200-2,000 words. Adjust with `--primary-min` and `--primary-max` for longer or shorter pieces.

## Checks before delivery
- [ ] Script exits 0.
- [ ] Primary keyword in the title, H1 and first paragraph.
- [ ] Output attached to the draft.

## Output format
The script's report, plus a one-line note for any accepted WARN.

## Worked example
```
Words: 1642
  PASS  primary keyword: "5g wan architecture" appears 5x (target 4-5)
  PASS  secondary keyword: "private 5g" appears 2x
  WARN  related terms: 4/6 present; missing: slicing, latency budget
  PASS  title tag: 52 characters (60 or fewer)
  PASS  meta description: 138 characters (100-155)
  PASS  internal links: 4 unique (at least 3)
  PASS  no repeated link targets: none
  PASS  descriptive anchors: all descriptive
Result: ready for sign-off
```

## Scripts
- `scripts/keyword_check.py`: the checker. Exit code 1 on any FAIL, so it can gate a pipeline.

## Related skills
`content-pipeline`, `web/technical-seo-cleanup`.
