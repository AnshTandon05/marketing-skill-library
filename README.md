# Marketing skill library

30 Claude skills for B2B marketing, from positioning to the form on the landing page. Each one is a working method with inputs, steps, checks before delivery, an output format and a worked example, plus a script wherever a step is mechanical.

They were written from real campaigns run by a one-person marketing team at a B2B networking company in India: paid search, Meta and WhatsApp, partner programmes, technical content, landing pages and lead operations. Names and numbers in the examples are changed or anonymised.

## The skills

| Group | Skill | What it does | Scripts and assets |
|---|---|---|---|
| Strategy | [positioning-statement](strategy/positioning-statement/SKILL.md) | Name the buyer's real alternatives, why you beat each, and the pillar order, with a decision log |  |
| Strategy | [icp-and-persona-research](strategy/icp-and-persona-research/SKILL.md) | Build the ICP from won and lost deals; role buckets, waves and a data-credit budget |  |
| Strategy | [messaging-map](strategy/messaging-map/SKILL.md) | Which pillar each buyer role hears first, with proof and objection answers |  |
| Strategy | [competitive-displacement-campaign](strategy/competitive-displacement-campaign/SKILL.md) | Sales-validated "replace" or "add alongside" frame and a three-touch sequence |  |
| Strategy | [pilot-and-offer-design](strategy/pilot-and-offer-design/SKILL.md) | A small pilot with agreed success criteria and a walk-away promise |  |
| Paid media | [ad-creative-brief](paid/ad-creative-brief/SKILL.md) | 3-second test, one object per ad, text-free AI backgrounds, type set by hand |  |
| Paid media | [chatgpt-ads-test](paid/chatgpt-ads-test/SKILL.md) | A time-boxed test on a new ad platform with criteria and a pause rule set before launch |  |
| Paid media | [click-to-whatsapp-ads](paid/click-to-whatsapp-ads/SKILL.md) | Qualifying chat flow, auto-replies, alerts to whoever replies, and a fallback |  |
| Paid media | [google-ads-account-audit](paid/google-ads-account-audit/SKILL.md) | Audit in order: conversions, search terms, negatives, bidding, pacing, display | `search_terms_triage.py` |
| Paid media | [meta-custom-and-lookalike-audiences](paid/meta-custom-and-lookalike-audiences/SKILL.md) | Custom and 1% lookalike audiences from a B2B database, with honest match expectations |  |
| Tracking | [apps-script-lead-backend](tracking/apps-script-lead-backend/SKILL.md) | A free form backend on Google Sheets that validates on the server and separates tests | `Code.gs` |
| Tracking | [conversion-tracking-audit](tracking/conversion-tracking-audit/SKILL.md) | One primary conversion, UTMs and click IDs in every lead row, a reliable-from date | `utm_builder.py` |
| Tracking | [lead-form-hardening](tracking/lead-form-hardening/SKILL.md) | Work-email gate, phone check, honeypot and on-blur errors on every form | `form-guard.js` |
| Channels | [email-deliverability](channels/email-deliverability/SKILL.md) | SPF, DKIM, DMARC and a separate domain for cold email |  |
| Channels | [outreach-list-hygiene](channels/outreach-list-hygiene/SKILL.md) | Verify, send valid first and catch-alls last in small batches, with a stop rule | `send_batches.py` |
| Channels | [whatsapp-broadcast-campaign](channels/whatsapp-broadcast-campaign/SKILL.md) | Three touches, two A/B arms, button-only cards and clean lists | `whatsapp_list_clean.py` |
| Content | [content-pipeline](content/content-pipeline/SKILL.md) | Five gated modes: outline, research, draft, expert review, SEO check |  |
| Content | [founder-linkedin-voice](content/founder-linkedin-voice/SKILL.md) | A voice card per founder, hook-first posts and a three-week calendar |  |
| Content | [seo-keyword-validation](content/seo-keyword-validation/SKILL.md) | Keyword frequency, related terms, title and meta length, internal links | `keyword_check.py` |
| Content | [social-from-newsletter](content/social-from-newsletter/SKILL.md) | Posts that tease the issue, with a standalone fact first and one CTA |  |
| Content | [youtube-shorts-script](content/youtube-shorts-script/SKILL.md) | 45-60 seconds, hook first, one idea, credible to engineers |  |
| Web | [pagespeed-fixes](web/pagespeed-fixes/SKILL.md) | Fonts, CSS, caching, scripts, images, measured one change at a time |  |
| Web | [static-landing-page](web/static-landing-page/SKILL.md) | Static HTML at a clean CMS URL, deployed with backup, hash check and cache purge | `safe_replace.py`, `htaccess-snippet.txt` |
| Web | [technical-seo-cleanup](web/technical-seo-cleanup/SKILL.md) | Noindex mistakes, redirects, crawl waste, canonicals and sitemaps |  |
| Sales enablement | [ai-deck-stylesheet](enablement/ai-deck-stylesheet/SKILL.md) | A stylesheet prompt that fixes the look of AI decks and locks the copy | `copy_diff.py` |
| Sales enablement | [datasheet-system](enablement/datasheet-system/SKILL.md) | One template, 11pt minimum, verified specs and versioned sign-off |  |
| Sales enablement | [partner-collateral](enablement/partner-collateral/SKILL.md) | Customer-facing and partner-facing kits, verified comparisons, no margins in writing |  |
| Operations | [agency-rfp-scoring](ops/agency-rfp-scoring/SKILL.md) | Weighted criteria set before reading, scores that must cite evidence | `rfp_score.py`, `scores-template.csv` |
| Operations | [brand-guardrails](ops/brand-guardrails/SKILL.md) | Scan copy for banned words, em dashes, exclamation marks and claims needing sign-off | `banned_phrases.py`, `rules.example.json` |
| Operations | [lead-routing-and-nudges](ops/lead-routing-and-nudges/SKILL.md) | One status-first board, alerts, nudges on silence, meetings as the quality metric |  |

