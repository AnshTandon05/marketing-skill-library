---
name: google-ads-account-audit
description: Audit a Google Ads account that is spending without producing good leads, in a fixed order (conversion actions, match types and search terms, negatives, bidding strategy against its data threshold, budget pacing, then display), and produce a fix list with expected impact. Use when cost per lead jumps, conversions look too good to be true, an account is inherited, or before raising budget.
---

# Google Ads account audit

Audit in the order that decides whether anything else is worth reading. If the conversion data is wrong, every bidding and keyword judgement made on it is wrong too.

## When to use
- An inherited account, or one rebuilt recently.
- Cost per lead spiked, or lead quality dropped while "conversions" rose.
- Before increasing budget.

## Inputs
- Admin or standard access to the account (read-only is enough to audit).
- 60-90 days of data, and the date tracking last changed.
- The CRM or sheet of leads sales actually accepted, to compare against reported conversions.
- Monthly budget ceiling, including tax if the account is prepaid.

## Method
1. **Conversion actions first.**
   - List every conversion action and whether it's Primary.
   - There should be one Primary action for a lead: a form submission confirmed on a thank-you page or by an event that fires only after a successful submit.
   - Check each action's source. A "conversion" firing on page views (for example the About page) inflates numbers and trains bidding on junk. Find when it started and mark all data before the fix as unreliable.
   - Compare reported conversions with accepted leads for the same weeks. A big gap means tracking is wrong, not that sales is slow.
2. **Search terms and match types.**
   - Export the search terms report for 30+ days and run `scripts/search_terms_triage.py`.
   - Broad match on low-volume B2B terms usually leaks into consumer, job-seeker and education queries. Pause it unless it is proven to convert.
   - Give competitor and alternative-brand searches their own ad group and budget. Those searchers are warm; don't block them with account-wide negatives, and don't let them hide inside generic groups.
3. **Negatives.** Build one shared negative list for the account (jobs, free, courses, home use, consumer device words), add campaign-level negatives so ad groups don't compete for each other's terms, and review monthly.
4. **Bidding strategy against data volume.**
   - Smart Bidding needs enough conversions to learn. A common rule of thumb is 30-50 conversions a month per campaign. Below that, manual CPC or Maximize Clicks with tight keywords is usually safer.
   - A full rebuild resets learning. If cost per lead jumped right after a rebuild, that is the likely cause; don't keep restructuring.
5. **Budget pacing.**
   - Daily budget cuts mid-month starve Search first. Check for days with no serving.
   - Prepaid accounts: running out of balance looks like a lead drop. Set a balance alert well above one week of spend.
   - Concentrate budget in the campaign that converts; fold weak campaigns into it rather than splitting thin.
6. **Display and remarketing last.** Check session recordings (for example Microsoft Clarity) for display traffic. Mostly mobile bounces with no scroll means clicks aren't people. At small B2B scale, display rarely produces attributable leads; keep it small and judge it on assisted value.
7. **Tracking template.** One account- or campaign-level template so every click carries UTMs (see `tracking/conversion-tracking-audit`).

## Checks before delivery
- [ ] Each finding has: evidence (screenshot or export), the fix, expected impact, and risk.
- [ ] Unreliable data periods are stated with dates.
- [ ] No change is applied without a checkpoint screenshot before and after.
- [ ] Fixes are ordered: tracking, then waste, then structure, then bidding.

## Output format
| # | Area | Finding | Evidence | Fix | Expected impact | Risk |
|---|---|---|---|---|---|---|

Then: "data reliable from" date, the negative list to add, and the one metric to watch for 30 days.

## Worked example (anonymised)
Inherited B2B account, cost per lead around ₹30,000.
1. Primary conversion fired on About page visits: 466 recorded "conversions" were page views. Replaced with a thank-you-page submit event. Data before the fix marked unreliable.
2. Broad match was serving home Wi-Fi and job queries. Paused broad, added a 25-term shared negative list.
3. Competitor keywords sat in a generic group with spend and no conversions. Moved to a dedicated group with its own budget.
4. Smart Bidding running on ~10 real conversions a month: switched to Maximize Clicks with exact and phrase keywords.
5. A mid-month daily budget cut had stopped Search serving for a week: restored, with a balance alert.
Result over the next quarter: cost per lead down to about ₹10,000 for the target buyer.

## Scripts
- `scripts/search_terms_triage.py`: flags wasted and wrong-intent search terms from an export, with recurring words to consider as phrase negatives. It never changes the account.

## Related skills
`tracking/conversion-tracking-audit`, `tracking/lead-form-hardening`, `chatgpt-ads-test`.
