---
name: ad-creative-brief
description: Brief static ad creatives that pass the 3-second test, with one object per ad, AI-generated backgrounds that carry no text, type set by hand, a descriptor that says what the company does, and every size each channel needs. Use when planning ad images for Meta, LinkedIn, display or WhatsApp, when ads look like generic AI art, or when people who've never heard of the brand don't get the ad.
---

# Ad creative brief

Someone scrolling will give the ad about three seconds. In that time a stranger must learn what you do and why it matters to them. Everything in this brief serves that.

## When to use
- A new set of static ads is needed.
- Existing ads get impressions but no clicks, or feedback says they "could be anyone's".

## Inputs
- The message map row for the audience (`strategy/messaging-map`).
- The channels and their required sizes.
- Reference images of styles that have worked for you before.

## Method
1. **Write the image copy first.**
   - A headline of 4-8 words that states the consequence, for example "A store offline is a store not selling."
   - A descriptor line saying what you are: "Brand · What you do for whom".
   - One proof line at most.
   - No paragraphs on the image.
2. **Run the 3-second test** on the copy: show it to someone outside the company for three seconds. Can they say what you do and why it matters? If not, rewrite before designing.
3. **One object per ad.** A single object that stands for the message (a scale for cost, a row of bulbs with one unlit for a failed device, a parachute for safety). Each ad in a set gets a different object and a different base or platform; reusing them looks lazy.
4. **Avoid literal scenes.** Photos of offices and people pointing at screens get ignored. A single stylised object on a plain, rich colour field works better. Keep the style consistent across the set (for example isometric only).
5. **Generate the background without text.** Give the image model your reference images as inspiration and ask for the object and background only, no words. Models render text badly.
6. **Set the type by hand** in a design tool, in a bold display face with a clean text face. Keep text on one side, the object on the other.
7. **List every size per channel** in the handoff: for example 1080×1080 and 1080×1350 for feed, 1080×1920 for stories and reels. Give no design instructions beyond sizes and references; let the designer or model design.
8. **Money stays subtle on images.** Say "less per store", not a multiplier.

## Checks before delivery
- [ ] 3-second test passed by someone outside the company.
- [ ] Descriptor line present on every ad.
- [ ] Each ad has a unique object and base.
- [ ] No text generated inside the AI image.
- [ ] Every channel size listed.
- [ ] Copy passes `ops/brand-guardrails`.

## Output format
| Ad | Audience | Headline | Descriptor | Proof | Object | Sizes |
|---|---|---|---|---|---|---|

Plus reference images and the prompt sent to the image model.

## Worked example (anonymised)
Five launch ads from a planned twelve: A1 core message ("A store offline is a store not selling.", closed shop object), O1 console ("See every device in every store", 3D console screen), B1 pilot offer (parachute with parcel), B2 proof (chat window showing a resolved alert), W1 WhatsApp ad (speech bubble). Earlier tries with photorealistic bulbs and bright backgrounds were dropped as generic; a single soft 3D object on a one-colour gradient, with bold type on the other side, tested best.

## Related skills
`strategy/messaging-map`, `meta-custom-and-lookalike-audiences`, `ops/brand-guardrails`.
