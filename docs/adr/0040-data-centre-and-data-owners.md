# ADR-0040: The Data Centre: data owners, signed platform data files, the guard

- **Status:** Accepted · built 2026-12-19 (CR-2026-424); amended the same day for the online edition (CR-2026-425, see the amendment at the end); in force once the owner publishes users with at least one data owner
- **Date:** 2026-12-19
- **Deciders:** Owner (Fouad El Wakil), architect
- **Related:** ADR-0002 (envelope encryption), ADR-0005 (in-browser ETL), ADR-0006 (platform isolation), ADR-0023 (signed vault), ADR-0024 (key rotation), ADR-0027 (internal server), ADR-0030 (tablet packages), FR-DATA-13 to FR-DATA-18, RISK-47, RISK-48, RISK-49, CR-2026-424

## Context
Data updates were central. The people who hold the weekly source files are not the admin, yet only an admin (or a user with the old «رفع وتحديث البيانات» switch) could publish. That switch gave its holder the GitHub publishing token and the vault's signing key: enough to rewrite the access list, the notices and every other platform's box, not only their own platform's figures. Nothing checked a file before its figures went out.

The owner asked (19 December) for a full platform for data updates with its own users, whose only role is updating, with permissions, a clear view of the state of every platform's data, and every procedure tied to updating in one place. Decisions taken by the owner the same day:
1. A data owner sees the Data Centre only, not the platform's dashboards.
2. Approval of an update by a second person is optional (left for a later change).
3. Rule 1 changes from «raw files never leave the admin device» to «raw files never leave the device of the admin or of the data owner assigned to that platform».
4. No new outside service: the updates go through the owner's internal server (ADR-0027). A relay on Supabase was proposed and withdrawn.

