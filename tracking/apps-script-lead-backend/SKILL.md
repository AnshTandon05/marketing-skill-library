---
name: apps-script-lead-backend
description: Build a free lead-form backend on Google Apps Script and Google Sheets that re-validates on the server, keeps UTMs and click IDs, separates test leads, and emails an alert on every real lead. Use when a static landing page needs somewhere to send form submissions, when a CMS form plugin is unreliable, or when leads must land in a sheet the team already uses.
---

# Apps Script lead backend

A small, free backend that is good enough for most B2B lead volumes, if it avoids the three mistakes that break it silently.

## When to use
- Static pages (no CMS) need a form endpoint.
- The team already works from a Google Sheet of leads.

## Inputs
- A Google account that will own the script and the sheet.
- The sheet ID and tab names (one for real leads, one for tests).
- Who gets the alert email.

## Method
1. **Copy `assets/Code.gs`** into Extensions > Apps Script, set `SHEET_ID`, `TAB` and `ALERT_TO`.
2. **Open the sheet by ID** with `SpreadsheetApp.openById()`. `getActiveSpreadsheet()` returns nothing in a web app that isn't bound to the sheet, so submissions vanish with no error.
3. **Re-validate on the server:** honeypot, work email, phone length. The browser checks in `lead-form-hardening` can be bypassed.
4. **Store attribution:** every UTM plus gclid, gbraid and fbclid, as separate columns.
5. **Separate test leads.** An email containing `+test` or a name starting "test" goes to a tests tab and never triggers alerts or follow-up nudges. Test leads that reach sales erode trust in the whole system.
6. **Lock while writing** (`LockService`) so two submissions at once don't overwrite each other.
7. **Deploy as a web app** ("Execute as: Me", "Anyone"). Every code change needs a new deployment version, or the live URL keeps running the old code.
8. **Run `selfTest()`** from the editor, then submit from the live page.
9. **When the browser drives the deploy** (for example an automation agent using your browser), make sure it's signed in to the right Google account; a default personal account will own the script otherwise.

## Checks before delivery
- [ ] A real-looking test lead lands in the tests tab with UTMs, and sends no alert.
- [ ] A lead with a free email or short phone is rejected by the server.
- [ ] A live lead lands in the main tab and sends one alert.
- [ ] The deployment version is the latest.

## Output format
Web app URL, sheet link, field list, test results, the account that owns the script.

## Worked example (anonymised)
A partner landing page posted straight to an Apps Script web app writing to the lead sheet. An early version used `getActiveSpreadsheet()` and lost leads for two days without errors. Switching to `openById()`, adding the tests tab and an alert email fixed it; the same backend later fed an automatic lead board.

## Assets
- `assets/Code.gs`: the backend, ready to paste.

## Related skills
`lead-form-hardening`, `conversion-tracking-audit`, `ops/lead-routing-and-nudges`.
