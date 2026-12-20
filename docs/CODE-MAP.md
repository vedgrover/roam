# Code map of the prototype

`prototype/index.html` is one file (about 430 KB): CSS, then Leaflet 1.9.4 pasted in as its own `<script>`, then the app in the **last** `<script>` block (about 1,250 lines). Plain JavaScript, no framework, no build step. The other files in `prototype/`: `manifest.webmanifest`, `sw.js` (offline shell), `icons/`.

## How it runs
- State lives in one object `S` (plus `M` for the map, `FR` for people, `CITIES`, `PLACE_GEO`). Nothing is saved.
- `render()` rewrites `#root` with the current view, then runs `initMap()` / `applyPhotos()` where needed.
- All clicks go through one listener: any element with `data-act="name"` calls `ACT[name](element, event)`. Forms use `data-form="name"` and one `submit` listener per feature. Change events use `data-change`.
- Views: `S.view` is `home | new | gen | trip`. Home tabs: `S.homeTab` is `feed | map | premium | about`. Trip tabs: `S.tab` is `plan | saved | friends | nearby | agent`.
- Partial re-rendering to keep typed text and scroll: `renderFeed()` (posts + sidebar), `renderSide()` (map sidebar), `renderAgent()` (chat log + side), `renderChips()`.

## Sections of the main script (approximate line, within that block)
| Section | ~Line | What's there |
|---|---|---|
| dates / design bits | 8-35 | date helpers, colors `MC`, `TYPE`, `stamp()` SVG ring |
| data | 35 | `CAT` (Paris places), `PARIS_DAYS` (sample itinerary), `INTERESTS`, `TIME_DEFAULT` |
| state | 73 | `S`, `baseTrip`, `buildParis` (demo trip with seeded votes), `emptyTrip`, `demoForm` |
| helpers | 115 | `candidates`, `score`, `reasons`, `toast`, `lovedBy` |
| proposals | 151 | `propose`, `check`, `apply`, `voteOn` (the voting engine) |
| AI itinerary | 184 | `askClaude` (browser call to Anthropic API), `aiTrip`, `submitTrip` |
| views | 228 | `nav`, `home`, `tripView`, `plan`, `saved`, `friends`, `nearby`, `modal`, `stopHtml`, `srcLine` ("Imported from TikTok"), `render` |
| world map | 483 | Leaflet: `initMap`, `makeTileLayer`, pins, arcs, `selectCity`, `selectPlace`, circle/activity/city panels; `MAPD` land + dot paths; `TILE_SOURCES`; `PLACE_GEO`; `FR` friends |
| feed | 767 | `allPosts`, `postHTML`, `feedPostsHTML`, `feedSideHTML`, `feedPage` |
| photos, search, wishlist | 839 | Wikipedia photo lookup (`wikiPhoto`, `applyPhotos`), image shrink for uploads |
| Roam+ and the booking agent | 890 | `parseAsk`, `agentReply`, `AGENT_DB`, `premiumPage`, `agentHTML` |
| events | 1041 | `ACT` (55 actions), form handlers, search listeners |
| installable app | 1239 | install button, service worker registration |

## Data shapes
- Place: `{ id, name, area, type: food|museum|sight|walk|drink|shop|stay, cost, indoor, why, src: { kind: tiktok|instagram|maps|whatsapp|friend|link|roam, by?, via? } }`
- Trip: `{ name, destination, start, end, budget, interests, hotel, members[], days[{date, theme, items[{id, time, place, note, booked?}]}], saved[], pool[], friends[], proposals[] }`
- Proposal: `{ id, type: add|remove|swap, day, time, place, itemId?, by, votes{memberId: 'y'|'n'}, status: open|approved|rejected|outdated, booking?{kind, ref, size, nights, total}, reason }`. Passes at `floor(n/2)+1` yes votes; rejected when no votes make that impossible.
- Friend visits: `FR[id].visits = [cityId, placeName, rating, note, wikiTitle?, photoDataUrl?]`.

## Map module notes
- Pins are Leaflet `divIcon` markers containing real `<button data-act="sel-city">` elements.
- City pins show at world zoom; place pins show from zoom 10. Base layer (land polygons + dot grid, drawn from `MAPD`) fades out as street tiles fade in (zoom 3.25 to 4.5), removed above zoom 6.5.
- Tiles: `makeTileLayer()` tries OpenStreetMap through `fetch` with an `X-Requested-With` header (OSM refuses requests with no Referer, e.g. pages opened from a file), falls back to a plain image on http(s), switches to Esri after 6 failed tiles, and shows an on-map notice if everything fails. Debug handles: `window.__roamMap`, `window.__roamTiles`.
- `padR()` shifts the map center so a selected city appears left of the floating sidebar on desktop.
- `MAPD.land` / `MAPD.dots` are SVG path strings generated from Natural Earth 110m land (public domain), equirectangular, 1440 x 552, lat 80 to -58. Regenerate with shapely if needed.

## Things that will need to change for the real app
- `askClaude()` calls `https://api.anthropic.com/v1/messages` from the browser with no key. That only works inside Claude artifacts. Replace with your own server endpoint. The model string in the code is old; pick a current one.
- Everything in `FR`, `CAT`, `AGENT_DB` is invented sample content.
- No persistence: add a backend before real users touch it.
- Replace the single file with modules; keep the `data-act` pattern or move to a framework.

## Testing
`tools/smoke_test.py` starts a local server, blocks outside network, and checks: tabs, feed search, demo trip votes, Roam+ booking flow, phone-width overflow, service worker. Extend it as features become real.
