# Research notes (checked December 2026, re-verify before building)

## WhatsApp
- An official WhatsApp bot cannot be added to a group your friends already made. The Groups API lets an approved business create its own groups.
- Groups API: needs an Official Business Account; up to 8 participants including the business; people join through an invite link (the business cannot add them directly); messages reach your server through webhooks. One source says groups cannot use interactive buttons, so voting should stay on the website (verify in Meta's docs). Messages are billed per recipient; free-form replies are allowed inside a 24-hour window after a user message, templates after that.
- Meta's policy since January 2026 bars general-purpose AI chatbots from the WhatsApp Business platform. Task-specific bots (like saving places and building itineraries) appear to be allowed, but Meta decides case by case.
- Unofficial tools that link a regular number can join any group but break WhatsApp's terms and risk a ban. Don't build on them.
- Plan: (1) share sheet and web app, (2) forward a link to Roam's number (1:1), (3) trip groups.
- Docs: https://developers.facebook.com/documentation/business-messaging/whatsapp/groups, TechCrunch: https://techcrunch.com/2025/10/18/whatssapp-changes-its-terms-to-bar-general-purpose-chatbots-from-its-platform/

## iMessage
- No public API for bots in ordinary iMessage conversations. Apple Messages for Business is one-on-one, customer-started, and goes through approved messaging providers. A custom interactive bubble inside a group chat needs a native iMessage extension (so a native iPhone app). Third-party relay services use non-public methods, so terms-of-service risk.
- The AI assistant Instinct added group chats on October 5, 2026; how it joins groups is not documented.
- Apple FAQ: https://register.apple.com/resources/business-chat/faq/business-chat-faqs.html

## Maps
- OpenStreetMap's public tile server blocks requests with no Referer and is meant for light use only. Wiki: https://wiki.openstreetmap.org/wiki/Blocked_tiles
- CARTO basemap tiles now need an API key (free keys exist). https://docs.carto.com/faqs/carto-basemaps
- Esri's keyless World Street Map tiles work but Esri's terms favor its own customers. Prototype fallback only.
- Before launch: pick a provider with a plan or free key (MapTiler, CARTO, Esri developer) or host tiles.

## Photos
- The feed uses Wikipedia's REST API thumbnails with a credit link. Fine for a prototype; use user uploads or licensed images for launch.

## App stores
- Apple Developer Program $99 a year; Google Play $25 once; iOS builds need Xcode on a Mac.
- Apple can reject apps that are only a website in a wrapper (minimum functionality) and generally requires in-app purchase for digital subscriptions sold inside the iPhone app. US rules around external payment links have been changing. Verify current App Review Guidelines before committing.

## Claude Code
- Docs: https://code.claude.com/docs/en/overview. Requires a paid Claude plan or Console account. Projects (beta) are on claude.ai/code and the desktop app, not the terminal.
