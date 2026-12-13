# External Integrations

| System | Direction | Purpose | Auth | Data sent | Failure behaviour | Owner of credential |
|---|---|---|---|---|---|---|
| **GitHub Pages** (`etax-taxlens.github.io`) | Read | Portal, PWA shell | None | — | Service worker serves cached shell | Org `etax-taxlens` |
| **GitHub contents API** (`api.github.com/repos/fouadelwakil-debug/taxlens-data`) | Read | App, vault, data (fresh) | Anonymous | — | Falls back to raw host, then cache | — |
| **GitHub raw** (`raw.githubusercontent.com`) | Read | Fallback, `version.json` | None | — | Cache | — |
| **GitHub Actions** (`taxlens-src`, workflow `release`) | Write (git push over SSH) | Builds, signs and publishes the app and `version.json` (ADR-0020). Uses `actions/checkout` pinned to v4.2.2 by commit | Environment `release` secrets `TL_SIGN_KEY`, `TL_DATA_DEPLOY_KEY` (main only) | App, `.sig`, `lib/`, `version.json` | Nothing published; run log shows the reason | Repo owner (RISK-20) |
| **Playwright 1.63.0** (PyPI) **and Chromium** (Playwright's browser download), **actions/upload-artifact** pinned to v4.6.2 by commit `ea165f8d65b6e75b540449e92b4886f43607fa02` | Read (CI only) | Platform test before signing in the `release` workflow (CR-2026-341). Runs only on the GitHub runner against a local test build; nothing from the browser reaches the app or users | None | — (test build with dummy data, served on 127.0.0.1) | The release stops; nothing is published | — |
| **GitHub contents API** | Write (PUT) | Admin publishing: vault, sidecar data, story, `version.json` | Token from admin bundle (`t`) | Ciphertext + version | Error shown; publish verified by re-read | Repo owner (RISK-02) |
| **Internal server** (owner's PC, `Documents\TaxLens`, ADR-0027) | Read/write | Same files as GitHub (portal, app, vault, data) behind a sign-in gate; publishing copy from the admin screen | Session cookie after the gate secret (no password, no key on the server) | Ciphertext | The GitHub edition keeps working | Owner |
| **Tailscale Funnel** (`*.ts.net`, ADR-0027, stage 5) | Inbound relay | Internet address of the internal server; no port opened; TLS ends on the PC, the relay cannot decrypt | Owner's Tailscale account | Encrypted TCP only | Platform unreachable from outside; GitHub edition keeps working | Owner |
| **Termux + Termux:Boot** (Android, F-Droid or GitHub releases; Node.js from Termux packages, ADR-0029) | Runs a program on the owner's tablet | Read-only copy of the platform on the tablet (`server/android/`), opened at `127.0.0.1:8787` with no connection; syncs from GitHub (public, read only, no token) | None | — (local only) | Tablet copy stops; GitHub edition and the PC server keep working | Owner |
| **Supabase** (project `swyxtnlzbyhowjxppspg`) | Read/write | Chat, tasks, announcements; monitoring items; monitoring run | Anon key + user session (in memory only, CR-2026-327); `provision` edge function signs users in with the chat secret from their bundle, never the password (ADR-0021) | Chat content, shared figures | Chat/monitoring hidden if offline | Owner |
| **Google Apps Script** web app | Write | Activity log (`doPost`), e-mail notifications (`autoNotify_`, at most 1 per platform per 10 min) to recipients with access to that platform | Shared secret `ADMIN_KEY` (delivered to admins as bundle field `lk`) for admin reads, recipients and mail. Sign-in events and password-change requests are accepted without the key | Events (user, name, event, detail ≤ 200 chars, page, device); presence; encrypted password-change blobs. Sheets `log` (kept 180 days), `presence`, `pwreq` | Silent | Owner. Source: `Desktop\TAX_Lens\local\tools\TAX_Lens_Log.gs`, not in any repo. Deployed as web app, *Execute as me, access Anyone* |
| **ElevenLabs** (`api.elevenlabs.io/v1/`) | Write | Generate story narration and the personal welcome. Model chosen in the story settings: Eleven v4 (`eleven_v4`, the current «صوت العمدة»); also offered `eleven_multilingual_v2` (the code default when no model is saved), `eleven_v3`, `eleven_turbo_v2_5`, `eleven_flash_v2_5` | API key in bundle (`el`) | Narration text (aggregate figures, rounded and spoken in words, FR-STORY-03) and voice settings only. Model training on the account's data («Data use») turned off by the owner on 10 Dec 2026 | Admin sees error; old audio stays | Owner |
| **Portal `lib/` (GitHub Pages, same origin)** | Read | First source of the `lib/` files (CR-2026-367, ADR-0026): copies of the files below in `etax-taxlens/etax-taxlens.github.io/lib/`, same names and SRI; the release stops if one is missing or differs | None | — | Cached by the portal service worker | — |
| **jsDelivr (GitHub mirror of this repo) / cdnjs** | Read | Fallback for the `lib/` files of this repository (below), served by jsDelivr with raw.githubusercontent.com after it, each with SRI. jsDelivr does not support GitHub packages over 50 MB, and this repository is larger, so it can refuse. cdnjs now serves only PDFObject 2.1.1 (inside jsPDF, with its own SRI). Allowed hosts are fixed by the app's Content-Security-Policy (ADR-0019) | None | — | Feature unavailable offline | — |
| **three.js r128** (bundled, `web/three_r128.min.js`, MIT) | None (inlined in app) | 3D view of «الخرائط التفاعلية» (WebGL) | None | — | No WebGL: the 3D toggle is hidden and the map stays 2D. Pinned copy from npm `three@0.128.0`, sha384 `CI3ELBVUz9XQO+97x6nwMDPosPR5XvsxW2ua7N1Xeygeh1IxtgqtCkGfQY9WWdHu` | — |
| **MapLibre GL JS 5.24.1** (BSD-3-Clause, `web/maplibre-gl.js`, npm `maplibre-gl@5.24.1`) | None (on-demand library from the platform's own repository, ADR-0016) | The one map engine: governorate map of Transactions (CR-2026-264), other maps to follow | None | — | Library or WebGL not available: the previous map of that screen stays. No tile, glyph, sprite or geocoding service is configured | — |
| **Leaflet 1.9.4, leaflet.markercluster 1.5.3, GoogleMutant 0.14.1** (npm, in `lib/` with SRI since CR-2026-310) | Read | Street-level jurisdiction map «خريطة المأموريات» (`tsrf_ofcmap.js`, `simp_ofcmap.js`) | None | — | Map does not open offline. Leaflet's CSS images are inlined, so no image is fetched | — |
| **OpenStreetMap tiles, Esri World Imagery and reference tiles** | Read | Base layers of the jurisdiction map | None | Tile coordinates of the area viewed | Base layer blank | — |
| **Photon geocoder** (`photon.komoot.io`) | Read | Address search on the jurisdiction map when Google Places is not configured | None | The typed address text | Search falls back to local place names | — |
| **Google Maps** | Read | Map links and embeds for offices | API key in bundle (plaintext, RISK-04) | — | Link-only fallback <!-- VERIFY --> | Owner |
| **WhatsApp via Kapso** | Write | *Planned:* WhatsApp copy of update notifications using an approved template from the Apps Script | Kapso API key (keep in Apps Script properties, never in the bundle) | Notification text, recipient phone | — | Not implemented |

## Contract notes

- **Publishing order (rule):** publish sidecar files first, then `vault.json`, then `version.json`. This way a client never sees a vault that points to missing files. <!-- VERIFY that the update centre follows this order -->
- **Freshness:** sidecar files are fetched with a 5-minute cache-buster (`t=floor(now/300000)`). After publishing, users may see old shards for up to 5 minutes.
- **Notices:** type `data` is created automatically on publish (unless `__noNotice`). Type `msg` is created by admins. Notices older than 30 days are pruned on publish.
- **E-mail format:** RTL HTML, sender name "TAX Lens", subject `TAX Lens · تحديث جديد على <platform>` or `رسالة من الإدارة`.


## On-demand libraries (ADR-0011, CR-2026-034)

| Library | File | Loaded from | Integrity |
|---|---|---|---|
| three.js r128 | `lib/three-<hash>.js` | cdn.jsdelivr.net/gh (fallback raw.githubusercontent.com), same repo (CR-2026-170: raw serves text/plain, which browsers refuse to run as a script) | SRI sha384 in `TL_LIBS` |
| pptxgenjs | `lib/pptx-<hash>.js` | same | SRI sha384 |
| MapLibre GL JS 5.24.1 (ADR-0016, CR-2026-264) | `lib/maplibre-<hash>.js` | same | SRI `sha384-nXMl9YiLoSG5KBPTFgvxVuIqQQcqIvo0bFrvoEaGJC6r7IibIzF1S36Zbf/sKBtL` |
| jsPDF | `lib/jspdf-<hash>.js` | same | SRI sha384 |
| mp4-muxer 5.2.2 (MIT, `web/mp4-muxer.js`, npm `mp4-muxer@5.2.2`, package sha512 verified against the npm registry; no network or dynamic code) | `lib/mp4mux-<hash>.js` | same | SRI sha384 `wr0AQH9RBAKio/g7bHM5245MBCU5B/b0Y9u42cTxRYQQJXKEijZvWEJKL9JG26hs` · packs the story video made in the background by «استديو الحكايات» (CR-2026-168) |
| SheetJS xlsx 0.20.3 (CR-2026-331; from cdn.sheetjs.com, the npm registry stops at 0.18.5; the tarball and the CDN file were checked to be identical) | `lib/xlsx-<hash>.js` | same | SRI; workers get the text through `TL_LIBTEXT` (fetch with integrity) |
| JSZip 3.10.1 for workers (CR-2026-310) | `lib/jszipw-<hash>.js` | same | SRI (the page itself uses the bundled copy) |
| pdf.js 3.11.174 and its worker (CR-2026-310) | `lib/pdfjs-<hash>.js`, `lib/pdfwork-<hash>.js` | same | SRI; the worker runs from a blob of verified text |
| qrcodejs 1.0.0 (CR-2026-310, same bytes as github.com/davidshimjs/qrcodejs) | `lib/qrcode-<hash>.js` | same | SRI |
| tesseract.js 5.1.1 + worker + core 5.1.1 (simd-lstm and lstm) (CR-2026-311) | `lib/tess-…`, `lib/tessw-…`, `lib/tesscs-…`, `lib/tessc-…`; English data `lib/tessdata/4.0.0_best_int/eng.traineddata.gz` (npm `@tesseract.js-data/eng@1.0.0`) | same | SRI; worker and core run from blobs of verified text; language data is data, not code |
| Leaflet 1.9.4 + CSS, leaflet.markercluster 1.5.3 + 2 CSS, GoogleMutant 0.14.1 (CR-2026-310) | `lib/leaflet-…`, `lib/leafletcss-….css`, `lib/mcluster-…`, `lib/mccss-….css`, `lib/mccssd-….css`, `lib/gmutant-…` | same (CSS through jsDelivr only: raw serves text/plain) | SRI |

File names carry the first 12 hex of the content SHA-256, so a published file never changes.