## Install

**claude.ai.** Download a skill's zip from [Releases](../../releases) (or build them with `python tools/package.py`, which writes `dist/<skill>.zip`). In Claude, open the Skills section of your settings, upload the zip and turn the skill on. Upload only the skills you'll use; Claude picks the right one from its description.

**Claude Code.** Clone the repo and run the installer from your project folder. It copies skills into `.claude/skills/` (or use `--target ~/.claude/skills` for every project):

```bash
git clone --recurse-submodules https://github.com/AnshTandon05/marketing-skill-library
python marketing-skill-library/tools/install.py                         # this library
python marketing-skill-library/tools/install.py --with-marketingskills  # plus Marketing Skills
python marketing-skill-library/tools/install.py --only positioning-statement copywriting
```

**Scripts** need Python 3.9+ and no packages. Run any of them with `-h` for usage.

## Works with Marketing Skills by Corey Haines

[Marketing Skills](https://github.com/coreyhaines31/marketingskills) by Corey Haines is a broad library of 53 marketing skills (copywriting, CRO, SEO audits, pricing, ads, email and more), MIT-licensed. This library goes deep on the B2B and India-specific work it doesn't cover: WhatsApp, partner channels, lead operations, technical content review. The two are built to be used together, and no skill name appears in both.

It's included here as a git submodule at `vendor/marketingskills`, so it stays Corey's code, credited to him, and can be updated from his repo:

```bash
git clone --recurse-submodules https://github.com/AnshTandon05/marketing-skill-library
python marketing-skill-library/tools/install.py --with-marketingskills
```

Already cloned without it? Run `git submodule update --init`. To update it: `git submodule update --remote vendor/marketingskills`.

For claude.ai, the Releases page has `all-skills-plus-marketingskills.zip`, with Corey's licence inside, and Corey's own releases have one zip per skill.

Where they pair up:

| This library | Marketing Skills |
|---|---|
| positioning-statement | product-marketing, customer-research |
| icp-and-persona-research | customer-research, prospecting |
| messaging-map | copywriting, product-marketing |
| competitive-displacement-campaign | competitor-profiling, competitors |
| pilot-and-offer-design | offers, pricing |
| google-ads-account-audit | ads |
| meta-custom-and-lookalike-audiences | ads |
| click-to-whatsapp-ads | sms, ads |
| chatgpt-ads-test | ads, ab-testing |
| ad-creative-brief | ad-creative, marketing-psychology |
| conversion-tracking-audit | conversion-tracking, attribution |
| lead-form-hardening | cro |
| apps-script-lead-backend | revops |
| whatsapp-broadcast-campaign | sms |
| outreach-list-hygiene | cold-email, prospecting |
| email-deliverability | cold-email, emails |
| content-pipeline | content-strategy, copy-editing |
| seo-keyword-validation | seo-audit, ai-seo |
| founder-linkedin-voice | social |
| social-from-newsletter | social |
| youtube-shorts-script | video |
| static-landing-page | cro, copywriting |
| pagespeed-fixes | seo-audit |
| technical-seo-cleanup | seo-audit, site-architecture, schema |
| datasheet-system | sales-enablement |
| ai-deck-stylesheet | sales-enablement |
| partner-collateral | sales-enablement, co-marketing |
| lead-routing-and-nudges | revops |
| agency-rfp-scoring | - |
| brand-guardrails | copy-editing |

## How a skill is laid out

```
paid/google-ads-account-audit/
  SKILL.md                     frontmatter (name, description) and the method
  scripts/search_terms_triage.py
```

Every `SKILL.md` has the same sections: When to use, Inputs, Method, Checks before delivery, Output format, Worked example, Related skills. Skills point to each other, so a campaign usually runs through several: `positioning-statement` → `messaging-map` → `ad-creative-brief` → `brand-guardrails`.

## Principles behind them

- **Decide before you write.** Positioning, offer and lead definitions come before any copy.
- **Evidence over opinion.** Claims need an approver, scores need evidence, tracking needs a date it became reliable.
- **Checks you can run.** Where a rule can be checked by a script, it is.
- **Route by how people actually work.** Leads go to whoever replies on that channel.

## Contributing

Copy `TEMPLATE.md` into a new folder under the right group, then run:

```bash
python tools/validate.py          # frontmatter, sections, file and cross-references
python -m unittest discover tests # script tests
python ops/brand-guardrails/scripts/banned_phrases.py your-skill/
```

## Licence

MIT. See [LICENSE](LICENSE).
