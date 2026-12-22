# ADR-0042: The Core Taxation platform («الميكنة الشاملة»), for the owner only

- **Status:** Accepted · built 2026-12-21 (CR-2026-457)
- **Date:** 2026-12-21
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0002 (envelope encryption), ADR-0005 (in-browser ETL), ADR-0006 (platform isolation), ADR-0040 (data centre, the guard)

## Context
The owner received two reports from the Core Taxation system: the forms on the system by form type, status and office, and the cases by case type, status and office, each from the start of the system to the day they were taken. They are counts only (no taxpayer, no identifier, no date), and they will not be sent again. He asked (21 December) for a complete new platform with every analysis these reports allow, seen by him alone, and approved the proposal: a platform of its own with its own key, given to him only, five screens, data entering from «تحديث البيانات» on his device, no source file and no real figure in any repository.

## Decision
1. **A sixth data platform, `core`,** with its own AES key (rule 2). Its screens are an overview, forms, cases, offices and data quality (`web/core_app.js`), with tables and drill-downs only; there is no time series because the reports have no dates.
2. **The key is made when it is first given.** When an admin publishes users and an active user has `core` among their platforms, the admin screen makes a new random key and adds it to the platform key box `pk` (sealed with the admin key), the same way the monitoring key is made. The key is then put in the bundles of the users who have the platform, and in no other.
3. **It is given by name only.** A group that gives «all platforms» (`*`) does not give `core`, and `core` cannot be given to a data owner (ADR-0040): it is not in the data-owner list of the admin screen. Today the owner is its only user.
4. **A key with no box yet is not an error.** Sign-in opens only the boxes that exist; a key for a platform with no box stays in the session, and the platform says that its data has not been loaded yet.
5. **Data enters from the owner's device only.** The update dialog reads the «Core Taxation» folder of the data source folder (or the same two Excel files dropped from any device, recognised by their columns) and aggregates them in the browser (`web/etl_core.js`, ADR-0005). The box holds code tables and counts per form type, status and office, and per case type, status and office, plus a data-quality summary: the grand-total row of each report is checked against the sum of its rows, and a case whose office is not a usable code or a known office name is counted as «unknown office». The files never leave the device (rule 1). If only one report is in the folder, the other part of the published box is kept.
6. **The guard compares totals.** «قبل وبعد» for `core` shows the forms total, the cases total and the as-of date (the newest file date), not a row count.

## Consequences
**Positive.** The data has a home that follows every rule: own key, aggregated figures only, the same update path and guard as the other platforms, and no change for anyone who is not given it.

**Negative.**
- `vault.vault` has a `core` box only after the owner's first update; the docs check accepts the documented platforms with `core` present or not.
- A large share of the cases has no usable office in the source (a cut word or an empty cell). The data-quality screen counts them and the offices screen shows them as «unknown office»; they cannot be placed.
- The reports have no dates, so the platform shows totals to the as-of date and no trends. If dated reports arrive later, that is a new change.
- Local test builds (`build_single.js` with a vault output) now write a `pk` box too, so the admin screen can add a platform key on a test site as it does on the live vault. The release build discards its vault, so the published app is unchanged by this.

## Alternatives considered
- **Put the reports under an existing platform.** Rejected: it would give the figures to everyone with that platform's key (rule 2, ADR-0006).
- **A separate page outside the app.** Rejected: it would sit outside the sign-in, the keys and the signed vault.

## Amendment (CR-2026-459, 2026-12-22)
At the owner's request the platform has a card on the home page, eleven screens in place of five, and no system code on any screen.
- **Home card.** Its figures come from `window.CORE_HOME()`, kept apart from `TLX_INFO`, which shared stories, summaries and messages read. They therefore cannot carry Core Taxation figures by accident. The card needs the platform key, as the platform does.
- **Codes.** The box still holds the code tables (they join the counts to names and sort statuses into classes); the screens cut codes out of names and merge entries that then read the same. The box is unchanged.
- **New analyses** use the same box. No new data, key, permission or service.
