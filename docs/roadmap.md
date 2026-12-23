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
| 12 | **Proposed, waits for the owner's go-ahead (2026-12-23):** pairing a new tablet by one scan. «أضف تابلت» and a name show a QR code; the tablet's camera opens a page of the owner's PC on the office network, the app downloads from that PC carrying a one-time ticket, and at its first opening it takes its pairing and the whole local copy from the PC. No new mailbox: new tablets use one already registered in the panel, each with its own key. When an app is opened with internet it takes what is waiting before it opens the platform. Changes ADR-0031 (one mailbox per tablet), ADR-0038 (what the window hands out), RISK-40, RISK-45; needs one new app file. The owner declined the online edition on the tablet the same day («انا عاوز التابلت يكون مرتبط بالنسخة المحلية بتاعتي») | ADR-0030, ADR-0031, ADR-0038, RISK-40, RISK-45 | — |
| 13 | The online edition: ready to open without a connection after the first visit on a device, not the second (NFR-AVL-02) | NFR-AVL-02, FR-PORT-01 | — |

## Open questions for the owner (`<!-- VERIFY -->` items)

1. ~~Is logging intentionally off?~~ Answered: no, publishing had erased it by mistake. Fixed.
2. Are plaintext counts in `simpr/index.json`, `simpr20/index.json` and `simpx/meta.json` acceptable to publish?
3. What is the password policy and who issues passwords?
4. ~~What is `lk` used for?~~ Answered: it is the Apps Script `ADMIN_KEY`.
5. What are the Supabase table names and RLS policies, and how long is chat kept?
6. When will `pay` be released to users?
7. Are the original Python scripts still used? If so, who keeps them identical with the in-browser ports?
8. Was any alternative to GitHub (e.g. government hosting) required or rejected formally?
