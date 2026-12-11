# ADR-0019: Content Security Policy for the app

- **Status:** Accepted (2026-12-10)
- **Deciders:** Platform owner
- **Related:** FR-AUTH-11, NFR-SEC-11, RISK-07, RISK-18, RISK-19, ADR-0011, CR-2026-311

## Context
While a user is signed in, platform keys sit in memory, and for admins so do the publishing token and service keys. Any script that runs in the page, through a compromised library or injected markup, could send them anywhere. The app had no Content-Security-Policy.

## Decision
1. `web/index.html` carries a `<meta http-equiv="Content-Security-Policy">` as the first element after `charset`. The portal writes the app with `document.write`, so the policy applies to the running app.
2. **connect-src** (fetch, XHR, workers' requests) is an allow-list: the GitHub API, raw GitHub and jsDelivr (app data and `lib/`), the Supabase project, Google Apps Script (log and e-mail), ElevenLabs, Photon geocoding, Google Fonts, and Google Maps APIs.
3. **script-src** allows the page's own inline scripts and `eval` (the bundle and some libraries need them), `blob:` for workers built from verified text, jsDelivr, raw GitHub, Google Maps and cdnjs (PDFObject inside jsPDF). **worker-src** is `self` and `blob:`.
4. `object-src 'none'`, `base-uri 'self'`, `form-action 'self'`, manifest from the portal only. Images, media, styles, fonts and frames stay open to `https:` so news thumbnails, map tiles and video embeds keep working.
5. `web/tl_csp.js` records each blocked request once per session to the activity log (`csp_block`), so a legitimate host that was missed shows up quickly.
6. Every new external host must be added to the policy and to `integrations.md` in the same change.

## Consequences
**Positive.** Data and keys can no longer be sent to an arbitrary server with fetch, XHR or a worker. Scripts can be loaded only from the listed hosts.
**Negative.** Inline scripts and `eval` remain allowed, and images, media and frames from any https host can still carry data out in a URL (RISK-19). A missed legitimate host fails until it is added; the log makes this visible.

## Alternatives considered
- **Hashes for every inline script, no `unsafe-inline`:** the bundle has well over a hundred inline scripts and inline handlers; this needs a build change and wider testing.
- **Report-only policy first:** a meta tag cannot be report-only, and the platform has no server for headers.
