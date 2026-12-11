# Security and Threat Model

Method: STRIDE over the trust boundaries in the [architecture](../architecture/architecture.md). Each risk has an ID, a severity, an owner decision and a recommended control.

## 1. Assets

| Asset | Sensitivity |
|---|---|
| Platform data (aggregated tax figures) | Confidential (government operating data) |
| Single-record lookup (`simpx`) | Confidential (taxpayer-level) |
| User passwords and bundles | Secret |
| GitHub publishing token | **Critical**: lets the holder change the app for every user |
| ElevenLabs, Supabase and Google Maps keys | Secret / restricted |
| App code integrity | **Critical** |

## 2. Trust boundaries

1. **Public internet ↔ repo:** anyone can read every file.
2. **Browser ↔ GitHub API:** admin writes with a token.
3. **Browser ↔ Supabase:** separate auth.
4. **Admin device ↔ source files:** raw data.
5. **Browser ↔ CDNs:** third-party code executed in the app origin.

## 3. Controls in place

- Envelope encryption: AES-256-GCM, one key per platform, PBKDF2 200k ([ADR-0002](../adr/0002-client-side-envelope-encryption.md)).
- Usernames are hashed in the public access list.
- Session re-check every 2 min, idle logout after 30 min, remember-me under a non-extractable key.
- Password changes travel encrypted (RSA-OAEP-256) to the admin.
- Aggregation-only publishing; source files stay on the device.
- Blind index for record lookup.
- Merge and verify on publish; Git history as publish audit.

## 4. STRIDE analysis and risk register

