---
name: conversion-tracking-audit
description: Audit and fix lead tracking from ad click to CRM row, covering tag manager cleanup, a single primary conversion, UTM and click-ID capture into the lead record, a consistent UTM naming scheme and a dated "data reliable from" line. Use when ad platforms and the CRM disagree on lead counts, after inheriting a site or agency setup, or before judging any channel's performance.
---

# Conversion tracking audit

If you can't follow one lead from the click to the row in your lead sheet, every channel report is a guess. This skill makes that path work, then writes down from which date the numbers can be trusted.

## When to use
- Platform conversions and real leads don't match.
- A previous agency set up the tags.
- Before deciding to cut or scale a channel.

## Inputs
- Tag manager access (for example Google Tag Manager), the site, and each ad platform.
- The lead store (form plugin entries, sheet or CRM).
- A browser with no tracker blocking for testing. Privacy browsers such as Brave block tags by default and make working tags look broken; test in Chrome with Tag Assistant.

## Method
1. **Inventory every tag.** List tags, triggers and which account each sends to. Delete tags for old or deprecated ad accounts. Publish a clean, named version.
2. **One primary conversion per platform:** a lead submit that fires only after a successful submission (thank-you page or a success event). Everything else (page views, scrolls, clicks) is secondary or removed.
3. **Capture UTMs and click IDs into the lead record.** The form must store `utm_source`, `utm_medium`, `utm_campaign`, `utm_content`, `utm_term`, plus `gclid`, `gbraid`, `wbraid` and `fbclid` when present. Persist them in a first-party cookie or localStorage so they survive moving between pages.
4. **Tag every paid link.** Use a tracking template at the account or campaign level for search, and `scripts/utm_builder.py` for everything else, so names stay consistent and lowercase.
5. **Test the whole path.** Click a real ad (or a tagged link), submit a test lead, and confirm: the platform shows the conversion, the lead row has the UTMs and click ID, and the test lead is flagged as a test.
6. **Write the "data reliable from" date** in the reporting sheet. Data before it is not used for decisions.

## Checks before delivery
- [ ] Old tags removed; tag manager version published with a note.
- [ ] Exactly one primary lead conversion per platform.
- [ ] A test lead shows UTMs and a click ID in the lead store.
- [ ] Tested in a browser without blocking.
- [ ] "Data reliable from" date written down.

## Output format
Tag inventory (before and after), conversion action table, test log with screenshots, UTM naming rules, reliable-from date.

## Worked example (anonymised)
A site had tags for an old agency's ad account still firing, and the primary conversion counted About page visits. Old tags were deleted and a clean container published. The primary conversion became the thank-you page after a successful submit. A UTM plugin and hidden fields started writing UTMs, gclid and gbraid into the lead sheet. From that date on, campaign-level lead counts matched the sheet within one or two leads a month.

## Scripts
- `scripts/utm_builder.py`: builds tagged links from a CSV plan, enforces lowercase hyphenated names and an allowed list of sources and mediums.

## Related skills
`lead-form-hardening`, `apps-script-lead-backend`, `paid/google-ads-account-audit`.
