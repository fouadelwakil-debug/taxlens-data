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
1. Publish aggregated figures only; raw source files never leave the device of the admin or of the data owner assigned to that platform (ADR-0040).
2. One AES key per platform. Permission = the key is in the user's bundle, never only a hidden button.
3. No secret (tokens, API keys, passwords, `ADMIN_KEY`, `credentials.csv`, `keys.json`) in any file, doc or commit.
4. New external scripts pinned (+ SRI where possible) and listed in `docs/integrations/integrations.md`.
5. New top-level `vault.json` key: document in `docs/data/data-model.md` and add to `VAULT_KEYS` in `tools/check_docs.py`.

## Build, docs, release
1. `taxlens-src/tools/verify_build.sh <taxlens-data>/app.html` must print IDENTICAL before you start.
2. Change source; bump `var MY='YYYYMMDDHHmm'` in `web/tl_version.js` for any app change; build with `build/build_single.js`; syntax-check and test.
3. Same change: update `tools/requirements.py` then `python3 tools/check_docs.py --generate`; ADR for architectural changes; threat model/roadmap if risks change; `CHANGELOG.md` entry with `CR-YYYY-NNN`. `python3 tools/check_docs.py` must print OK.
4. Release (ADR-0020): after the docs are ready, push the source to `main` of taxlens-src with `var MY` bumped. The `release` workflow builds, checks docs, signs (CI key, secret in GitHub), and publishes `app.html` + `app-v2.html` + `.sig` + `lib/`, then `version.json`. Never commit those files by hand; then commit the docs to taxlens-data. Put `[urgent]` in the commit message for `force:true`. Emergency only (workflow down): sign with the owner's key through `Documents\TaxLens-Signing\2-sign-app.cmd` (the private key never leaves that computer) and verify with `tools/sign_app.js verify`. Never commit `version.json` for an unsigned app.
6. Every new external host goes into the Content-Security-Policy in `web/index.html` and into `docs/integrations/integrations.md` in the same change (ADR-0019). Tokens and service keys are never written to browser storage.
5. Verify the two "TAX Lens release" commits reached taxlens-data, the GitHub docs-check passed, and the live portal loads the new version without console errors. Never claim a check you did not run.
