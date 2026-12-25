# ADR-0020: Automatic build, signing and publishing on GitHub

- **Status:** Accepted (2026-12-11, owner's approval)
- **Deciders:** Platform owner
- **Related:** ADR-0017, ADR-0018, FR-PORT-04, FR-PORT-05, NFR-SEC-06, RISK-02, RISK-05, RISK-20, CR-2026-321

## Context
ADR-0017 made every release depend on a double-click on the owner's computer. The owner found this tiring, and it blocks releases when the owner works from a phone or the computer is off. Several Claude sessions release every day, so the manual step also queues releases behind one another.

## Decision
1. A workflow `release` in the private `taxlens-src` repository runs on every push to `main` that touches `web/` or `build/`. When `var MY` is newer than the published version it builds `app.html` with the same inputs as `tools/verify_build.sh`, syntax-checks it, runs `check_docs.py`, signs `app.html` and `app-v2.html`, verifies the signatures against the keys in the portal, and publishes app, `.sig` files and `lib/`, then `version.json` pinned to that commit. `[urgent]` in the commit message publishes with `force:true`.
2. The workflow signs with a **second key made only for it**. It is created on the owner's computer by `3-setup-auto-sign.cmd` and stored directly as the encrypted secret `TL_SIGN_KEY` of the GitHub environment `release`, which only jobs on `main` can use. No copy stays on the computer, in a file, a chat or a log.
3. The workflow writes to `taxlens-data` with a **deploy key** limited to that repository (`TL_DATA_DEPLOY_KEY`), not with a personal token.
4. The portal keeps a list `PUBKEYS` and accepts a signature from any key in it: the owner's key (kept as backup, ADR-0017) and the CI key.
5. Sessions release by pushing source. They no longer commit `app.html`, `.sig` files or `version.json` by hand; that path stays for emergencies (runbook §5a).

## Amendment (2026-12-11, CR-2026-341): platform test before signing
After the syntax check, the workflow runs `tools/ci_test.sh`. It builds a test copy of the app with two test users on dummy data, serves it on `127.0.0.1` with the app's `lib/` folder, and walks every platform and side-menu item in Chromium (Playwright 1.63.0 from PyPI, Chromium from Playwright's download). Two users walk every item, including hidden ones: the owner, who sees everything, and an ordinary user. Since CR-2026-467 the walk also fails when a platform the user holds does not open, when one the user does not hold does, or when an ordinary user is shown admin or the studio (before that the second user walked the visible items in the temporary `current` design). Any uncaught page error, any request blocked by the Content-Security-Policy, or a token left in `localStorage` fails the step, and nothing is signed or published. The JSON reports are kept as a workflow artifact for 14 days. The run adds about five minutes to a release.

## Consequences
**Positive.** Releases need no action from the owner and work from any device. One serialized workflow (`concurrency: release`) publishes, so concurrent sessions cannot interleave app and `version.json` commits. The admin publishing token (RISK-02) still cannot sign.
**Negative.** Trust moves from "has the owner's computer" to "can push to `main` of `taxlens-src`" (RISK-20). Workflow runs cannot be read by Claude through its GitHub proxy; Claude checks a release by the commits it leaves in `taxlens-data`.
**Residual.** Between the app commit and the `version.json` commit the docs check reports the version as not yet recorded; it passes on the next commit, as with manual releases.

## Alternatives considered
- **Auto-sign on the owner's computer** (a watcher signs whatever lands in the folder): still needs the computer on, so it does not solve releasing from a phone.
- **Keyless signing (Sigstore, GitHub attestations):** verifying them in the browser needs transparency-log and certificate checks the portal cannot do simply.
- **Signing in `taxlens-data`'s own workflow:** anyone who can push there, including the publishing token, could get an app signed; this would undo ADR-0017.
