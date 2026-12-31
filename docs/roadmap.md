# Roadmap and Open Questions

## Recommended roadmap (by risk reduction)

| # | Item | Addresses | Effort |
|---|---|---|---|
| 1 | ✅ Done 2026-11-30: recovered. Pushed to private repo `fouadelwakil-debug/taxlens-src`. Recover the 34 missing scripts from the live `app.html` into source files; then put all sources, build scripts, ETL and `TAX_Lens_Log.gs` in a **private** Git repo (without `credentials.csv` / `keys.json`) | RISK-01 | 1 day |
| 2 | ✅ Checked 2026-11-30: Maps key already referrer- and API-restricted; GitHub tokens already scoped to `taxlens-data` contents with expiry. Open: stop the token from writing `app.html` (publish endpoint, item 8) | RISK-04, RISK-02 | — |
| 3 | Verify `app.html` SHA-256 from `version.json` in the portal; branch protection | RISK-05 | 1 day |
| 4 | ✅ Done 2026-11-30: activity logging re-enabled | RISK-08 | — |
| 5 | Automated smoke tests (Playwright) + docs check in CI | RISK-06, NFR-MNT-03 | 2 days |
| 6 | PBKDF2 → 600k iterations + password policy; key-rotation tool | RISK-09, RISK-10 | 2 days |
| 7 | Review Supabase RLS + retention | RISK-12 | 1 day |
| 8 | Publish data through a restricted endpoint, not a raw token | RISK-02 | 3 days |
| 9 | WhatsApp notifications via Kapso (template, opt-in numbers) | Feature | 2 days |
| 10 | Migrate the bundle to modular sources with a bundler | RISK-06 | 2–3 weeks |
| 11 | Bind biometric sign-in to the authenticator (WebAuthn PRF) on devices that support it; try it on iPhone, Android, Windows Hello and Mac. In the tablet app, the same with an Android keystore key that opens only after the fingerprint | RISK-32, RISK-41 | 3 days |
| 12 | ✅ Done 2026-12-24 (CR-2026-464, ADR-0044): a second way of adding a tablet, by one scan of a square on the panel; the first way is unchanged. The next day (CR-2026-465, ADR-0045) a third one: a square that is taken along, for a tablet on any network. Still to do by the owner: renew the app of the tablets whose app file is old, by either | ADR-0044, ADR-0045, RISK-51, RISK-52 | — |
| 13 | The online edition: ready to open without a connection after the first visit on a device, not the second (NFR-AVL-02) | NFR-AVL-02, FR-PORT-01 | — |
| 14 | Register the tablet app with Google as its developer before the rule for apps installed from outside the Play store reaches Egypt (announced for 2027) | ADR-0044 | — |
| 15 | Sign the start page that travels inside the tablets' packages (as the tablet's programs are, ADR-0037), so that whoever gets hold of a pairing cannot give a tablet a false one | RISK-40, RISK-52 | 1–2 days |
| 16 | The online edition kept whole by the browser on request («نسخة كاملة على الجهاز ده»), so that a laptop, an iPhone or an iPad works without a connection with no program and no flash drive. It goes with item 13 | NFR-AVL-02, NFR-AVL-04, ADR-0047 | 3 days |
| 17 | «ربط جهاز» (CR-2026-476) as a page of the control panel, so that its programs come with «حدّث السيرفر» like the others; and the lock of the laptop's secrets (`laptop/keep.js`) inside the tablets' programs | ADR-0047, ADR-0048, RISK-55 | 1–2 days |
| 18 | The tablets' app on phones: try it on a real Android phone; and renew its engine (`libnode.so` of nodejs-mobile 18.20.4 is built for memory pages of 4 KB, read from the package on 2026-12-31), so that it also suits devices with pages of 16 KB, where Android warns about such an app or may not open it | ADR-0030, ADR-0045 | 1–2 days |

## Open questions for the owner (`<!-- VERIFY -->` items)

1. ~~Is logging intentionally off?~~ Answered: no, publishing had erased it by mistake. Fixed.
2. Are plaintext counts in `simpr/index.json`, `simpr20/index.json` and `simpx/meta.json` acceptable to publish?
3. What is the password policy and who issues passwords?
4. ~~What is `lk` used for?~~ Answered: it is the Apps Script `ADMIN_KEY`.
5. What are the Supabase table names and RLS policies, and how long is chat kept?
6. When will `pay` be released to users?
7. Are the original Python scripts still used? If so, who keeps them identical with the in-browser ports?
8. Was any alternative to GitHub (e.g. government hosting) required or rejected formally?
