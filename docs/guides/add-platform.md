# Guide: Adding a New Platform

Follows [ADR-0006](../adr/0006-platform-registry-and-isolation.md). Example id: `newp`.

## 0. Before coding: open a Change Request
Fill in the [CR template](../governance/change-request-template.md) with these items:
- Data source format.
- Owner team and group.
- KPIs and the questions leadership needs answered.
- Sensitivity of the data, and confirmation that only aggregates will be published.

## 1. Register the platform
Add an entry to `PLATFORMS` in the shell (anchor `TAX Lens shell: sign-in, platform registry`):
```js
{id:'newp', name:'…', en:'…', desc:'…', mark:'…'}
```
Add `<section id="plat-newp" hidden>…</section>` to the page. In v2, add the navigation item in the v2 shell.

## 2. Data
1. Define the data ids, e.g. `newp_weekly`, and their JSON shape. Add them to [data-model §2.2](../data/data-model.md).
2. Write the ETL adapter for the data update centre. It must compute aggregates only, and it must match the reference script if one exists (NFR-MNT-04).
3. Generate a **new random AES-256 key** for `newp`. Add it to `pk` so admins get it, and to the bundles of permitted users.
4. Add `newp` to `vault` and to `PLATFORMS` in `tools/check_docs.py`.

## 3. Permissions
Add a group in `access.groups` if needed (e.g. `newp_team`). Define screens (`s.newp`) and any feature flags.

## 4. Shared features (optional)
Each one needs a small adapter for the new platform:
- Ask-your-data engine (Phase 7)
- Analysis models (Phase 8)
- Story texts (`TL_STORY_TEXTS`)
- Home card
- English phrases (`TL_EN`)
- Monitoring (`grant_mon_newp`)

## 5. Docs and release
- Add `FR-NEWP-*` rows in `tools/requirements.py`, then run `--generate`.
- Update the platform table in [architecture §1](../architecture/architecture.md).
- Follow [runbook §2](../operations/runbook.md) to release.
