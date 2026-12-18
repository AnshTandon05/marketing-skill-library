---
name: click-to-whatsapp-ads
description: Set up Meta click-to-WhatsApp ads with an automated qualifying flow, welcome and off-hours replies, lead alerts to whoever actually replies, and a fallback if the number gets restricted. Use when launching or fixing click-to-WhatsApp campaigns, when WhatsApp leads go unanswered, or when a business number's quality rating drops.
---

# Click-to-WhatsApp ads

The ad is the easy part. Leads are lost in the first five minutes of chat, so build the reply path first and make it hard to break.

## When to use
- The audience lives on WhatsApp more than email (common for Indian SMB buyers and resellers).
- Leads from WhatsApp ads sit unanswered or arrive with no context.

## Inputs
- A WhatsApp Business API number on a provider (for example AiSensy, Interakt, Wati).
- The ad account, with the number connected.
- Who replies to WhatsApp leads, in hours and out of hours.
- 3-4 qualifying questions sales needs answered.

## Method
1. **Design the flow before the ad.**
   - Message 1: a one-line welcome and the first question, with reply buttons.
   - 2-3 more questions, buttons only where possible (for example size band, timeline, role).
   - The last message sets expectations: who will contact them and by when.
   - Ask only what sales will use. Every extra question loses people.
2. **Prefer buttons to free text, and don't rely on images being tappable.** On many providers, tapping a card image does nothing; the button is the only reliable action.
3. **Add a welcome auto-reply and an off-hours auto-reply** for people who type instead of tapping, each with a useful link (brochure or landing page).
4. **Route alerts to the person who replies on WhatsApp.** If sales doesn't use WhatsApp, the alert with the captured answers goes to sales by email, and the WhatsApp alert goes to whoever handles chat. Mixing these up is the most common reason leads die.
5. **Log every lead** into the same place as other leads, with source `whatsapp` and the ad's name (see `ops/lead-routing-and-nudges`).
6. **Ad copy:** one hook line, what you do in a few words, and why to tap now. The CTA is the chat, so the ad doesn't need the whole story.
7. **Test the full path from a second phone** before launch: tap the live ad, go through every branch, type a free-text message, message outside hours.
8. **Have a fallback.** If the number is restricted for spam or its quality rating drops, switch the ads' destination to a landing page with a form until it recovers. Cold broadcasts from the same number raise that risk.

## Checks before delivery
- [ ] Every flow branch tested from a second phone.
- [ ] Off-hours reply tested.
- [ ] Alert reaches the right person with the answers included.
- [ ] Lead logged with source and ad name.
- [ ] Fallback landing page ready.

## Output format
Flow diagram or table (message, buttons, next step), auto-reply texts, alert routing, test log, fallback plan.

## Worked example (anonymised)
Flow: "Hi, thanks for tapping. How many stores do you run?" [Under 50] [50-200] [200+] → "When are you looking to change your store network?" [This quarter] [This year] [Just exploring] → "Your role?" [IT] [Operations] [Leadership] → "Thanks. Someone from our team will call you within one working day."

Routing: the WhatsApp alert goes to the marketer who handles chat; the lead with its answers goes by email to the sales caller, who calls rather than chats. Under-50-store leads still get a call: rollouts often start small.

## Related skills
`channels/whatsapp-broadcast-campaign`, `meta-custom-and-lookalike-audiences`, `ops/lead-routing-and-nudges`.
