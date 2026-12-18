---
name: lead-form-hardening
description: Harden B2B lead forms against spam and junk leads with a work-email gate, phone length checks, a honeypot, mandatory fields, on-blur validation and the same rules on every form on the page. Use when forms collect spam, personal-email leads that never convert, fake phone numbers, or when different forms on one page behave differently.
---

# Lead form hardening

A form that accepts anything gives sales a list of people to ignore. Add friction where it filters junk, and none where it costs real buyers.

## When to use
- Many leads from free email domains that never answer.
- Bots filling forms.
- Hero, footer and popup forms have drifted apart.

## Inputs
- Every form on the page and where each one submits.
- What sales needs to qualify a lead (often: name, work email, phone, company, a budget or size band).

## Method
1. **Same rules everywhere.** Hero, footer and popup forms share one validation script (`assets/form-guard.js`), so a lead can't get through one form that another would block.
2. **Work email only.** Block free and personal domains (gmail, yahoo, outlook and local ones like rediffmail). Explain in the error: "Please use your work email." Keep a short allow list for real customers who use a personal domain, handled by sales.
3. **Phone with a minimum length** (10 digits for India). Don't over-validate formats; strip spaces and dashes.
4. **A qualifying field that costs nothing to answer,** such as a budget or size band dropdown. It filters tyre-kickers and helps routing.
5. **All fields required,** but keep the form short: 4-6 fields.
6. **A honeypot field:** hidden from people, visible to bots. If filled, drop the submission silently.
7. **Validate on blur,** when the person leaves the field, not on every keystroke, and again on submit. Put the error under the field and link it with `aria-describedby` so screen readers announce it.
8. **Re-check on the server.** Browser checks can be skipped (`apps-script-lead-backend`).

## Checks before delivery
- [ ] Each form tested with: a gmail address, a 6-digit phone, the honeypot filled, an empty field, and a valid lead.
- [ ] Errors show on blur and on submit, and are read by a screen reader.
- [ ] The server rejects the same bad input.
- [ ] A valid test lead arrives with its UTMs.

## Output format
List of forms and their submit targets, the rules applied, test matrix results, and the deployed file names.

## Worked example (anonymised)
A landing page with hero, footer and popup forms received spam and personal-email leads unrelated to the product. After adding the shared guard (work-email gate, 10-digit phone, honeypot, budget dropdown, on-blur errors), spam stopped and leads from free domains dropped to zero. The budget field stayed even when someone suggested removing it to raise volume: the volume it removed was junk.

## Assets
- `assets/form-guard.js`: drop-in validation for any form with `data-lead-form`.

## Related skills
`apps-script-lead-backend`, `conversion-tracking-audit`, `web/static-landing-page`.
