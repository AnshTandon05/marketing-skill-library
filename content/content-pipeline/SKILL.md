---
name: content-pipeline
description: Produce technical B2B articles through five gated modes (outline, research, section-by-section drafting, technical review by an expert persona with red, yellow and green flags, then SEO validation), so nothing reaches sign-off with unverified claims or keyword gaps. Use for blog series, long-form technical content, or when a writer or associate needs a repeatable process with Claude.
---

# Content pipeline

Five modes, each with its own job and its own exit gate. A draft moves forward only when its gate is clear. This is how one marketer can review a series written by an associate without rewriting it.

## When to use
- A series of technical articles needs to ship on a schedule.
- Drafts come back with claims nobody checked, or SEO is bolted on at the end.

## Inputs
- The approved topic list with a primary keyword per topic.
- Product facts and their tiers (which product does what; never give a premium product's features to an entry one).
- Approved external sources and how each may be cited.
- Standing rules: competitor naming, required closing sections, house style.

## Method
**Mode 1: Outline.** Title options, the reader's question, H2 and H3 structure, where each internal link and case study goes. Gate: the outline answers the reader's question without the article.

**Mode 2: Research.** Collect sources for every factual claim and number. Each gets a line in a source block: claim, source, date, exact scope. Gate: no number without a source; each source used only for what it actually covers (a standard on one-way voice delay doesn't cover jitter).

**Mode 3: Draft, section by section.** Write one section, get feedback, then the next. Gate: every section approved.

**Mode 4: Technical review.** Review the full draft as a named senior expert persona (for example a network architect who distrusts vendor claims). Flag each issue:
- 🔴 Must fix: wrong, unproven or overclaimed. Blocks Mode 5.
- 🟡 Should improve: vague, weak or missing nuance.
- 🟢 Missed angle: a place the product honestly fits and isn't mentioned.
Also check for copy-paste damage: the first letters of sentences after citations sometimes drop during edits.
Gate: zero 🔴.

**Mode 5: SEO validation.** Run `seo-keyword-validation` (primary keyword 4-5 times, secondaries present, related terms covered, title 60 characters or fewer, meta 100-155, at least 3 unique internal links with descriptive anchors). Gate: script passes.

## Standing rules (adapt to your house style)
- No competitor names; say "traditional vendors" or "legacy approaches".
- End with a short "why us" section and five FAQs.
- Never claim a capability that isn't documented.
- Don't reuse a case study already used in the series.

## Checks before delivery
- [ ] Source block attached, one line per claim.
- [ ] Mode 4 has no open 🔴.
- [ ] Mode 5 script output attached.
- [ ] Banned-phrase check clean (`ops/brand-guardrails`).

## Output format
The draft, then: source block, Mode 4 flag list with resolutions, Mode 5 report, internal link list.

## Worked example (anonymised)
A ten-article series on enterprise networking. Article 4's Mode 4 pass raised a 🔴 on "sub-second failover for every product", because the entry product doesn't do that; the line was scoped to the flagship. A 🟢 flagged that the dual-SIM product fitted the remote-sites section. Mode 5 found the primary keyword 7 times; two were cut. Eight of ten articles shipped publish-ready before internal links were added in the CMS.

## Related skills
`seo-keyword-validation`, `social-from-newsletter`, `youtube-shorts-script`, `ops/brand-guardrails`.
