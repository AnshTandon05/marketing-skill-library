---
name: outreach-list-hygiene
description: Prepare a cold outreach list so it doesn't burn the sending domain, covering dedupe, email verification, catch-all addresses sent last in small daily batches with a bounce stop rule, waves by seniority, and holding unknowns. Use before any cold email or sequence send, when bounce rates rise, or when deciding what to do with catch-all and unverified addresses.
---

# Outreach list hygiene

A sending domain's reputation takes weeks to build and one bad list to damage. Verify, order and pace the list, and keep a written stop rule.

## When to use
- Before the first send of any cold sequence.
- Bounces are above 2-3%, or replies suddenly drop.

## Inputs
- The contact export with email, role bucket and company.
- A verification result per address (from your data tool or a verifier).
- A separate sending domain for cold email (never the main company domain).

## Method
1. **Dedupe** on lowercased email, then on person + company.
2. **Verify every address.** Statuses usually come back as valid, catch-all (the server accepts anything, so the address can't be confirmed), invalid or unknown.
3. **Order by wave.** Wave 1 is the most senior people per company; wave 2 the managers (see `strategy/icp-and-persona-research`).
4. **Send valid addresses first.** Pace daily volume to the domain's age; new domains need warm-up.
5. **Send catch-alls last, in small daily batches,** and stop if bounces rise above your threshold. Never mix them into the first days, when the domain's reputation is most fragile.
6. **Never send to invalid or unknown.** Put them in a hold file. Unknowns can be re-verified later.
7. **Plan the batches** with `scripts/send_batches.py`. It writes one dated file per working day and a hold file. It plans; it never sends.
8. **Log bounces daily** and apply the stop rule without debate.

## Checks before delivery
- [ ] Duplicates removed; counts reported.
- [ ] Every row has a verification status.
- [ ] Catch-alls scheduled after all valid addresses.
- [ ] Stop rule written: the bounce percentage that pauses sending.
- [ ] Sending from a separate domain with SPF, DKIM and DMARC (`email-deliverability`).

## Output format
Counts by status, batch calendar, hold file, stop rule, sending domain.

## Worked example (anonymised)
955 outreach contacts: 468 valid, 264 catch-all, 3 unknown, 220 unverified. Plan: valid addresses over 8 working days at 60 a day, wave 1 first; catch-alls after that at 15 a day, pausing if a day's bounces pass 3%; the 223 unknown and unverified held back. The team later moved the main effort to WhatsApp for this audience and kept email for a smaller verified list.

## Scripts
- `scripts/send_batches.py`: plans dated batches from a verified CSV.

## Related skills
`email-deliverability`, `strategy/icp-and-persona-research`.
