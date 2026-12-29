# Roam

Roam is a travel-planning app for groups of friends. Friends send each other places (TikTok, Instagram Reels, Google Maps, WhatsApp tips). Roam saves them, turns them into a shared itinerary, and the group votes on every change. Tagline: "All roads lead to Roam."

Launch audience: UChicago students planning school-break trips with friends. Later: other campuses and study abroad. Full detail in `docs/PRODUCT.md`.

## Who you are working with
Ved Grover, a UChicago co-founder of Roam. Working style:
- Plain language, short answers, no jargon. Say what you did and what changed.
- Works iteratively and gives direct corrections. Does not want long explanations.
- Asks pointed yes/no feasibility questions before committing to a direction. Answer those honestly first.
- Expects you to test your own work (headless browser, screenshots, phone width) before saying it's done.
- Don't stop mid-build to ask for approval on routine choices. Make the call, say what you chose, and keep going. Only ask first for large decisions: new paid services, big structural changes, anything that holds real user data or is hard to undo, and product or money decisions that are Ved's to make.

## Current state (December 2026)
A working prototype in `prototype/`: a single-file web app (vanilla JavaScript, no build step) that is also an installable PWA. **Everything is sample data held in memory.** No accounts, no database, no real bookings or payments. See `docs/CODE-MAP.md`.

Run it: `cd prototype && python3 -m http.server 8000`, then open http://localhost:8000 (the service worker needs http, not file://).
Check it: `python3 tools/smoke_test.py` (needs `pip install playwright` and `playwright install chromium`).

## Product rules that must not break
1. Changes to an agreed plan (add, remove, swap a stop) need a group vote. Majority wins: need = floor(members/2) + 1. Times and notes are editable by anyone.
2. Location is always opt-in.
3. Never sell personal data. Sponsored content is always labeled, never mixed in as a friend's tip.
4. Friends' tips rank above everything else.
5. Never imply a feature exists when it doesn't. Simulated things say so ("sample", "demo"). Keep that honesty when making things real.
6. Any booking goes to a group vote before anything is booked or charged.

## What is real vs simulated
| Area | Today |
|---|---|
| Voting, proposals, itinerary editing, budget bar | Real logic, in memory only |
| Accounts, friends, posts, photos | Real, in Supabase (project `roam`, US East). Email and password sign-up, friend requests by exact username, posts with photos visible only to accepted friends. Real friends' places do not show on the map yet |
| Sample people, sample feed, demo trip | Removed for visitors. `?dev=1` on the URL opens a built-in sample trip, for testing only |
| Map, pins, routes | Real map (Leaflet + tiles). Place coordinates are hand-collected for 28 places |
| Photos | Fetched from Wikipedia at runtime, colored card fallback. User uploads work in the browser only |
| AI itinerary | Calls the Anthropic API straight from the browser. **Only works inside Claude artifacts.** Falls back to a starter Paris plan. Must move to a server |
| Booking agent (free for everyone) | Demo checkout, scripted agent, sample hotels and restaurants. No money, no real bookings |
| WhatsApp / iMessage | Not integrated. See `docs/RESEARCH.md` |
| App stores | Not done. PWA only |

## Brand quick reference (full version: `docs/BRAND.md`)
- Terracotta #C2553A (text on light backgrounds: #A8452D). Ink #2A1C17. Paper #FBF6F0. Dark mode accent #E58A6C on #1B1310.
- Fonts: Sora (headlines, 600-800), DM Sans (everything else, 400-700).
- Logo: the "o" in Roam is a world globe. Files in `brand/`.
- Voice: warm, plain, a little playful, honest. No hype words, no exclamation overload.

## Gotchas
- `render()` replaces the whole page. Inputs lose focus on re-render, so the feed, agent and map update their own sub-containers instead. Keep doing that or move to a framework.
- The Leaflet map is rebuilt every time the Map tab renders. View state is kept in `M`.
- Leaflet 1.9.4 is pasted into the HTML. One helper edits its private `_attributions` object, so pin that version or remove the helper when changing it.
- Map tiles: OpenStreetMap (sent with an identifying header so file/preview pages work), then Esri as a backup. Both are prototype-only. Use a keyed provider before launch.
- Tests use mocked network (tiles, Wikipedia, fonts), because the sandbox that built this had no internet.

## How to work
- Start with a short plan and wait for approval on anything structural.
- Small commits. Test at 1440 px wide, 390 px wide (phone) and dark mode before showing anything.
- Run a security review before anything holds real user data. No secrets in the repo.
- Keep the demo working while you build the real thing.

## Next steps (details in `docs/ROADMAP.md`)
1. Put the prototype in a git repo and split it into proper files, keeping behavior identical.
2. Decide the stack with Ved (suggestion in the roadmap).
3. Accounts, friends and trips in a real database. Votes saved and shared live.
4. Move the AI itinerary call to a server.
5. Real link import (TikTok, Instagram, Google Maps).
6. Then Roam+ payments, booking partners, WhatsApp "forward to Roam", app stores.

## Decisions waiting on Ved
- Roam+ price: site says $9.99/month, original plan says $5.99/month or $49.99/year, the latest pitch slide says ~$2 a person.
- Raise size: plan says $500K pre-seed, latest slide says $1.5M.
- Stack and hosting. Which university emails count for sign-up.
