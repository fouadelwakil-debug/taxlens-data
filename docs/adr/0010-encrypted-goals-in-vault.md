# ADR-0010: National goals per system, encrypted per platform in `vault.goals`

- **Status:** Accepted (2026-12-01)
- **Deciders:** Platform owner
- **Related:** FR-GEO-07, FR-GEO-08, ADR-0002, ADR-0006

## Context
The Egypt tax map (`tl_leadmap.js`) needs a "goal" measure: how far each governorate is from its share of a national goal. Goals must be shared by all users who can see a system, so they cannot live in `localStorage`. `vault.json` is in a public repository, and goals are not public information.

## Decision
- A new top-level key `goals` in `vault.json`: `{ t, <plat>: {iv, ct}, ... }`. Each entry is AES-256-GCM with **that platform's own key**, so only users whose bundle has the key can read it (rule 2, one key per platform).
- Plaintext of an entry: `{target, date, by}`, a single national number per system. A governorate goal = `target × population share` (CAPMAS population, Oct 2025, published figures in `tl_leadmap.js`).
- Only admins see the «🎯 الأهداف» form; it publishes with `TL_PUBLISH_VAULT` (same path as `layout`). Publishing users keeps the key because the admin tool mutates the live vault.
- `build/unlock.js` exposes the box as `window.TL_GOALS_BOX`; decryption happens in the browser.

## Consequences
**Positive.** Shared goals without a server; no new trust boundary; isolation per platform kept.
**Negative.** Population share is a simple allocation; a governorate with legitimately different potential is judged against its population. Goals are public in size and timestamp (not value).

## Alternatives considered
Plain JSON in the vault (rejected: exposes targets publicly). A Supabase table (rejected: new dependency for four numbers).
