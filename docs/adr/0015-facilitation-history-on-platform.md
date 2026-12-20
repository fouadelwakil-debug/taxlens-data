# ADR-0015: Facilitation history kept on the platform, encrypted with an admin-only key

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Platform owner
- **Related:** FR-DATA-01, FR-DATA-04, FR-DATA-11, ADR-0005, ADR-0007, RISK-17, CR-2026-202

## Context
The owner wants to update the platform from any ordinary device, without the admin PC and without a central folder (ADR-0005 amendment). Five of the six sources only need the new week's files, because their history is already in the published aggregates. The Facilitation (`simp`) calculation is different: it needs the previous weekly report (its `EXCEL` sheet and its layout as the template of the new report) and the archive of weekly Excel differences (`Excel weekly/Template_*.xlsx`). Those files hold registration numbers and were only on the admin PC. The new weekly report also lists the registration numbers of past weeks, so a hashed (blind-index) copy cannot replace them.

## Decision
- An **exception to rule 1**, approved by the owner on 2026-12-08: the minimum Facilitation history is kept on the platform as `simph/state.json`.
- Content: the last weekly report (`.xlsx`), the archive rows with only the five columns the calculation reads (`unique_tax_id`, `district`, `senddate`, `Activity code Level Four`, `type_name`, de-duplicated), the list of archived weeks, and `income_districts.xlsx` (reference table, no personal data).
- Encryption: gzip, then AES-GCM-256 with a key derived by HKDF-SHA-256 from the admin key in the admin bundle (`TL_ADMINKEY`, salt `taxlens-simph`, info `simp-history-v1`). It is **not** the Facilitation platform key, so Facilitation users cannot decrypt it. A key id (`kid`, 64 bits from the same HKDF) detects a changed admin key.
- Written after every successful Facilitation publish (folder or dropped files), read before every Facilitation run. When both a folder and the platform copy exist, the newer weekly report wins and archive weeks already in the platform copy are not added again.

## Consequences
**Positive.** Every source, Facilitation included, updates from any device by dropping only the week's files; the history no longer depends on one PC.

**Negative / risks.** Registration-level data now sits on the platform, encrypted (RISK-17). Anyone with the admin password can decrypt it, as they can already decrypt everything else. Earlier versions stay in the public repository history. The file grows by about one weekly report per week. If the admin key changes, the next Facilitation update must come once from a folder that has the weekly report.

## Alternatives considered
- Blind-index ids (as ADR-0007): rejected; the weekly report must show the real numbers.
- Encrypt with the Facilitation key: rejected; every Facilitation user could decrypt the full list.
- Keep Facilitation on the admin PC only: rejected by the owner.
- Central folder on a network share or approved cloud: rejected by the owner (wants any ordinary device).

## Amendment 2026-12-20 (CR-2026-436): the base of Excel requests is kept too
**Context.** The Excel platform no longer sends `EXcel DATA.xlsx`. Each week a `Template` file arrives with that week's new requests only, to be added on top of the last copy. The archive above keeps only those weekly files, so without the last `EXcel DATA` the Excel figures cannot be computed away from the folder that still holds it.
**Decision (owner, 2026-12-20: «موافق»).** The history also keeps `base`: the rows of the last `EXcel DATA` read, with the same five columns, de-duplicated, and `baseAt` (its date). It is written whenever a Facilitation update read an `EXcel DATA` file, and kept as it is otherwise. A Facilitation update needs the SAP file; `EXcel DATA` is optional: without it the saved base is used, the archive and the new `Template` files are added as before. With neither, the update stops and says to update once from the admin account with the last `EXcel DATA`. Same encryption and key as above; Facilitation users and data owners still cannot read it.
**Consequences.** The file grows by the base once (five columns per Excel request). RISK-17 covers it. A data owner without the admin key still needs `EXcel DATA` in their own folder.
