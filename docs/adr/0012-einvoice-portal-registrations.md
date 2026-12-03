# ADR-0012: E-invoice/e-receipt portal registrations for simp taxpayers

- Status: Accepted
- Date: 2026-12-03
- CR: CR-2026-072 · FR-SIMP-05

## Context
The owner wants to know, for each simplified-regime (simp) taxpayer, whether it is registered on the e-invoice / e-receipt portal, and an analysis tab to follow up the ones that are not. The source is the admin's `All_Registered <date>.xlsx` (about 728,000 portal registrations; the owner confirmed it covers the portal used by both e-invoice and e-receipt).

## Decision
- The sheet is read in the admin's browser only (a Web Worker with SheetJS). It never leaves the admin device.
- Only taxpayers that already exist in `simpx` are kept. For each, `simpp/NN.json` stores `[creationDay, delegates, office]` under the same HMAC blind id and shard as `simpx` (ADR-0007), encrypted with the `simp` key.
- `simpp/stats.json` holds the aggregates for the new tab, encrypted with the `simp` key.
- No new key, no new external service, no new top-level `vault.json` key.

## Consequences
- Anyone with the `simp` key can see portal status in the lookup and export the follow-up list (same exposure model as FR-SIMP-04). The export can be hidden per user with feature `simp_actx`.
- Portal registrations of taxpayers outside the simplified regime are not published at all.
- The data is a snapshot; the tab and lookup show its date.
