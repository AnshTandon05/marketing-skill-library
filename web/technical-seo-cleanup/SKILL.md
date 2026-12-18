---
name: technical-seo-cleanup
description: Clean up a marketing site's technical SEO (indexing mistakes, redirects, crawl waste, sitemaps, canonicals and Search Console errors) with a crawl, a prioritised fix list and verification in Search Console. Use after a redesign or migration, when pages drop out of search, when Search Console shows indexing errors, or before an SEO content push.
---

# Technical SEO cleanup

Content can't rank on pages Google can't or won't index. Fix the plumbing before writing more.

## When to use
- After a redesign, migration or URL change.
- Search Console shows "Excluded" or "Not indexed" growth.
- Before investing in new SEO content.

## Inputs
- Search Console access (domain property preferred).
- A crawl of the site (Screaming Frog, Sitebulb or similar; free tiers cover small sites).
- CMS and SEO plugin access.

## Method
1. **Crawl and compare to the sitemap.** Pages in the sitemap but not crawlable, and crawlable pages not in the sitemap, are the first list.
2. **Indexing mistakes.** Find `noindex` on pages that should rank (common after staging sites go live) and pages that should be noindexed but aren't (tag archives, thin author pages, thank-you pages, internal search).
3. **Redirects.** Every changed or deleted URL gets a 301 to its closest live equivalent. Remove redirect chains (A→B→C becomes A→C). Fix internal links that point at redirects.
4. **Crawl waste.** Turn off archives and attachment pages the site doesn't need in the SEO plugin. Block parameter URLs that create duplicates.
5. **Canonicals.** Each indexable page has a self-referencing canonical; duplicates point to the main version.
6. **Sitemaps.** Only indexable, 200-status, canonical URLs. Resubmit in Search Console.
7. **Static pages outside the CMS** don't appear in the CMS sitemap automatically. Keep a registry of them and add them to a separate sitemap.
8. **Verify.** Use URL Inspection on key pages, request indexing, and recheck the Pages report after 2-4 weeks.

## Checks before delivery
- [ ] Every fix has a before/after (URL, status, indexability).
- [ ] No important page is noindexed.
- [ ] No redirect chains on internal links.
- [ ] Sitemaps resubmitted; static pages included.

## Output format
| URL | Issue | Fix | Priority | Done | Verified in GSC |
|---|---|---|---|---|---|

## Worked example (anonymised)
A B2B site after a redesign: 40 product and solution pages carried `noindex` from staging; old URLs from a renamed section returned 404; the SEO plugin generated hundreds of thin tag pages. Fixes: removed `noindex`, added 301s from old to new URLs, turned off tag and attachment archives, rebuilt and resubmitted sitemaps including the static landing pages. Indexed pages recovered over the following month.

## Related skills
`pagespeed-fixes`, `content/seo-keyword-validation`, `static-landing-page`.