## Decision
1. **A role: data owner («مسؤول بيانات»), per platform.** The admin screen sets it per user and platform (`dp` in the sealed directory). Its bundle carries the platform keys it needs to lock figures in `dk` when the user does not also view that platform (so the rest of the app, which opens what is in `k`, shows no dashboard), the list `dp`, and a **personal signing key** `ds` (ECDSA P-256, private). It carries **no GitHub token and no vault signing key**. Admins get a personal signing key too.
2. **Who may sign what is in the signed vault.** `access.writers = { <platform>: { <kid>: public JWK } }` (kid = first 16 hex of SHA-256 over the key) and `access.dw = { <userHash>: [platforms] }` for the internal server. Both sit inside `access`, so the vault's signature (ADR-0023) covers them. No new top-level key.
3. **A platform's figures may be published in a file of their own**, `data/<platform>.json`: `{ v:1, p, seq, at, kid, iv, ct, z?, f?, sig }`. `iv/ct/z` are the same box as `vault.<platform>` (AES-GCM with the platform key). `sig` is ECDSA-SHA-256 with the writer's personal key over the fields in a fixed order. `seq` rises by one on every publish of that platform.
4. **Readers decide by signatures, not by where a file came from.** After the vault is accepted, the app reads `data/<p>.json` for every platform named in `access.writers`. The file's box is used instead of the vault's box only when: the shape is exact, the platform matches, the key is listed for that platform, the signature verifies, `seq` is not below the highest this device accepted (`tl_dseq_<p>`), the date is not more than a day ahead, and the file is not older than the vault box (`at`). Otherwise the vault box, signed by the admin, is used and `datafile_rejected` is logged. The vault itself is never modified in memory for this (its signature must still verify).
5. **The internal server is the only way in for a data owner, and it is not trusted with anything.** A data owner signs in to the server like any user (gate secret). The server lets a data owner write only `data/<p>.json` and that platform's side folders, for the platforms in `access.dw`, and never delete. It takes a data file only when it verifies against `access.writers` of the vault it holds and its `seq` is higher than the one it has. It keeps the previous copy and hands earlier copies back to that platform's owner or an admin. The server holds no key that reads or signs figures.
6. **A vault publish never steps a platform back.** Every publish of the vault starts by reading the data files and taking a newer one into the vault box (same `iv/ct`, its `at`), so an admin always builds on the newest figures. A box that a vault publish changes gets `at` = now, so devices know it is newer than an older data file (a key rotation, an admin's own update).
7. **A guard before every publish, for admins and data owners.** The update dialog shows «قبل وبعد» for each table that changed (rows, last date, the largest totals) and stops the publish when the new table is empty or unreadable, its last date went back, its rows were cut by more than 30%, a total dropped to zero, or a column is missing. Unusual moves (a total changing by more than 30%, the same last date with different figures, a date after today) are warnings. An admin may publish past a stop after ticking a box (logged as `data_guard_override`); a data owner may not.
8. **The update log travels with the figures.** The decrypted platform box holds `_m`: the last state of each source (`upd`) and the last 30 updates (`log`: time, who, which sources, the notes, whether it was a return to an earlier copy). It is locked with the platform key like the figures and is not shown as a dashboard table.
9. **One screen: «مركز البيانات».** For a data owner (their platforms) and an admin (all): state of each platform against its expected weekly update, who updated last and when, the log, the files each platform needs, the update button, and «رجّع نسخة سابقة» (an earlier copy kept by the server, verified, signed again with a newer `seq`). A data owner without dashboards lands on this screen.

## Consequences
**Positive.** Updating no longer waits for the admin. A data owner's password opens one platform's figures for writing and nothing else: not the access list, not notices, not other platforms, not GitHub. A wrong file is stopped before it reaches leadership. Who updated what and when is visible to everyone who can read that platform. The old «رفع وتحديث البيانات» switch can now be taken off users who only need to update.

**Negative.**
- Rule 2 («permission = the key is in the bundle, never only a hidden button») has a stated exception: a data owner holds the platform key (needed to lock figures) while the dashboard is not shown. The owner accepted this: a data owner already holds the raw files, which reveal more than the aggregates.
- A data owner's updates live on the internal server. The public copy on GitHub gets them the next time an admin publishes anything from the server (decision 6), not before. Tablets get them from the PC's packages as before.
- **Admins should publish from the internal server once data owners are in use.** An admin publishing from the GitHub portal cannot see data files that exist only on the server, and their box (newer `at`) would replace a data owner's newer figures. The server's sync keeps a platform whose data file here is newer than GitHub's.
- One more kind of key (a personal signing key per writer), kept in the admin-sealed directory and inside bundles.
- The Facilitation history (`simph`, admin key) is still saved by admins only; a data owner updates Facilitation from their device's folder.

**Residual.** A data owner can publish wrong figures for their own platform (the guard reduces accidents, not intent); the admin removes the role and returns to an earlier copy. A stolen data owner password allows the same, for that platform only. `f` (hashes of side files) is defined and signed but not yet filled or checked; side files stay authenticated by the platform key only.

## Alternatives considered
- **A relay on Supabase holding the GitHub token:** a new outside trust boundary and a token in a cloud service; the owner works from the internal server. Withdrawn at the owner's request.
- **Keep giving updaters the GitHub token and the vault key (the old switch):** one weak password could change the access list and every platform.
- **The server signs on behalf of data owners:** the server would hold a key that changes what users see; today it holds none.
- **An asymmetric «drop box» so a data owner never holds the platform key:** someone with the key (the admin) would have to re-lock and publish every update, which is the central step this change removes.
- **Moving every platform out of the vault at once:** more change than needed; the vault box stays the fallback and the admin's path is unchanged.

## Amendment (2026-12-19, CR-2026-425): the same on the online edition
**Context.** The owner asked for the same work on GitHub, to use the online edition too («نفس اللي بنعمله ده هنعمله على GitHub»), and chose between three ways: the GitHub token in the data owner's bundle, a side repository with a checking workflow, or the internal server pushing by itself. He chose the first, per user.

**Decision.**
1. A switch per data owner, «يحدّث من النسخة الأونلاين» (`dgh` in the sealed directory). With it the bundle also carries the GitHub token `t`. It still carries **no vault signing key and no admin key**.
2. Such a data owner publishes `data/<platform>.json` (and the platform's side files) to GitHub in one commit, from the online edition or from the internal server; from the server the same write is copied there at once (the existing publishing copy), and the server checks it like any data file. The new number is above both the server's and GitHub's.
3. Readers on the online edition read `data/<platform>.json` from GitHub and apply decision 4 unchanged. A signed-in session asks only for the platforms it holds keys for. `data/<platform>.json` holding `{"v":0}` is a reserved empty place (so the request is not a 404) and counts as no file.
4. «رجّع نسخة سابقة» on the online edition reads earlier copies from the file's history on GitHub with the session's token.
5. A session that cannot sign the vault always uses the data-file path, with or without a token; the old `upload` switch is unchanged.

**Consequences.** A data owner with the switch works from anywhere and their figures reach online readers and the internal server alike; decision 6 no longer needs an admin publish for them. The token is repository-wide: its holder can overwrite or delete any file in `taxlens-data`. They cannot make any device accept changed figures, access lists or an app: the vault, each data file and the app are checked by signature, and the token signs nothing. What is exposed is availability (files deleted or replaced until restored from Git history), the same exposure RISK-02 records for uploaders, now without the vault signing key. A data owner without the switch still works only through the internal server. The internal server's check of the file it already holds now counts that file only when it is itself correctly signed.

**Alternatives.** A side repository with a workflow that checks signatures and copies (no repository-wide token with users; needs a second repository and two secrets set by the owner, and adds a minute or two per update): offered, not chosen. The internal server pushing to GitHub: the server would hold the token and the PC would have to be on.
