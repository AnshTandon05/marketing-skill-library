---
name: positioning-statement
description: Write or rework a B2B positioning statement that names the buyer's real alternatives, says plainly why you beat each one, and orders the pillars for sign-off. Use when someone asks for positioning, a value proposition, "how do we talk about the product", or when campaign copy keeps coming out generic because nothing upstream has been decided.
---

# Positioning statement

Positioning is a decision, not a paragraph. The output is a short statement plus the choices behind it, so copy for every channel can be written from one source and nobody re-argues it mid-campaign.

## When to use
- A campaign is about to start and nobody can say in one sentence why a buyer should pick you over what they do today.
- Copy drafts keep coming back "safe" or interchangeable with a competitor's.
- The product has changed (new module, new segment) and old messaging no longer fits.

Not for: naming, taglines or brand voice. Do those after this is approved.

## Inputs
- Who buys: segment, company size, the roles involved (see `icp-and-persona-research`).
- Recent wins and losses with the real reason for each. Lost deals are worth more than won ones here.
- What the product does today, from the product team's own material, not marketing pages.
- Price position against each alternative.
- Who signs off, and any claims they have already ruled out.

## Method
1. **List the buyer's alternatives, not your competitors.** A buyer comparing options usually has three or four paths: an incumbent vendor's kit, a telco or reseller bundle, doing it in-house, or doing nothing. Write each as the buyer would describe it.
2. **For each alternative, write how it leaves the buyer holding the problem.** One line each. This is the gap you fill. If you can't write it, that alternative is not beatable on this axis.
3. **Pick the one thing you do that none of them do.** Test it: would a competitor's salesperson dispute it? If not, it isn't a differentiator.
4. **Throw out table stakes.** A guarantee every vendor offers (for example, a standard uptime figure) is not a pillar, however good it sounds. It can appear as proof, never as the lead.
5. **Order three pillars.** The first pillar is what you lead with in every channel. Decide the order explicitly and record why.
6. **Write the statement in five sentences at most:** who it's for, what they're stuck with today, what you do instead, the proof, and what it costs them to switch (ideally: little).
7. **Write two real options when the lead is contested.** For example, one money-led and one capability-led. Same buyer, same proof, different first pillar. Give the approver a choice, not a draft to edit.
8. **Keep a decision log** under the statement: date, decision, who made it, what it overrides.

## Rules that save rework
- Be audacious about what you do better, and exact about what you can prove. "Safe" statements produce copy nobody remembers.
- Money claims are subtle. "Costs less per store" works; "five times cheaper" makes you sound cheap. Put the hard number in the sales conversation, not the ad.
- Never describe the product as something it isn't (for example, don't call a network vendor an internet provider), even if it shortens a sentence.
- A module that is part of the bundle is never called an add-on, and something that isn't live yet is never a pillar.
- Lead with what the buyer is afraid of losing (revenue, uptime, audit findings), not with your architecture.

## Checks before delivery
- [ ] Every alternative has a one-line "leaves you holding" gap.
- [ ] The first pillar survives the "would a competitor dispute it" test.
- [ ] No pillar is a table-stakes guarantee.
- [ ] Every claim is live today and has an owner who confirmed it.
- [ ] The decision log is filled in.
- [ ] Run `ops/brand-guardrails` over the text.

## Output format
```
Positioning: <segment>
Statement (max 5 sentences)
Pillars, in order: 1 / 2 / 3, each with its proof point
Alternatives and their gap (table)
Words we use / words we never use
Open questions for the approver
Decision log
```

## Worked example (anonymised)
Lumio sells managed store networking to retail chains.

| Alternative | How it leaves the chain holding the problem |
|---|---|
| Firewall vendor's appliances | Chain buys boxes and licences per store, then needs its own engineers to run them |
| Telco bundle | One link per store; when it drops, the telco blames the store's equipment |
| Local ISP routers | Cheap, unmanaged; nobody knows a store is down until the till stops |

First draft led with price. The approver said "we can't run on being cheap", so two options went up:
- **Option 1, money and responsibility:** Lumio runs every store's network, replaces devices, and costs less per store. Pillars: price, Lumio runs it, AI console.
- **Option 2, the console:** the AI console sees every device in every store, down to the card machine that went offline, before the store calls. Pillars: console, Lumio runs it, price.

Decision: both angles go into ads; option 2 leads for operations buyers, option 1 for IT and finance. The standard 99.9% uptime figure stays as proof, never as the headline.

## Related skills
`icp-and-persona-research`, `messaging-map`, `pilot-and-offer-design`, `ops/brand-guardrails`.
