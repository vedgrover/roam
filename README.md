# Roam handoff package

Written December 20, 2026 from the chat where the Roam prototype, brand, logo and pitch slide were made. It gives Claude Code everything needed to continue without the chat history.

## What's inside
| Folder / file | What it is |
|---|---|
| `CLAUDE.md` | The briefing Claude Code reads first: what Roam is, the rules, what's real vs sample, next steps |
| `docs/PRODUCT.md` | Problem, users, PRD, business plan numbers, latest pitch slide, open inconsistencies |
| `docs/BRAND.md` | Voice, tagline, colors, fonts, logo rules (terracotta version) |
| `docs/CODE-MAP.md` | How the prototype is built, with a map of the code |
| `docs/ROADMAP.md` | Step-by-step plan from prototype to real app, plus stack suggestion |
| `docs/RESEARCH.md` | WhatsApp, iMessage, map tiles, app store findings (re-check before building) |
| `prototype/` | The working site, installable as an app. Run: `cd prototype && python3 -m http.server 8000` |
| `tools/smoke_test.py` | Automatic checks (14 pass today) |
| `brand/` | Globe logo (SVG and PNG), app icons |
| `slides/` | The editable execution slide (PowerPoint, PDF) and the original screenshot |
| `screenshots/` | How the app looks today, including the sample trip |
| `source-docs/` | The original business plan PDF |
| `archive/` | An older map-first version, for reference only |

## Start in Claude Code
1. Claude Code needs a paid Claude plan or an Anthropic Console account. Install it from https://code.claude.com/docs/en/overview.
2. Unzip this folder somewhere you keep projects.
3. In a terminal: `cd roam-handoff`, then `claude`.
4. Paste this first message:

> Read CLAUDE.md and everything in docs/. Run tools/smoke_test.py and open the prototype. Then tell me in plain English what you understand Roam to be, what you'd build first, and any questions. Don't change anything yet.

Then follow `docs/ROADMAP.md` one step at a time.

The chat itself is not included. If it matters, what was decided is written down in these files.
