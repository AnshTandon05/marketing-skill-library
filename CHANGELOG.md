# Changelog

## 1.0.0

- 30 skills in eight groups: strategy, paid, tracking, channels, content, web, enablement, ops.
- Nine Python scripts, all with tests: keyword check, banned-phrase scan, UTM builder, WhatsApp list cleaner, send-batch planner, RFP scorer, search-term triage, safe replace and deck copy diff.
- A drop-in form validation script and a Google Apps Script lead backend.
- `tools/validate.py` checks every skill's frontmatter, sections, file references and cross-references.
- `tools/package.py` builds one upload zip per skill for claude.ai.
- Marketing Skills by Corey Haines (MIT) included as a git submodule at `vendor/marketingskills`, with `tools/install.py` to install both libraries and a table of which skills pair up.
