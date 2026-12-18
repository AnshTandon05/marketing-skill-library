---
name: static-landing-page
description: Build and deploy a landing page as a self-contained static HTML file served at a clean URL on a WordPress or other CMS site through a server rewrite, with a safe deploy (backup, upload, hash check, cache purge). Use when CMS page builders are too slow or limiting for a campaign page, when a page must hit high PageSpeed scores, or when deploying hand-built HTML next to a CMS.
---

# Static landing page

Page builders add weight and fight you on layout. A static file served at the CMS's own URL gives full control and fast loads without touching the CMS.

## When to use
- A campaign page needs speed, custom layout or interactions the page builder can't do.
- The site runs WordPress (or similar) on a server you can upload to.

## Inputs
- SFTP or SSH access to the web root.
- The site's design tokens or stylesheet, so the page matches the brand.
- The form backend (`tracking/apps-script-lead-backend` or the CMS form endpoint).
- CDN access to purge cache (for example Cloudflare).

## Method
1. **Build one self-contained file:** `/<slug>/index.html` with its CSS inline and assets in the same folder. If the folder name matches the URL, relative paths (`./brochure.pdf`) work and the folder can move.
2. **Use the site's stylesheet** for type, colour and components. A campaign page can push the look further, but it should still feel like the same company.
3. **Serve it at the clean URL.** A real folder at the URL's path is served before WordPress. To replace an existing CMS page and keep its URL, add a rewrite *above* the CMS's own rules (see `assets/htaccess-snippet.txt`); then use absolute asset paths, because relative ones resolve against the URL, not the folder.
4. **Shared header and footer:** if several static pages exist, keep the nav and footer as partials and remove old inline nav CSS, or it will override the shared styles.
5. **Stack all edits into one final file** before deploying. Partial uploads of half-finished changes cause the hardest bugs to trace.
6. **Edit by unique anchor:** when patching a big HTML file with a script, find a unique string, assert it occurs exactly once, then replace (see `scripts/safe_replace.py`).
7. **Deploy safely:**
   1. Back up the live file with a dated name (`index.html.bak-2027-01-11`).
   2. Upload. On Windows, `scp -O` (legacy protocol) avoids silent failures on some hosts. A chrooted SFTP user needs paths relative to the chroot, not absolute.
   3. Verify with a SHA-256 hash of the local and remote file. Matching hashes are the only reliable confirmation.
   4. Purge the CDN cache for the exact paths, including each partial, and any server cache.
8. **Check live** in a fresh browser profile: page, form submit, tracking, mobile.

## Checks before delivery
- [ ] Local and remote hashes match.
- [ ] Cache purged for the page and every partial.
- [ ] Form submits a test lead that arrives with UTMs.
- [ ] Mobile layout checked.
- [ ] Copy passes `ops/brand-guardrails`.

## Output format
Live URL, files deployed with hashes, backup names, purge log, test results.

## Worked example (anonymised)
A B2B company moved its main paid-search landing page from a page builder to a static file served at the same URL with a rewrite. Mobile PageSpeed went to 99 after removing a render-blocking font request. A brochure PDF sits in the same folder and is linked relatively. Image paths broke after the first rewrite because they were relative to the folder, not the URL; they were made absolute and the deploy checklist gained a "check every asset path" line.

## Assets and scripts
- `assets/htaccess-snippet.txt`: the rewrite rule for Apache with WordPress.
- `scripts/safe_replace.py`: replace a unique anchor in a file, refusing if it occurs zero or several times.

## Related skills
`pagespeed-fixes`, `tracking/lead-form-hardening`, `tracking/apps-script-lead-backend`.
