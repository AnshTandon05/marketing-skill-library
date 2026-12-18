---
name: pagespeed-fixes
description: Raise mobile PageSpeed and Core Web Vitals on marketing sites in order of payoff (render-blocking CSS and fonts, page caching, script deferral, images, then layout shift), measuring before and after each change. Use when PageSpeed scores are low, LCP or FCP fail on mobile, a WordPress site feels slow, or before sending paid traffic to a page.
---

# PageSpeed fixes

Fix what blocks the first paint first. Most marketing sites lose their score to fonts, stylesheets and third-party scripts, not to their own content.

## When to use
- Mobile PageSpeed under about 70, or LCP over 2.5s.
- Before paid traffic goes to a page.

## Inputs
- PageSpeed Insights for mobile, run three times (scores vary; take the median).
- Hosting and caching stack (for example a page cache plugin, Varnish, a CDN).
- Who can change server settings.

## Method
Measure before each change and after it. Change one thing at a time.
1. **Render-blocking fonts.** Self-host fonts as WOFF2, subset if possible, `font-display: swap`, and preload only the one or two weights above the fold. Remote font CSS in the `<head>` is often the single biggest blocker.
2. **Render-blocking CSS.** Inline critical CSS for above-the-fold content; load the rest without blocking. Remove page-builder stylesheets the page doesn't use.
3. **Page caching.** Turn on full-page caching (plugin, Varnish or CDN) and confirm with response headers that pages are served from cache.
4. **Scripts.** Defer or delay third-party scripts (chat widgets, heatmaps, social embeds) until user interaction. Keep analytics and ad tags, but load them async.
5. **Images.** Correct dimensions, modern formats (WebP/AVIF), `loading="lazy"` below the fold, never lazy-load the LCP image, and set width and height to stop layout shift.
6. **Hero sliders and heavy widgets** above the fold: replace with a static hero. They usually cost more score than anything else on the page.
7. **Minify and combine carefully.** Combining CSS or JS sometimes breaks pages; if it does, leave it off and rely on caching and compression.
8. **Record results** in a before/after table with dates.

## Checks before delivery
- [ ] Median of three mobile runs, before and after.
- [ ] Forms, tracking tags and interactive parts still work.
- [ ] Cache purged and pages tested logged out.

## Output format
| Change | Mobile score before | After | LCP before | After | Notes |
|---|---|---|---|---|---|

Then the remaining opportunities in priority order.

## Worked example (anonymised)
A WordPress marketing site went from 57 to 80 on mobile: page cache plus Varnish, WOFF2 fonts with preload, delayed third-party scripts. A static landing page on the same domain reached 99 after its remote font stylesheet was replaced with self-hosted fonts. Still open: a hero slider widget (to be replaced with a static hero) and page-builder CSS in the critical path, worth about 750ms.

## Related skills
`static-landing-page`, `technical-seo-cleanup`.
