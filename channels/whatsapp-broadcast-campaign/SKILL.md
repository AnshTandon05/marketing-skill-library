---
name: whatsapp-broadcast-campaign
description: Plan and run a WhatsApp Business broadcast campaign to an opted-in B2B list, with a three-touch sequence, two A/B arms (stay in chat or go to a landing page), button-only cards, clean lists and clear lead definitions. Use for reseller or partner outreach on WhatsApp, broadcast templates, carousel campaigns, or when WhatsApp sends get low replies or quality warnings.
---

# WhatsApp broadcast campaign

WhatsApp reaches people email doesn't, especially resellers and SMB owners in India. It also punishes spammy sending fast. Clean lists, approved templates and a clear next step per message keep both the replies and the number alive.

## When to use
- The audience answers WhatsApp faster than email or calls (ask sales).
- You have consent or an existing business relationship with the contacts.

## Inputs
- The contact list with consent source.
- A WhatsApp Business API provider and an approved sender number.
- Message templates (submitted for approval in advance; approval can take a day).
- The offer and what counts as a lead.

## Method
1. **Clean the list** with `scripts/whatsapp_list_clean.py`: normalise numbers, drop landlines, fakes, duplicates and opt-outs. Keep the rejects file for the record.
2. **Plan three touches,** each with one angle and one visual (see `strategy/competitive-displacement-campaign`): the moment, what's in it for them, proof. Space them 3-5 days apart.
3. **Use carousel cards with buttons.** Card images often aren't tappable; the button is the only action you can count on. One clear button per card ("Send me the datasheet", "Tell me about partner benefits").
4. **Split into two arms** if you don't know which conversion works:
   - Arm A stays in chat: quick-reply buttons, the datasheet or answer sent in chat, a rep follows up.
   - Arm B goes to a landing page: a meeting-booking link as the main action, a pre-filled WhatsApp link as backup, and a remarketing tag for people who bounce.
   - Both arms send the same follow-up asset so the test compares the path, not the content.
5. **Define leads before sending:** a button tap is a lead; a tap followed by a rep conversation or a confirmed meeting is qualified. A self-booked meeting counts only after a rep confirms it.
6. **Set up auto-replies** for "Book a meeting" (thanks, booking link, "a person will call to confirm") and for free-text replies.
7. **Watch the number's quality rating** after each send. If it drops, slow down, tighten the list, and don't add cold contacts.
8. **Report per touch and per arm:** delivered, read, button taps, qualified, meetings.

## Checks before delivery
- [ ] List cleaned and opt-outs removed.
- [ ] Templates approved; test sent to two internal phones.
- [ ] Every button tested.
- [ ] Lead definitions written into the report sheet.
- [ ] No margin numbers or unapproved incentives in message copy.

## Output format
Touch plan table (touch, date, angle, visual, template name, buttons, arm), auto-reply texts, lead definitions, results table per touch and arm.

## Worked example (anonymised)
A reseller programme sent three carousel touches to about 5,000 system integrators: hourglass (renewal window), coins (partner benefits), trophy (a 3,000-device customer reference). Arm A asked for the datasheet in chat; arm B sent people to a partner page with a booking link. The first send was read by 75% of recipients and 173 integrators joined the partner programme.

## Scripts
- `scripts/whatsapp_list_clean.py`: normalises Indian numbers to +91, flags invalid and landline numbers, removes duplicates and opt-outs.

## Related skills
`strategy/competitive-displacement-campaign`, `paid/click-to-whatsapp-ads`, `enablement/partner-collateral`.
