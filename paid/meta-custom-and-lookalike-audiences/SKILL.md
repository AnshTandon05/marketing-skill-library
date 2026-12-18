---
name: meta-custom-and-lookalike-audiences
description: Build a Meta custom audience from a B2B contact database and a lookalike from it, with phone and email cleaning, exclusions, honest match-rate expectations and naming, without creating campaigns or spending money. Use when running Meta or Instagram ads to a known account list, retargeting a prospect database, or when an uploaded audience shows as too small.
---

# Meta custom and lookalike audiences

B2B lists match poorly on Meta because people sign up with personal emails and phones. Plan for that, clean hard, and use the lookalike for reach.

## When to use
- You have a prospect database and want ads seen by those people.
- An uploaded list shows "below 1,000" and you need to know what to do next.

## Inputs
- The database export with first name, last name, email, phone, company, country.
- An exclusion list: current customers in active deals, strategic accounts handled by leadership, opt-outs.
- Access to the ad account's Audiences (advertiser access is enough; no billing needed).

## Method
1. **Clean phones.** Normalise to E.164 and drop invalids with `channels/whatsapp-broadcast-campaign/scripts/whatsapp_list_clean.py`. Phones match better than work emails on Meta, so revealing mobile numbers in your data tool is often the best money spent.
2. **Keep every identifier.** Upload email, phone, first and last name, city and country in separate columns. More keys raise match rate.
3. **Remove exclusions before upload,** not after. Strategic accounts and live deals should never see cold ads.
4. **Upload with a clear name:** `<segment> – <source> – <yyyy-mm>`. Meta hashes the data on upload; keep the raw file out of shared drives.
5. **Expect a low match.** For B2B lists, 10-30% is normal. If Meta shows the audience as "below 1,000", it still works for delivery at small budgets; it is just too small to report on reliably.
6. **Create a 1% lookalike** in the target country from the custom audience: `<segment> – LAL 1% <country>`. That is where most reach will come from.
7. **Stop there.** Audience building doesn't create campaigns, ad sets or budgets. Those are separate, approved steps.
8. **Refresh monthly** as the database grows, and add an exclusion audience of people who already converted.

## Checks before delivery
- [ ] Row counts: original, after cleaning, after exclusions, uploaded.
- [ ] Phone coverage percentage reported.
- [ ] Exclusions applied and listed.
- [ ] Names follow the convention.
- [ ] No campaigns or budgets created.

## Output format
Short report: rows in, rows uploaded, phones included, Meta's displayed size, lookalike created, exclusions, next refresh date.

## Worked example (anonymised)
2,789 contacts in, 21 strategic contacts removed, 2,768 uploaded with 611 phones. Meta showed the custom audience as below 1,000 after matching. A 1% India lookalike was created from it. Phones for the remaining 2,000 rows were then revealed (about 80% hit rate in a 20-row test) to lift the match.

## Related skills
`strategy/icp-and-persona-research`, `ad-creative-brief`, `click-to-whatsapp-ads`.
