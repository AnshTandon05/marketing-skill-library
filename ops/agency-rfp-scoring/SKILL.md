---
name: agency-rfp-scoring
description: Compare agency or vendor proposals with weighted criteria agreed before reading them, a 1-5 score per criterion that must cite evidence from the proposal, and a script that ranks them and flags the weakest area of each. Use when choosing a branding, content, performance or development agency, comparing freelancer proposals, or writing a recommendation for leadership.
---

# Agency RFP scoring

The proposal with the nicest deck often wins by default. Agreeing the criteria first and requiring evidence for every score makes the choice defensible.

## When to use
- Two or more agencies or freelancers are bidding.
- Leadership wants a recommendation, not a pile of PDFs.

## Inputs
- The brief the agencies responded to.
- The proposals, case studies and any call notes.
- Who decides, and their non-negotiables (budget ceiling, start date).

## Method
1. **Set criteria and weights before reading** anything. Weights add to 100. A good default for content and branding work:
   - Voice authenticity 25: can they write like the person or brand, not like an agency?
   - Relevant proof 20: work for similar companies or audiences, with results.
   - Technical fluency 20: do they understand the product well enough to avoid errors?
   - Team and ownership 15: who actually does the work, and who's accountable?
   - Process and cadence 20: how work moves from brief to approval, how often, how revisions work.
2. **Score 1-5 per criterion with evidence** quoted or pointed to in the proposal. "4: two sample posts read like the founder; links provided." No evidence, no score.
3. **Apply hard filters separately** (budget, timeline, conflicts). Don't fold them into the score.
4. **Run `scripts/rfp_score.py`** for the ranking, and use `--markdown` for a table to share.
5. **Look at the weakest criterion of the top two.** That's what to test in a paid trial or ask about in a final call.
6. **Recommend one,** with the main risk and how to manage it.

## Checks before delivery
- [ ] Weights agreed before scoring, and add to 100.
- [ ] Every score has evidence.
- [ ] Hard filters applied and listed.
- [ ] Recommendation names its main risk.

## Output format
Criteria and weights, ranking table, evidence notes per vendor, recommendation with risk and next step.

## Worked example (anonymised)
Six agencies bid on founder branding for two co-founders. Weights as above. The highest-scoring agency was strongest on voice (sample posts sounded like a founder) but weakest on process (no clear approval cadence). Recommendation: a one-month paid trial with an agreed weekly cadence before a retainer.

## Scripts and assets
- `scripts/rfp_score.py`: weighted ranking, rejects scores without evidence.
- `assets/scores-template.csv`: the input format.

## Related skills
`content/founder-linkedin-voice`.
