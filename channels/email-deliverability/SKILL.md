---
name: email-deliverability
description: Set up and check email authentication and sending practice (SPF, DKIM, DMARC, separate cold-sending domains, warm-up and list-provider review queues) so marketing and newsletter email reaches the inbox. Use when campaigns land in spam, a newsletter platform holds campaigns for manual review, a new sending domain is being set up, or before any cold outreach.
---

# Email deliverability

Most deliverability problems are DNS records nobody owns. Fix authentication first, then sending behaviour.

## When to use
- Newsletter or marketing email goes to spam or gets stuck in a platform's review queue.
- A new domain or new sending tool is being added.
- Before cold outreach.

## Inputs
- Who controls DNS for the domain (often IT, not marketing). Get them involved on day one.
- Every service that sends as the domain: workspace mail, newsletter platform, CRM, form tools, ticketing.

## Method
1. **List every sender.** Each needs to be covered by SPF or sign with DKIM, or mail from it will fail DMARC.
2. **SPF: exactly one TXT record** starting `v=spf1`, including each sender, ending in `~all` (or `-all` once you're sure). Two SPF records is an error. Stay under 10 DNS lookups.
3. **DKIM:** turn it on in each sending service and publish the record it gives you. Use 2048-bit keys where offered.
4. **DMARC:** start with `v=DMARC1; p=none; rua=mailto:<reports address>`. Read the reports for 2-4 weeks, fix any sender that fails, then move to `p=quarantine`, later `p=reject`.
5. **Separate cold email from the main domain.** Use a lookalike domain (for example `get<brand>.com`) with its own SPF, DKIM and DMARC, warmed up over 2-4 weeks. If it gets burned, the main domain is untouched.
6. **Newsletter platforms:** authenticate the sender domain inside the platform; new accounts are often held for manual review until authentication passes and early sends look clean.
7. **Sending behaviour:** steady volume, no sudden spikes, a visible unsubscribe link, plain text alongside HTML, few links and images in cold email.
8. **Test** with a seed list across Gmail and Outlook and read the headers: `spf=pass`, `dkim=pass`, `dmarc=pass`.

## Checks before delivery
- [ ] One SPF record covering every sender.
- [ ] DKIM passing for each sender.
- [ ] DMARC published with a reporting address.
- [ ] Header check shows all three passing.
- [ ] Cold sending on its own domain.

## Output format
Sender inventory, DNS records to add (exact values), DMARC policy plan with dates, test results.

## Worked example (anonymised)
A newsletter platform kept holding campaigns for manual review. The domain had SPF for the workspace mail only and no DMARC. IT added the platform to SPF, published its DKIM key and a `p=none` DMARC record. Headers passed all three checks; the review hold cleared after the next sends.

## Related skills
`outreach-list-hygiene`, `content/social-from-newsletter`.
