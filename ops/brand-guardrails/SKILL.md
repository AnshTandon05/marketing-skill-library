---
name: brand-guardrails
description: Enforce written brand rules on every piece of copy before it ships, scanning for banned filler words, em dashes, exclamation marks and claims that need sign-off, across Markdown, HTML, CSS comments and data files. Use before publishing any copy, ads, pages or emails, when setting up house style for a team or AI tools, or when copy keeps drifting into generic marketing language.
---

# Brand guardrails

Rules written in a style guide get ignored. Rules checked by a script before every delivery don't. This skill turns house style into a check that blocks a deploy.

## When to use
- Before any copy leaves the team: ads, pages, emails, decks, posts.
- Setting up rules for an associate or an AI tool that writes for you.
- Reviewing a page someone else built (including its CSS comments, which ship too).

## Inputs
- Your banned words (start from the script's default list).
- Your style rules: em dashes, exclamation marks, heading case.
- Claims that need a named approver (customer names, numbers, guarantees).

## Method
1. **Write the rules down as a rules file** (`assets/rules.example.json`):
   - `banned` / `extra_banned`: filler words that make copy sound like everyone else's.
   - `allow`: phrases that contain a banned word but are correct, such as a product category name.
   - `needs_signoff`: patterns for claims someone must approve (an uptime figure, "x times cheaper", customer names).
   - `check_em_dash`, `check_exclamation`.
2. **Run the scan on everything,** not just the visible copy:
   ```
   python scripts/banned_phrases.py path/to/copy/ --rules rules.json
   ```
   It reads `.md`, `.txt`, `.html`, `.css`, `.js`, `.json`, `.csv` and `.svg`. A banned word in a CSS comment still ships in the page source.
3. **Fix by rewriting, not by swapping synonyms.** Replacing one filler word with another fails the point: say the specific thing instead. "Seamless failover" becomes "switches to the backup link in under a second".
4. **Treat sign-off hits as questions,** not errors: check that the claim has an approver and is still true, then mark it approved in your log.
5. **Gate deploys** on a clean exit code (the script exits 1 when it finds anything).
6. **Give AI tools the same list** in their instructions, and still run the scan: instructions reduce mistakes, the scan catches the rest.

## Other rules worth writing down
- Sentence-case headings.
- How to refer to the company, its products and its category, and what it must never be called.
- Locked numbers that may be stated, and their wording.
- Where commercial terms may and may not appear.

## Checks before delivery
- [ ] Scan exits 0, or every remaining hit is an approved claim.
- [ ] Rules file committed next to the copy.

## Output format
The scan report, the rules file, and an approvals log for sign-off hits.

## Worked example
```
$ python scripts/banned_phrases.py landing/ --rules rules.json
landing/index.html:42: banned phrase: seamless
landing/index.html:42: em dash: near: failover in seconds
landing/styles.css:7: banned phrase: robust
landing/index.html:88: needs sign-off: 99.9% uptime
4 issue(s) found
```
Line 42 was rewritten to the specific benefit; the CSS comment was reworded; the uptime claim was confirmed with its approver and logged.

## Scripts and assets
- `scripts/banned_phrases.py`: the scanner, with a default list of overused marketing words.
- `assets/rules.example.json`: a starter rules file.

## Related skills
Every skill that produces copy ends with this check.