| ID | STRIDE | Threat | Current state | Severity | Recommended control |
|---|---|---|---|---|---|
| RISK-01 | Tampering / Repudiation | Source and `build_single.js` are outside Git. The newest source on the owner's PC is the **16-Nov snapshot**; 34 of the 95 live scripts (including unlock, admin, monitoring, chat and the data update centre) exist **only inside the built `app.html`** ([source map](../architecture/source-map.md)). **Update 2026-11-30:** source recovered from the live bundle into `TAX_Lens_source_2026-11-30.zip` (owner's PC, `local\tools`). It rebuilds build `202611300210` byte-for-byte (`tools/verify_build.sh`) | Recovered and pushed to the **private** repo `fouadelwakil-debug/taxlens-src` | Medium (was Critical); remaining: make every future release go through that repo | Put `web/`, `web2/`, build scripts and Python ETL in a **private** repo. Keep `credentials.csv` and `keys.json` out of Git, in a password manager |
| RISK-02 | Elevation of privilege | GitHub token sits inside admin/uploader bundles. One weak admin password lets an attacker who runs offline guessing push a malicious `app.html` to everyone | Token in field `t` (fine-grained, `taxlens-data` only, expiring Feb 2027). **Since CR-2026-309** it is no longer stored on the device. **Once ADR-0017 is live** a pushed `app.html` without the owner's signature does not run; the token can still overwrite or delete data files (restorable from Git history) | Medium | Set the signing key (ADR-0017); then move the app to its own repository with its own token (ADR-0018, proposed) |
| RISK-03 | Elevation of privilege | Super-admin decided by `username === 'fouad'`; `pay` hidden only by deleting its key in the browser | **CR-2026-313:** the `pay` key is written only into the super-admin's bundle (flag `sa`, username as fallback for older bundles). Admins can still derive every platform key from the admin key box by design | Low | Accept for admins (key custodians); keep the admin group small |
| RISK-04 | Information disclosure | Google Maps API key in plain text in the public bundle | **Checked 2026-11-30:** key is restricted to referrers `https://etax-taxlens.github.io/*` and `http://127.0.0.1:8000/*` (local testing) and to 3 APIs (Maps JavaScript, Geocoding, Places New) | Low | Restrict the key in Google Cloud by HTTP referrer (`etax-taxlens.github.io`) and to the Maps APIs used. Set a quota |
| RISK-05 | Tampering | No integrity check on `app.html`: anyone with repo write access controls every client | **Resolved 2026-12-11 (CR-2026-317):** the portal holds the owner's public key and runs only an app whose ECDSA P-256 signature verifies (ADR-0017); first signed release 202612111600 | Low | Sign every release before `version.json`; a release left unsigned keeps users on the last signed copy, and a device with no saved copy cannot open the app until it is signed |
| RISK-06 | — (maintainability) | Monolith of 95 scripts sharing globals; regressions are likely | — | Medium | Smoke tests (Playwright) per platform before every release; move toward modules |
| RISK-07 | Tampering | CDN libraries (xlsx, pdf.js, tesseract, …) load without Subresource Integrity | **Resolved 2026-12-10 (CR-2026-310, CR-2026-311):** every library loads from `lib/` with pinned versions from npm and SRI; workers (SheetJS, pdf.js, tesseract worker and core) are built from text fetched with an integrity check; tesseract language data (data, not code) comes from `lib/tessdata` | Low | Keep every new library on the same path (rule 4) |
| RISK-08 | Repudiation / availability | `logUrl` is empty, so the Apps Script endpoint is unused. Effects: no activity log or presence; **password-change requests (FR-AUTH-06) cannot be delivered** (they are stored in the script's `pwreq` sheet); automatic update e-mails (FR-NOT) are not sent | **Resolved 2026-11-30 (CR-2026-005):** `logUrl` restored to the live deployment. Root cause: publishing from user management copied the log-URL field into the vault even when it was empty; it now keeps the existing URL | Low | Re-enable the Apps Script log with the log key, or log to Supabase. Keep 12 months |
| RISK-09 | Information disclosure | Offline password guessing against `vault.json` users | **Applied 2026-12-11 (CR-2026-322):** users re-published; all 7 bundles carry `it: 600000` and the pay key only in the super-admin bundle. **CR-2026-312:** 600,000 iterations for new and re-published bundles (count stored per bundle), 12-character minimum for new passwords, 16-character generated passwords | Low after the next user publish | Publish from user management once so every bundle is re-wrapped; replace short passwords as users change them |
| RISK-10 | Information disclosure | Revoked user who kept an old copy of keys can still decrypt future data under the same platform key | Procedure in runbook §5, now with a schedule: after removing anyone who held a platform key, and at least once a year; dates recorded in runbook §5.1 | Medium | Follow the schedule; old ciphertext in Git history stays readable with old keys (accepted) |
| RISK-11 | Information disclosure | Plaintext aggregate counts in `simpr/index.json`, `simpr20/index.json`, `simpx/meta.json` | **Resolved 2026-12-11 (CR-2026-320):** owner's decision to encrypt; the three files are written as `{v:2,iv,ct}` with the simp platform key from the next publish of each; the app still reads the old plain form. Plain copies already published stay in Git history | Low | — |
| RISK-12 | Information disclosure | Supabase row-level security not reviewed; chat may hold shared figures | **Resolved 2026-12-11 (CR-2026-316, CR-2026-320, CR-2026-323):** RLS reviewed: every public table has RLS, `anon` has no table rights, three internal tables have no policy (service role only); the policy helper functions (`me`, `can_see`, `can_post`, `mon_can`) are no longer callable by `anon`. Supabase leaked-password protection does not apply: chat accounts use passwords derived by HMAC on the server, never typed by people (CR-2026-320). Retention: chat messages are deleted after one year by the daily job `tlchat_retention` (`tl_chat_purge`), except messages that carry a task not yet closed (CR-2026-323) | Medium <!-- VERIFY --> | Review RLS on every table; limit `provision` to valid TAX Lens users; define retention |
| RISK-13 | Denial of service | GitHub anonymous API limit (60 req/h per IP) in offices behind one NAT | Falls back to raw host (5-min cache) | Low | Acceptable; document that data may be up to 5 min old for large offices |
| RISK-14 | Spoofing | Blind index lets any `simp` key-holder test whether a registration number exists | By design | Low | Accept; restrict `simp` lookup screen to named users |
| RISK-15 | Information disclosure | Story videos leave the encrypted portal as files sent manually to internal and external parties (ADR-0013). Since CR-2026-191 the studio is open to groups the admin selects, so more people can export | Studio off for every group until the admin enables it; a user exports only stories their keys open; groups without internal permission export the external edition only (enforced in the studio and the renderer, a policy on exports, not a data control); every export goes to `TL_LOG` and the activity log (Apps Script endpoint restored on 2026-11-30, RISK-08) | Medium | Enable the studio only for groups that need it; review the external edition before sending; keep the money filter in step with new scenes; check the activity log for `story_export` entries |
| RISK-16 | Information disclosure | Before CR-2026-191 the leadership narration pack was encrypted with the Transactions key but held spoken Facilitation figures; old versions stay in the public repo history (ADR-0014) | Narration now encrypted per scene with the speaking platform's key; mixed scenes need both keys | Low | Accept: historical aggregates only; do not reuse one pack key for scenes from different platforms |
| RISK-17 | Information disclosure | Facilitation history with registration numbers (last weekly report and Excel archive rows) is kept on the platform for updates from any device (ADR-0015, owner-approved exception to rule 1) | gzip + AES-GCM with a key derived from the admin key, not the platform key; only five archive columns; key id detects key change; logged updates | Medium | Strong admin passwords; update only from trusted devices and do not tick «remember me» on others; rotate the admin key if exposed and re-seed from a folder |
| RISK-19 | Information disclosure | The CSP (ADR-0019) still allows inline scripts, `eval`, and images, media and frames from any https host, so injected code could leak data through an image address or navigation | New, partial control | Low–Medium | Tighten img-src and frame-src to known hosts after a few weeks of `csp_block` logs; move inline scripts to hashes when the build allows |
| RISK-20 | Elevation of privilege | Automatic signing (ADR-0020): whoever can push to `main` of the private `taxlens-src` repository, or change its release workflow, gets an app signed and published | **Accepted 2026-12-11 (CR-2026-321):** the signing key is an encrypted secret of the `release` environment, usable only by jobs on `main`; the deploy key writes to `taxlens-data` only; the admin publishing token (RISK-02) cannot sign; every release is a visible commit by "TAX Lens release". The owner's own key stays as a backup and to re-sign if the CI key is revoked | Medium | Keep push access to `taxlens-src` to the owner and Claude sessions; on suspicion delete `TL_SIGN_KEY`, remove its public key from `PUBKEYS` and re-sign with the owner's key |
| RISK-18 | Information disclosure | The GitHub publishing token, ElevenLabs key and log key were saved in plain text in the admin browser's localStorage, so they stayed on the device after sign-out and any script on the page could read them | **Resolved 2026-12-10 (CR-2026-309):** kept only in the encrypted bundle and in memory; old copies removed at sign-in | Low | Scripts running in the page can still reach in-memory keys while an admin is signed in: closed further by CSP (planned) and RISK-07 |

## 5. Security checklist for every change

- [ ] No secret added to any file in the public repos.
- [ ] New data published only as ciphertext, and only aggregates (unless ADR approved).
- [ ] New platform has its **own key** (ADR-0006).
- [ ] New external call listed in [integrations](../integrations/integrations.md), with SRI if it is a script.
- [ ] Permissions checked by key possession, not by hiding UI.
