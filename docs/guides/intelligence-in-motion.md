# Intelligence in Motion: the platform's design

Status: live, for everyone, since CR-2026-335; the only design since CR-2026-467. Decision record: ADR-0009 (design system). Requirements: FR-UX-17 to FR-UX-43.

## What it is

The look of the whole platform: a CSS and motion layer on top of the `lux` layer and the shell. Nothing in the data, keys, permissions or business logic depends on it. Identity: large type and one red signal line; where a page has data the line is the real series (the home stage shows the first platform's 12-week series). No lens artwork, no WebGL.

Every rule is scoped to `html[data-im="1"]`, which `web/index.html` sets before the first paint and `web/tl_im_motion.js` keeps. There is no choice per user, per group or per device. `?nomotion` in the address turns the layer off for that page, for support.

## Files

| File | Role |
|---|---|
| `web/tl_tokens.css` | colour, type, spacing, radius and motion tokens (`--im-*`) |
| `web/tl_im_auth.css` | sign-in screen |
| `web/tl_im_shell.css` | top bar, home, platform pages, content surfaces, phones, English left-to-right frame, overlays, page arrival |
| `web/tl_im_motion.js` | `window.TL_IM`: Web Animations helpers, home trend line, English text-alignment mirroring |
| `web/tl_im_page.js` | the four movements (FR-UX-84): brackets on opening, a chart's single opening; the menu marker is in `web/tl_im_side.js` |
| `web/tl_open.js` | the unified opening of a platform (FR-UX-82) |
| `web/tl_opsmap.js` | the operations room's map scene (FR-UX-83) |
| `web/tl_scale.css` | one size and one colour for the buttons, choices and fields of every screen (FR-UX-85) |
| `web/tl_admin.css`, `web/tl_studio.css` | the look of «إدارة المنصة» and «استديو الحكايات» (FR-ADM-07 to 14, FR-STORY-21) |
| `web/tl_font.js` | Cairo, carried inside the app |
| `web/tl_im_nav.js` | `window.TL_IM_NAV`: the six-section menu, analyses row and cut switch |

The platform's own `window.TL_MOTION` (`web/tl_motion.js`) is separate and unchanged.

## Coverage

| Area | State |
|---|---|
| Sign-in | done (Arabic and English) |
| Home (stage, real trend, platform index, tiles) | done, desktop and phone |
| Platform page frame (header, KPI row, tools, tabs, side menu) | done, desktop and phone |
| Transactions, Facilitation, Media Monitoring content surfaces | done |
| English | reads left to right (FR-UX-26) |
| Menus, tips, reminder, page arrival | done (FR-UX-27) |
| Interactive maps (full-screen 3D stage) | on the one map engine (ADR-0016); on phones the map keeps the larger part of the screen since CR-2026-468 |
| Admin page and Story Studio | rebuilt in CR-2026-468: one list and one panel; four questions beside one preview |
| Payroll, Real-estate tax and Core platform | the same parts as the rest since CR-2026-468 (reviewed on made-up data) |

## One scale (FR-UX-85)

Every new screen takes its sizes from here. `tools/check_scale.py` reads the source and stops a release that brings a text size or a font from outside.

| What | Sizes | Use |
|---|---|---|
| Text | 13 · 14 · 16 · 18 · 20 · 24 px | 13 for notes, axis words and table heads; 14 for the body, buttons and tables; 16 for sentences to read, and for fields on a phone; 18 and 20 for card and section heads; 24 for the page's title |
| Figures | from 24 px up | free: the figure is the picture |
| Buttons, choices, fields | small 32 · normal 40 · large 48 px (under a finger 40 · 44 · 48) | small inside a table or beside a heading; large for the one main action of a screen |

| Shape or colour | Meaning |
|---|---|
| Rounded rectangle | an action |
| Pill | one choice of several |
| Navy with white words | what is chosen, and the main action |
| Red | the brand's line, stopping and deleting; a figure that got worse |
| Green | a figure that got better |

Icons are drawn lines in the colour of the words beside them (`window.TL_ICO(name)`); no emoji in the interface. The stories and films keep their own stage of 1280 px, scaled as a whole.

Look at every new screen at 1440x900, 1366x768, 1024x768, 800x1280, 390x844 and 844x390; `design/screens-468/tests/walk.py` photographs and measures them all. A window no taller than about 540 px is a phone held on its side: what stands above one another elsewhere stands beside one another there.

## One menu shape (FR-UX-28)

Transactions and Facilitation share six sections in the same order. `web/tl_im_nav.js` holds the map; every entry clicks the platform's own tab, so links, favourites, stories and per-screen permissions are untouched, and a tab the map does not know lands under Analyses.

| Section | Transactions | Facilitation |
|---|---|---|
| Overview | leadership view, executive summary, analytical reading | leadership view, analytical reading, both systems |
| Trend over time | week, month, compare two periods (one switch) | week, month, compare two periods (one switch) |
| Map | governorates and offices, interactive, offices map (one switch) | interactive map (tab «خريطة المأموريات») |
| Analyses | channels, foreigners, inspection referral reasons, new features | user journey, processing speed, activities (summary, in depth, search), taxpayer profile, EGP 20 M limit, risk indicators, revenue basis, e-invoice registrations |
| Forecast and what-if | what-if simulation | review load and forecast, what-if |
| Reports and data | story of the week, detail table (when visible) | registration number lookup |

Real-estate tax, Payroll and Media monitoring have the same menu since CR-2026-368, 369 and 370.

### Parity between the two platforms

| Analysis | Transactions | Facilitation | Note |
|---|---|---|---|
| Analytical reading (alerts, key messages) | yes | yes, since CR-2026-219 (FR-SIMP-06) | Facilitation alerts cover application counts only: decisions of the latest week are incomplete |
| Interactive 3D map | yes | yes | same module (`tl_imap.js`, `imap3d.js`) |
| Processing speed, taxpayer profile, risk indicators | no | yes | not derivable for Transactions: its source is a daily totals sheet (counts and amounts per day), with no per-step durations or taxpayer attributes |
| Foreigners, inspection referral reasons | yes | no | specific to Transactions sources |

## Technology decisions

| Option | Decision | Reason |
|---|---|---|
| CSS custom properties (tokens) | adopted | no build change, works offline in the single file |
| Web Animations API, CSS animations | adopted | native, no dependency |
| View Transition API | available in `TL_IM.view`, progressive | not required by any screen yet |
| D3, Chart.js 4.4.1, Three.js r128 | kept | existing, pinned |
| GSAP | approved by the owner, not added | native motion covers every screen so far; add it pinned and embedded, and list it in `integrations/integrations.md`, with the first screen that needs it |
| React, Next, R3F, Motion | rejected | break the single-file offline bundle (ADR-0003) |
| MapLibre GL JS | adopted without tiles (ADR-0016, CR-2026-264) | one map engine, blank style, own geometry, no external service |
| Deck.gl | rejected | size; arcs and columns are covered by the engine |
| ECharts, TanStack | deferred | size (about 1 MB) against 134 existing charts |

## Verification

When the design was made (December 2026): checked on the live platform with real data, admin session: home, Transactions, Facilitation and Media Monitoring at 1366x768 and 390x844, Arabic and English; no clipped figure, no sideways scroll.

When it became the only one (CR-2026-467), on local builds with made-up figures: every screen of an ordinary user on a wide screen and on a phone, and of an administrator on a wide screen, compared picture by picture with the version before; every screen of a user whose bundle still says `ui=current`, compared with the ordinary user's.

Not checked: a screen reader, a physical phone.
