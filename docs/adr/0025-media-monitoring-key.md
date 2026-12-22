# ADR-0025: Media Monitoring gets a platform key of its own

- **Status:** Accepted; decision 4 (server not locked) and the switching-on card superseded by ADR-0043 on 2026-12-22 (2026-12-12, owner's words «خلي منصة رصد زي المرتبات والعقارية وليها مفتاح لوحدها» and «نفذ مفتاح الرصد»)
- **Deciders:** Platform owner
- **Related:** ADR-0006, ADR-0008, ADR-0024, FR-MON-01, FR-ADM-17, RISK-12

## Context
Media Monitoring opened by itself for anyone who held Transactions or Facilitation, in the app (`build/unlock.js`) and on the server (`mon_can` reads `plats`). The owner needs two users who hold both systems not to see Monitoring. A hide switch would break the rule that permission is a key in the user's bundle.

## Decision
1. **Key.** «الرصد الإعلامي» is a fifth platform in the admin screen. Its 256-bit key is made once, at the publish that turns it on, and kept in the admin-sealed `pk` box beside the other platform keys. It goes into the bundle of each ticked user. It seals no files today (monitoring data lives in Supabase), so it is not offered for rotation and leaves the data-key map at sign-in.
2. **Switching on without locking anyone out.** The card «فعّل مفتاح الرصد» ticks everyone who sees Monitoring today; nothing publishes by itself until the owner unticks whoever should not see it and presses publish. That publish writes `access.mk = 1`.
3. **App.** With `access.mk` set, a non-admin without the key gets no Monitoring (no card, no menu, nothing loaded). Without `access.mk` nothing changes.
4. **Server: not done (owner's decision 2026-12-12 04:10, «مش هنقفله خالص»).** The prepared step below stays in the source as files and is not deployed or applied. `provision.ts` fills `members.mon_plats` from the key, the platforms held and the grants, and returns nothing for a member without the key once `access.mk` is set. Then migration `20261212_monitoring_key.sql` makes `mon_can` rely on `mon_plats` only. Order matters: the function first, the migration after members have signed in again.

## Consequences
**Positive.** Monitoring access follows the key rule; the server can refuse a user without it.
**Negative.** Users whose permissions change sign in again once. The server is not locked (owner's decision): a user without the key who holds Transactions or Facilitation and calls Supabase directly can still read monitoring items; the app does not show them. Accepted risk, recorded under RISK-12.
**Residual.** `access.mk` is a public flag in the vault (it says only that the key is in force).

## Alternatives considered
- **Per-user hide switch:** rejected by the owner; a hidden button is not a permission.
- **Change `mon_can` first:** would close Monitoring for every member until each signs in again.
