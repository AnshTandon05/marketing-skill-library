---
name: ai-deck-stylesheet
description: Write a design stylesheet prompt (tokens, slide archetypes and layout rules) so AI-generated presentation decks follow one visual system while the copy stays exactly as written, with a check that no words changed. Use when AI tools produce decks that look different every time, look boring and minimal, or quietly rewrite the text.
---

# AI deck stylesheet

Ask an AI tool to "make this deck look good" and you get a different look every time, usually plain, often with your words changed. A stylesheet prompt fixes the look and forbids touching the copy.

## When to use
- Teams generate decks with AI tools and each one looks different.
- AI-made decks come out as white slides with bullet points.
- Copy changes between the draft and the "designed" deck.

## Inputs
- Brand tokens: colours, fonts, spacing, logo rules.
- 3-5 slides people liked, as references.
- The kinds of slides you actually make (title, problem, stats, comparison, quote, architecture, timeline, CTA).

## Method
1. **Write tokens** as CSS custom properties: colours with roles (background, surface, ink, accent, status), type scale, spacing scale, radius. Roles, not just hex codes, so the model knows what each colour is for.
2. **Define 8-12 slide archetypes,** each with a layout rule. Example: "Stat slide: one number at display size, one line of context under it, source in small type, nothing else." Variety across archetypes is what stops the boring look.
3. **Set rules for picking archetypes:** a section's content decides its archetype; no more than two plain-text slides in a row; every third slide has a visual element (diagram, big number, image).
4. **Lock the copy.** The prompt says: use every word of the given text exactly; don't add, remove, shorten or reorder; if text doesn't fit, choose a different archetype, don't edit the words.
5. **Give the output format:** usually one HTML file, one `<section>` per slide at 16:9, so it renders in a browser and converts to PDF or PowerPoint.
6. **Check the copy didn't change:** extract the text from the output and diff it against the input (`assets/copy_diff.py`). Any difference fails the deck.
7. **Iterate the stylesheet, not the deck.** When a deck looks wrong, fix the rule that allowed it, so the next deck is right too.

## Checks before delivery
- [ ] The copy diff is empty.
- [ ] At least four different archetypes used in a 10-slide deck.
- [ ] Colours used only for their roles (status colours only for status).
- [ ] Renders at 16:9 without overflow.

## Output format
`stylesheet-prompt.md` (tokens, archetypes, rules, copy lock), a sample deck, and the diff check.

## Worked example (anonymised)
A company's AI-made decks came out minimal and inconsistent, and sometimes reworded the founder's text. The new stylesheet prompt defined ten archetypes (title, problem, big stat, three-up, comparison, quote, architecture, timeline, proof logos, CTA), role-based tokens and a strict copy lock. Decks from three different people now look like the same company, and the diff check catches any edited word.

## Assets
- `assets/copy_diff.py`: compare the words in the source text with the words in an HTML deck.

## Related skills
`datasheet-system`, `partner-collateral`.
