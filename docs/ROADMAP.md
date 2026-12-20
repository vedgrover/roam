# Roadmap: from prototype to real app

Suggested order. Each step should keep the demo working and get Ved's approval before moving on.

## 0. Setup (first session)
- Put `prototype/` in a git repo. Add the smoke test to CI.
- Split the single file into modules (HTML, CSS, data, state, views, map, feed, agent) with identical behavior. Compare screenshots before and after.
- Write down the stack decision (below).

## Stack suggestion (needs Ved's OK)
- TypeScript throughout. React with Vite, or Next.js if server rendering and API routes in one repo are wanted.
- Supabase (Postgres, auth, storage, realtime) or an equivalent managed backend, so votes and trips update live for everyone.
- Server endpoints (serverless) for: AI itinerary, link import, booking partners, payment webhooks. API keys live only there.
- Stripe for Roam+ subscriptions on the web.
- Capacitor to wrap the web app for iOS and Android, once the web app is real.
Alternatives are fine if Ved prefers; keep the data model in `CODE-MAP.md` as the starting schema.

## 1. Accounts and data
- Sign-up with email (decide whether `.edu` is required for the UChicago launch).
- Tables: users, friendships (follow, invite), trips, trip members, saved places, stops, proposals, votes, posts, ratings, wishlist.
- Persist votes and proposals; live updates when a friend votes.
- Privacy: location opt-in, delete-my-data, no selling data. Draft Terms and Privacy Policy (the plan budgets legal).

## 2. Real link import
- Paste or share a TikTok / Instagram / Google Maps link, fetch the title and picture on the server (oEmbed where available, Places API for Maps links), let the user confirm the place.
- PWA share target on Android now; a native share extension later for iOS.

## 3. AI itinerary on a server
- Endpoint takes destination, dates, budget, interests, saved places. Returns structured stops. Keep prompts in versioned files. Validate output, cap cost, handle failures with the existing fallback behavior.

## 4. Places and maps
- Switch tiles to a keyed provider. Add place search and real coordinates (Places API or similar) so any place can be pinned.
- Photos: user uploads and licensed sources. Keep attribution if Wikipedia images stay.

## 5. Roam+ and bookings
- Real subscription checkout. Confirm the price with Ved first.
- Booking partners (the pitch mentions a Priceline pilot). Restaurant and hotel APIs usually need partner approval, so start applications early. Keep the rule: a group vote before anything is booked or charged. Add spending limits, confirmations and a refund and cancellation policy.
- Replace the scripted agent with a real tool-using agent; keep sample-data labels until listings are live.

## 6. Messaging
- WhatsApp: start with "forward a link to Roam's number" through the Cloud API, later trip groups (max 8 people, needs Official Business Account approval). Read `RESEARCH.md` first.
- iMessage has no bot route; the options are a native iMessage extension or the share sheet.

## 7. Apps
- Capacitor build, Apple Developer ($99 a year) and Google Play ($25 once) accounts, an iPhone-capable Mac for iOS builds. Check App Store rules about web-wrapper apps and in-app subscriptions before relying on them.
- Real push notifications for votes.

## 8. Pilot and measurement
- Five pilot groups with upcoming trips. Track: groups using an itinerary for a real trip, invitations that become active contributors, self-reported planning time saved. Set the numeric thresholds with Ved.

## 9. Polish and safety
- Accessibility pass, error states, empty states, rate limits, abuse reporting, security review, backups.
- Missing brand assets: white logo, one-color print logo.

## Out of scope for now
Expense splitting, photo reminders, universal integrations, sponsored challenges (Year 2).
