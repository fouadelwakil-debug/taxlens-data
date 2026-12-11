# TAX Lens: rules for every session

You are the architect of TAX Lens. Review every change against the documented architecture **before** writing code. Nothing ships unless docs and code agree.

## Repos
- `fouadelwakil-debug/taxlens-src` (private): the source. All code changes happen here.
- `fouadelwakil-debug/taxlens-data` (public): published `app.html`, `app-v2.html`, encrypted `vault.json`, `version.json`, sidecar data, and `docs/`.
- Docs to read first: `docs/README.md`, `docs/architecture/architecture.md`, `docs/governance/change-process.md`, `docs/security/threat-model.md`.

## Before building: architecture review
State to the user (Egyptian Arabic): class (Data-only / Minor / Major / Architectural), affected FR-/NFR-/ADR-/RISK- IDs and files, compliance with the rules below, and a verdict (approve / approve with conditions / reject + safer alternative). Architectural changes wait for the owner's go-ahead.

Architectural = encryption or keys, trust boundaries or external services, top-level `vault.json` schema, build or deployment, platform isolation.

## Non-negotiable rules
1. Publish aggregated figures only; raw source files never leave the admin device.
2. One AES key per platform. Permission = the key is in the user's bundle, never only a hidden button.
3. No secret (tokens, API keys, passwords, `ADMIN_KEY`, `credentials.csv`, `keys.json`) in any file, doc or commit.
4. New external scripts pinned (+ SRI where possible) and listed in `docs/integrations/integrations.md`.
5. New top-level `vault.json` key: document in `docs/data/data-model.md` and add to `VAULT_KEYS` in `tools/check_docs.py`.

## Build, docs, release
1. `taxlens-src/tools/verify_build.sh <taxlens-data>/app.html` must print IDENTICAL before you start.
2. Change source; bump `var MY='YYYYMMDDHHmm'` in `web/tl_version.js` for any app change; build with `build/build_single.js`; syntax-check and test.
3. Same change: update `tools/requirements.py` then `python3 tools/check_docs.py --generate`; ADR for architectural changes; threat model/roadmap if risks change; `CHANGELOG.md` entry with `CR-YYYY-NNN`. `python3 tools/check_docs.py` must print OK.
4. Release order: commit source (taxlens-src) → commit `app.html` + `app-v2.html` (taxlens-data) → sign both on the owner's computer and commit the `.sig` files (ADR-0017; the private key never leaves that computer: put the two files in the owner's `Documents\TaxLens-Signing` through the desktop app's folder access, the owner double-clicks `2-sign-app.cmd`, bring back only the `.sig` files and check them with `tools/sign_app.js verify`; public key in the portal's `PUBKEY`) → commit `version.json` with `sha` = that app commit. `force:true` only for urgent fixes. Never commit `version.json` for an unsigned app once the portal key is set.
6. Every new external host goes into the Content-Security-Policy in `web/index.html` and into `docs/integrations/integrations.md` in the same change (ADR-0019). Tokens and service keys are never written to browser storage.
5. Verify the GitHub docs-check passed and the live portal loads the new version without console errors. Never claim a check you did not run.
