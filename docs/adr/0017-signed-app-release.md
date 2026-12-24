# ADR-0017: Signed app releases, checked by the portal

- **Status:** Accepted (2026-12-10); in force once the owner's public key is set in the portal · since CR-2026-465 (ADR-0045) the portal also holds the page that hands the tablets their app file: it is there because the token that publishes data cannot write to it
- **Deciders:** Platform owner
- **Related:** NFR-SEC-06, FR-PORT-04, RISK-02, RISK-05, ADR-0001, ADR-0004, CR-2026-314

## Context
The portal (`etax-taxlens.github.io`) downloads `app.html` from the public `taxlens-data` repository and runs it with `document.write`. Anyone who can write to that repository, including whoever obtains the publishing token kept in admin bundles (RISK-02), can replace the app. A replaced app would run with full access to every user's password and platform keys at sign-in. Nothing checked that the app came from the owner (RISK-05).

## Decision
1. Every release of `app.html` and `app-v2.html` is signed with **ECDSA P-256 / SHA-256** over the exact file bytes. The signatures are published next to the files as `app.html.sig` and `app-v2.html.sig` (base64, the r||s form WebCrypto uses).
2. The **private key is created and kept only on the owner's computer** (`node tools/sign_app.js keygen <file>` in `taxlens-src`), with a backup in the owner's password manager. It is never committed, pasted into a chat or stored in any bundle.
3. The portal holds the **public key** (`PUBKEY` in `index.html`). The portal lives in a different repository (`etax-taxlens.github.io`) that the publishing token cannot write to.
4. With `PUBKEY` set, the portal runs a downloaded app only if its signature verifies; it tries the signature at the pinned commit (jsDelivr, then raw) and then on `main`. The cached copy is stored with its signature (`tl_sig_<ui>`) and verified again on every start.
5. If a new version does not verify, the portal keeps running the last verified copy and shows a notice; with no verified copy it shows the load error. It never runs an unverified app.
6. With `PUBKEY` empty the portal behaves exactly as before, so the change can be deployed first and switched on when the key exists.
7. Release order becomes: commit source → commit `app.html` + `app-v2.html` → sign them on the owner's computer and commit the `.sig` files → commit `version.json`. `lib/` files need no signature: their SRI hashes are inside the signed app.

## Consequences
**Positive.** A stolen token, a compromised CDN path or a mistaken commit can no longer put code in front of users. The chain of trust covers the app and, through SRI, every library it loads.
**Negative.** Every release needs a signing step on the owner's computer (locally, or by Claude through the desktop app's folder access, with the key file staying on that computer). If the private key is lost, a new key must be generated and the portal updated; if it leaks, the same plus a review of releases signed since.
**Residual.** An attacker who can write `version.json` can point users back to an older, validly signed version. Older versions were the owner's own releases, so this is accepted. Signature checking costs well under a tenth of a second.

## Alternatives considered
- **Branch protection with required reviews:** blocks the in-app publisher, which writes to `main` directly.
- **Hash of the app in `version.json`:** written by the same token, so it proves nothing.
- **Push rulesets that forbid the token from touching `app.html`:** GitHub offers them only for private or internal repositories on paid plans; `taxlens-data` is public. See ADR-0018 for the repository split.
