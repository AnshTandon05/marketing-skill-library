---
name: datasheet-system
description: Build or rebuild a family of product datasheets on one template (fixed sections, minimum type size, spec tables, certification badges, claim sign-off and version control) so every sheet reads the same and nothing unapproved ships. Use when datasheets are inconsistent, outdated or hard to read, when a new product needs a datasheet, or when sales sends sheets nobody approved.
---

# Datasheet system

Datasheets are read by the most sceptical person in the buying committee, often printed, often weeks later. Consistency and accuracy matter more than design flair.

## When to use
- Several products have sheets that all look and read differently.
- A product changed and the sheet didn't.
- Small type and dense tables make sheets hard to read.

## Inputs
- The product team's current spec source (not old sheets).
- Certifications and compliance marks you're allowed to show.
- The brand stylesheet.
- Who signs off technical claims.

## Method
1. **Fix the section order** for every sheet: product name and one-line purpose, who it's for, key capabilities (4-6), specifications table, ordering or model options, certifications, contact.
2. **Set a minimum body size of 11pt** for print. Shrinking type to fit is not allowed; cut words instead.
3. **Write capabilities as outcomes with the spec beside them:** "Switches to the backup link in under a second (sub-second path steering)".
4. **Spec tables** with consistent units and labels across every sheet. Use the same row order across the family so products can be compared side by side.
5. **Certification badges** only for certifications the company actually holds, from the official artwork.
6. **Tiering honesty:** never let an entry product's sheet borrow the flagship's features.
7. **Sign-off:** the product team approves every number and capability line. Record who and when in the file's metadata or footer.
8. **Version and date** every sheet in the footer (`v2.1, Jan 2027`). Keep the source file and export a PDF.
9. **Delivery:** decide how sheets reach buyers. Sending them through a person (not as an automatic attachment) means every sheet comes with a conversation.

## Checks before delivery
- [ ] Section order identical across the family.
- [ ] No body text under 11pt.
- [ ] Every spec traced to the product source.
- [ ] Sign-off recorded; version and date in the footer.
- [ ] Copy passes `ops/brand-guardrails`.

## Output format
Template file, one source file and PDF per product, a sign-off log, and a short guide for adding a new product.

## Worked example (anonymised)
Four sheets (a hub appliance, an edge device, a controller and an orchestrator) were rebuilt on one template: body type raised to 11pt, ISO badges added from official artwork, spec tables aligned to the same rows, and capability lines rewritten as outcome plus spec. Two capability claims the product team couldn't confirm were removed.

## Related skills
`partner-collateral`, `ai-deck-stylesheet`, `ops/brand-guardrails`.
