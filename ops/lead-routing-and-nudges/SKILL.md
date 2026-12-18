---
name: lead-routing-and-nudges
description: Set up lead routing for a small B2B team, with every channel landing in one status-first board, arrival alerts to the right owner, nudges when a lead sits untouched, test leads kept out, and meetings booked as the quality measure. Use when leads from several channels get lost, nobody knows who owns a lead, follow-up is slow, or leadership asks for a weekly lead report.
---

# Lead routing and nudges

Leads rarely die because nobody wanted them. They die because they landed in an inbox nobody checked, or with the wrong person. Route them to one place, alert the right person, and nudge when nothing happens.

## When to use
- Leads arrive from forms, WhatsApp, ads, events and email, and live in different places.
- Sales follow-up takes days.
- Leadership wants a weekly view of leads, cost and meetings.

## Inputs
- Every lead source and how it delivers (webhook, sheet, email).
- Who handles which kind of lead, and on which channel they actually work.
- The stages sales uses.

## Method
1. **One board.** Every source writes to one place (a sheet, a CRM, or a small lead board) with: arrival date, source and campaign, company, contact, requirement, owner, status, last activity date, notes.
2. **Status first.** The board's main view shows status and days since last activity; details open on click. A change log records who changed what.
3. **Alert on arrival** to the owner, with the lead's answers in the alert so they can act without opening anything.
4. **Route by how people work.** If the sales caller doesn't use WhatsApp, WhatsApp leads still go to them by email with the captured answers, and the WhatsApp conversation stays with whoever handles chat.
5. **Nudge on silence.** If a lead has no activity for N working days (2 is a good start), remind the owner; after another N, copy their manager.
6. **Keep test leads out.** Mark test submissions at the source (`tracking/apps-script-lead-backend`) and never alert or nudge on them.
7. **Measure quality by meetings booked,** recorded by sales on the lead, rather than by form fills. It's the first number that sales and marketing agree on.
8. **Weekly report** per campaign: spend, leads, cost per lead, qualified leads, cost per qualified lead, meetings, opportunities.

## Checks before delivery
- [ ] A test lead from each source lands on the board and alerts nobody.
- [ ] A real-looking lead alerts the right owner with its answers.
- [ ] A lead left untouched triggers the nudge.
- [ ] Every user can see and update status.

## Output format
Source map (source → board → owner → alert channel), stage definitions, nudge rules, weekly report template.

## Worked example (anonymised)
A five-person team had leads in a form plugin, a sheet and a WhatsApp inbox. A small lead board now ingests all three, emails the owner and the CEO on arrival, and nudges after two quiet days. It later grew into the company's CRM for deals and tenders, with stages, next action and win percentage, and logs emails copied to a CRM address on the matching deal. The weekly scorecard to the CEO reports meetings booked per campaign.

## Related skills
`tracking/apps-script-lead-backend`, `paid/click-to-whatsapp-ads`, `tracking/conversion-tracking-audit`.
