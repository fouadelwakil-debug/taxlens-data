# Data Model and Data Dictionary

All tax data is published as **encrypted JSON files** in `fouadelwakil-debug/taxlens-data`. This document defines each file. `tools/check_docs.py` fails if `vault.json` gains a top-level key or platform that is not listed here.

## 1. File inventory

| Path | Encrypted | Written by | Read by | Notes |
|---|---|---|---|---|
| `version.json` | No | Admin release / force update | Portal, app | `{v: "YYYYMMDDHHmm", force: bool, sha}` |
| `tablet-code.json` + `.sig` | No (names and SHA-256 hashes only; signed) | The `tablet-code` workflow on each change to the tablet's programs (CR-2026-419, ADR-0037) | The PC (to decide whether to send its programs), the tablet's fixed starter | `{kind: "tablet-code", v: "YYYYMMDDHHmm", files: {<name>: <sha256>}}`; `.sig` = base64 r‖s, ECDSA P-256 over the file's bytes, the platform's signing key |
| `server-code.json` + `.sig` + `server-code.bin` | Yes (the bundle: AES-256-GCM, key wrapped to each PC's RSA key; the list holds hashes and wrapped keys only; signed) | The `server-code` workflow on each change to `server/` (CR-2026-423, ADR-0039) | The PC's panel (`server-update.js`); never the tablets | `{kind: "server-code", v, size, sha, iv, tag, keys: [{kid, wk}], files: {<name>: <sha256>}}` |
| `tablet-app.bin` | Yes (AES-256-GCM; its key is wrapped to each PC's RSA key) | By hand with a new app file, rarely (CR-2026-464, ADR-0044) | The PC's panel (`app-file.js`), once, when a tablet is about to be added by scanning; the page `/t/` of the portal, with the key in the owner's square (CR-2026-465, ADR-0045); never the pull | iv (12 bytes), the locked file, tag (16 bytes). The tablets' app file, signed with the app's own key: programs only, no data. Which file it is, with its SHA-256 and the wrapped keys, is in `server/tablet-app.json` in the signed server programs; the page names it by commit, size and SHA-256 (`server/android-app/t-page/files.json`) |
| `updates.json` | No (titles only) | Written with each change (CR-2026-405) | Control panel on the owner's PC | `{note, updates: [{v, cr, d: "YYYY-MM-DD", on: app/server/tablet/tools, ar}]}`: one Arabic line per change, newest first; no figures, names or secrets |
| `app.html`, `app-v2.html` | No (code) | Build | Portal | The same file under two names; the portal picks one by `tl_ui` (CR-2026-467) |
| `vault.json` | Partly (see §2) | Admin publish | App | Access list + platform data + settings |
| `data/<platform>.json` | Yes (the platform's box, AES-GCM with its key; signed) | Data Centre: a data owner on the internal server, or an admin (CR-2026-424, ADR-0040) | App (after the vault), internal server (checks before taking it) | `{v:1, p, seq, at, kid, iv, ct, z?, f?, sig}`: the same box as `vault.<platform>`; `seq` rises by one per publish; `kid` names a key in `access.writers.<p>`; `sig` = ECDSA-SHA-256 with that key over the fields in the order v, p, seq, at, kid, iv, ct, z, f; `f` (optional) = `{path: SHA-256}` of side files. Used instead of the vault box only when it verifies, is not older than the device's last `seq`, and is not older than the box. On GitHub when written by a data owner with the online switch or an admin (CR-2026-425); a server-only update reaches GitHub when an admin publish carries it into the vault. `{"v":0,"p":…}` is a reserved empty place and counts as no file. Where `access.dc.<p>.appr` is set the file must also carry `ap: {kid, at, sig}`: an approver's ECDSA signature over `tl-ap:<p>:<seq>:<sig>:<at>` (CR-2026-427) |
| `data/<platform>.pending.json` | Yes (same form as the data file) | A data owner, where updates wait for approval (CR-2026-427) | Approvers and admins in the Data Centre; never used for display | The signed data file waiting for approval; or `{v:0, p}` (empty); or `{v:0, p, rej:{at, seq, kid, box:{iv,ct}}}` after a rejection, the reason locked with the platform key |
| `simpr/index.json` | No (metadata) | Data update centre | `simp` reports page | Last 12 weekly reports: date, file name, counts per status, size |
| `simpr/<date>.json` | Yes | Data update centre | `simp` reports page | `{v, iv, ct}`: encrypted weekly Excel content |
| `simpr20/index.json`, `simpr20/<date>_{all,ok,wait}.json` | Index no, files yes | Data update centre | `simp` | Subset of registrations above EGP 20 million |
| `simpx/meta.json` | No | Data update centre | `simp` lookup | `{v, n:64, weeks[], asof, records}` |
| `simpx/00..63.json` | Yes, gzip then AES-GCM (`z:1`) | Data update centre | `simp` lookup | Blind-index shards (ADR-0007) |
| `simph/state.json` | Yes, gzip then AES-GCM with an admin-derived key | Data update centre | Data update centre (next Facilitation run) | `{v, kid, iv, ct, at}`; plaintext `{v, asof, base?:[[id,district,senddate,activity,type]], baseAt?, arc:[[id,district,senddate,activity,type]], arcDates[], wk:{name,b}, wkd, dist:{name,b}}` (ADR-0015; `base` since CR-2026-436: the last EXcel DATA, used when no EXcel DATA is chosen) |
| `simpp/00..63.json` | Yes, gzip then AES-GCM (`z:1`), `simp` key | Admin, «المسجلين في الفاتورة» tab | `simp` lookup + tab export | Same blind ids as simpx; only simp taxpayers found on the e-invoice/e-receipt portal: `{id:[creationDay, delegates 1/0, office]}` (ADR-0012) |
| `simpp/stats.json` | Yes, gzip then AES-GCM (`z:1`), `simp` key | Admin | «المسجلين في الفاتورة» tab | Aggregates only: totals, by status, source, type, turnover band, office, activity, timing |
| `story/<plat>[-<lang>].json` (`lead`, `tsrf`, `reta`, `simp`, `pay`, `film`) | Scene audio yes | Admin story tools | Story player, studio | `{v, made, voice, lang, k, scenes:{id:{h, k, iv, ct}}}`; `h` = text hash, which shows when narration is stale; `k` (per scene, v2) = key spec of the platform whose figures the scene speaks, `tsrf+simp` for both (layers in order, `iv` = `iv1.iv2`); pack `k` is the default (ADR-0014) |
| `film/<film>-<print>.bin` (`tsrf`, `simp`, `pay`, `reta`, `lead`) | Yes, AES-GCM with a content key of its own | Release of a film's pictures (`tools/film_pack.py`) | «الحكاية السينمائية» in the Studio | Moving shots, stills and real sounds of one film; no figure (2.4, ADR-0046). Never holds speech |
| `story/<film>-ci.json` (`tsrf`, `simp`, `pay`, `reta`, `lead`) | Yes, each line with the keys of the systems it speaks of | By itself after the data change, on an administrator's device; or the Studio | «الحكاية السينمائية»: preview and file | The narrator of the filmed stories, Arabic only (FR-STORY-26). Same shape as the row above; a scene whose words differ outside has a second line (`<scene>~2`). About 1 to 1.6 MB a film |
| `film/keys.json` | Yes, for administrators only | `tools/film_keys.py` | «ركّب أفلام الحكايات», once | The content keys of the films, sealed with the vault's `pwPub` (2.4) |
| `story/audio/*.mp3` | No | Asset | Story player | Music and sound effects |
| `TAX Lens - نسخة المحادثات - <date>.tlbak` (admin device only, never published) | Yes (AES-GCM with the admin key, gzip) | «إدارة المنصة» → «الإعدادات» → «نسخة احتياطية للمحادثات والرصد» (CR-2026-366) | Restore on the same card | `{app:'taxlens-chat-backup', v:1, at, iv, ct, z}`; inside: `{v:1, app:'taxlens-chat', at, counts, tables:{<table>:[rows]}}` from the Supabase function `tl_backup_export` |
| IndexedDB `tl_studio` (admin device only, never published) | No (local browser storage) | Story studio recorder | «استديو الحكايات» tab | `{id, at, p, lang, ed, ratio, dur, size, name, blob, style}`; `style` = `classic` or `ci` (none on older videos = the original form); last 12 videos; download or share by hand (ADR-0013) |
| `geo/`, `geo2/` | No | Asset | Maps | Public geometry (HDX COD-AB Egypt 2017) + office jurisdictions |
| `launch_*.mp3` | No | Asset | Launch mode | — |

> **Note for the owner:** metadata files that are not encrypted (`simpr/index.json`, `simpr20/index.json`, `simpx/meta.json`) do publish **aggregate counts in plaintext**, for example weekly registrations by status. Confirm that this is acceptable. <!-- VERIFY -->

## 2. `vault.json` schema

```text
vault.json
├── built        string ISO-8601  time of last publish
├── access
│   ├── groups   { <groupId>: { name, platforms: [id|'*'], admin?: bool, off?: [item ids], dc?: 1 } }   dc = a data-centre work group: no dashboards (platforms is empty); its members are data owners of the platforms picked per member (CR-2026-428); the mark only shapes the admin screen and gives no key;   off = items of Transactions, Facilitation and the home screen switched off for the group's members (CR-2026-364; ids from TL_PERM_CAT, no figures)
│   ├── gate     { <userHash>: SHA-256 hex of the user's gate secret }   internal server sign-in gate (CR-2026-375, ADR-0027); the secret itself is only inside the bundle (g) and the sealed directory (gk)
│   ├── gw       [ <userHash> ]   who may write on the internal server (admins and data uploaders)
│   ├── writers  { <platform>: { <kid>: { kty, crv, x, y } } }   public halves of the personal signing keys allowed to sign that platform's data file `data/<platform>.json`: its data owners and the admins; a key may carry `a: 1` (an admin's) or `ap: 1` (an approver's, CR-2026-427); kid = first 16 hex of SHA-256("tl-w:"+x+"."+y) (CR-2026-424, ADR-0040)
│   ├── dc       { <platform>: { every?: days, day?: 0-6, appr?: 1, g?: { big?: %, shrink?: %, noDown?: 1 } } }   the Data Centre's settings per platform: expected update, approval required, and the guard's limits (CR-2026-427, CR-2026-430); set by the admin, signed with the vault
│   ├── dw       { <userHash>: [platforms] }   data owners: the platforms each may write a data file and side files for on the internal server; they are not in gw and cannot write the vault (ADR-0040)
│   │            current: admin, ret_team (tsrf), reta_team (reta)
│   └── users    { <SHA-256("tl:"+username) hex>: { salt, iv, ct, rev, it, cx, vk } }
│                ct = AES-GCM(KEK, UserBundle); KEK = PBKDF2-SHA256(password, salt, it); it = 600 000 for bundles written since CR-2026-312, missing = 200 000
│                rev increments on every admin change → triggers sign-out of open sessions
│                vk = 1 when the bundle carries the vault signing key `vp` (CR-2026-342); a user publish rebuilds bundles without it
│                cx = AES-GCM(boxKey, { cv: SHA-256(chat secret) hex, k: [platforms], a, x, name }) — the chat server's view of the user (CR-2026-326, ADR-0021); boxKey = HMAC(service-role key, "chatbox:v1") is known to the chat server and fetched by an admin when publishing users
├── vault        { tsrf|reta|simp|pay|core: { iv, ct, at? } }   core only after its first update (ADR-0042)
│                  AES-GCM(platformKey, PlatformData); at = ISO time, written when a vault publish changed that box (since CR-2026-424), so a device can tell it from an older or newer data file (ADR-0040)
├── admin        { iv, ct }   AES-GCM(adminKey, directory of users: name, group, platforms, …)   a user record may hold xo = { on: [ids], off: [ids] }, its differences from its group (CR-2026-364)
├── pk           { iv, ct }   AES-GCM(adminKey, { <platform>: platformKey })  lets admins gain keys of new platforms
├── pwPub        JWK RSA-OAEP-256 public key   for password-change requests
├── pwPriv       { iv, ct }   private key wrapped with adminKey
├── notices      [ { id, plat: <id>|'all', type: 'data'|'msg', at, tx: { iv, ct } } ]   kept 30 days; tx = AES-GCM(platformKey of plat, text) since CR-2026-325; plat 'all' keeps a plain `text` (admin messages to everyone, no figures). Older entries with a plain `text` are still read and are sealed at the next publish
├── uiAll        'v2'         written by every user publish; nothing chooses by it since there is one shell (CR-2026-467), kept so that the file's form does not change
├── story        story settings (voices, enabled platforms, scenes on/off, scene order per story: order.<plat>=[scene ids], for stories without a shot cut; shot order of a story cut in shots: shots.<plat>=[shot names], set from the Stories Studio, CR-2026-396)
├── upd          update metadata (source file names and times): { v: 2, iv, ct } = AES-GCM(adminKey, …) since CR-2026-325; the plain form is still read
├── layout       (optional) layout settings
│   (each vault.<plat> box may carry z:1 = JSON gzipped before AES-GCM; readers accept both, CR-2026-035)
│   (the decrypted box of any platform may hold `_m`, a JSON string: { v:1, upd: { <sourceId>: { mtime, sig, at, files? } }, log: [ { at, by, src: [sourceIds], notes: [text], via: 'do'|'admin'|'rollback' } ] (last 30), guide?: the admin's note for the data owner (CR-2026-427) }: the update log of that platform. The app reads it into memory as `TL_DMETA.<plat>` and does not show it as data; ADR-0040)
│   (since CR-2026-431 a log entry may also carry `ch`: [ { n: <table · column>, a: <before>, b: <after> } ] (up to 3 biggest moves in totals), and `_m` may hold `hist`: { <table key>: [ { at, r: <rows>, s: { <column>: <total> } (up to 6) } ] (last 8 updates), read by the guard to tell a usual move from an odd one)
│   (since CR-2026-430 a log entry may also carry `late: 1`, `gw: <n>`, `gs: <n>`, `ov: 1`, `rej: 1`: after its expected time, guard warnings, guard stops before it on that device, published past a stop by the admin, sent again after a rejection)
│   (since CR-2026-429 `_m` may also hold `shape`: { "<sourceId>:<kind>": { <sheet or '*' for the first sheet>: [column headings at the last successful update] } } and `dict`: { <sourceId>: { f: { <evened-out actual file name>: <expected name> }, n: { <evened-out name without digits>: 1 } (a file type picked by hand), s: { <actual sheet>: <expected> }, c: { <sheet>: { <actual heading>: <expected> } } } }: names confirmed by a user; headings and names only, no figures)
│   (the decrypted simp box may hold `_ik`: the HMAC key of the blind index, kept from before the first rotation so lookup ids stay the same; the app reads it into memory as `TL_IKEYS.simp` and does not show it as data, ADR-0024)
├── goals        (optional) national goal per system, each {iv, ct} encrypted with that platform's key (ADR-0010)
├── logUrl       Apps Script endpoint for the activity log ('' = off)
├── ops          { iv, ct }   AES-GCM(adminKey, { vs: ECDSA P-256 private JWK, vp: public JWK, vAt, rot: { <platform>: ISO date of last rotation }, retired: { <platform>: [ { k: old key, until } ] }, pending?: { p, k, at } }) — vault signing key (CR-2026-342, ADR-0023) and platform key rotation (CR-2026-344, ADR-0024): `pending` holds the new key while a rotation is under way; `retired` lets «رجوع» re-encrypt an older box with the current key
├── seq          integer      raises by one on every publish; devices refuse a vault with a lower number than they have accepted (ADR-0023)
└── sig          base64       ECDSA-SHA-256 with `vs` over JSON.stringify(vault without `sig` and `built`) (ADR-0023)
```

### 2.1 UserBundle (decrypted, in memory only)

| Field | Meaning | Present for |
|---|---|---|
| `name`, `group` | Display name, group id | All |
| `k` | `{ platform: base64 AES key }` | All (only permitted platforms; `pay` only for the super-admin since CR-2026-313) |
| `sa` | `1` marks the super-admin (since CR-2026-313; older bundles fall back to the username) | Super-admin only |
| `a` | Admin key | Admins |
| `t` | GitHub token used to publish. Kept in memory only after sign-in, never in browser storage (CR-2026-309) | Admins, uploaders, and data owners with «يحدّث من النسخة الأونلاين» (`dgh`, CR-2026-425; without `vs`) **(sensitive, RISK-02, RISK-47)** |
| `lk` | Apps Script `ADMIN_KEY`: reads the activity log, presence and password requests; sets e-mail recipients | Admins |
| `el` | ElevenLabs API key. Kept in memory only (CR-2026-309) | Story admins **(sensitive)** |
| `s` | Allowed screens per platform `{tsrf:[tabIds], …}`; `null` = all | Per user |
| `x` | Disabled features / grants (`grant_force`, `grant_announce`, `grant_studio`, `grant_mon_<plat>`); since CR-2026-364 also the switched-off items of TL_PERM_CAT (`tab:<plat>:<page>`, `ana:<plat>:<page>:<id>`, `map:…`, button ids) from the group and the user's exceptions | Per user |
| `g` | Gate secret for the internal server (256 bits, base64url); the vault holds only its SHA-256 in `access.gate` (CR-2026-375, ADR-0027) | Per user |
| `r` | Can generate reports | Per user |
| `cs` | Chat secret, 256 random bits (base64url). The chat signs in with it instead of the password (CR-2026-326, ADR-0021) | All, from the first user publish after CR-2026-326 |
| `pd` | Padding so every bundle is at least 2 KB and a multiple of 1 KB; the admin bundle no longer stands out by size (CR-2026-328) | All |
| `vp` | Public key that signs the vault (ECDSA P-256 JWK). Sign-in verifies the vault with it, then the device remembers it (ADR-0023, CR-2026-342) | All, from the first user publish after CR-2026-342 |
| `vs` | Private key that signs the vault. Kept in memory only after sign-in **(sensitive)** | Admins and uploaders (same rule as `t`) |
| `dp` | Platforms this user is data owner of (CR-2026-424, ADR-0040) | Data owners |
| `dk` | `{ platform: base64 AES key }` for platforms in `dp` that the user does not view: used only by the Data Centre to lock figures; the app shows no dashboard for them | Data owners without that platform in `k` |
| `ds` | Personal signing key (ECDSA P-256 private JWK) that signs platform data files. Kept in memory only after sign-in **(sensitive)**; its public half is in `access.writers` | Data owners and admins |
| `dalt` | `1` marks a backup data owner: notices only when a platform is late (CR-2026-430) | Backup data owners |
| `ui` | Not read and not written since CR-2026-467: there is one design (ADR-0009, FR-UX-43). A bundle or a user record made earlier may still hold it (`current`, `lens`, `motion`, `legacy`, `clean`, `pro`, `lux`); it has no effect, and a bundle loses it at the next user publish | Old bundles |

### 2.2 PlatformData (decrypted)

Every platform blob decrypts to `{ <dataId>: dataset }`. Each dataset is registered in `window.TL_DATA` and read by modules through `dash.data(id)`. Known data ids: `daily` (tsrf daily sheet), `tsrf_appts`, `reta_snapshots`, `reta_actions`, `geo`, and `film_tsrf`, `film_simp`, `film_pay`, `film_reta`, `film_lead` (below). <!-- VERIFY: complete list per platform by decrypting a sample in the admin console with `TL_PLATKEYS` -->

**Interactive maps (CR-2026-269).** The interactive maps of every platform draw these same boundaries (`TL_EG_GEO`), projected into the renderer's frame; the earlier hand-drawn paths (`TL_EG_PATHS_FB`) are a fallback only. Shapes are for display; figures are joined by governorate name. Known limit of the source file: Luxor is drawn at about 589 km2 (the valley strip), far below the area in the governorate profile of the planning ministry (5,428 km2); a newer official boundary file would be needed to change it. <!-- VERIFY Luxor extent -->

**Map geometry (ADR-0016, CR-2026-264).** `geo/` holds the administrative boundaries (HDX COD-AB Egypt, dataset `cod-ab-egy`, sourced from CAPMAS and published by OCHA; levels 0 to 3, `EG…` codes). Levels 0 and 1 are embedded in the app as `TL_EG_GEO` (`web/tl_eg_geo.js`, coordinates rounded to 4 decimals, the Luxor feature matched to the platform's governorate name) and are the only geometry for national and governorate maps. `geo2/` holds tax-jurisdiction coverage shapes (`T…` codes) for the jurisdiction lookup; they are not administrative boundaries and are not used for choropleths. <!-- VERIFY: record the licence text shown on the HDX dataset page -->

**Parts a source can feed: `geo.cap` (CR-2026-386).** The merged map data carries `cap: {amt, val, frtx, uid}`: whether the source files held tax due, transaction value, the passport column (foreign transactions) and a person-level ID in both files. When a part is `false` its fields are left out (`offices[].tax` absent, `imap.pt` and `imap.vb` empty, `frTx` and `frn.tx` null, `chn.conv` absent, `chn.uniq` false) and the screens do not draw the analyses that need it. An aggregate without `cap` (published before CR-2026-386) carries every part. `cap` is a field inside the `geo` dataset, not a top-level vault key.

**Value bands in `geo` (CR-2026-263).** The disposals sheet carries `trans_value` in piasters. The aggregate's value bands (`frn.tx.*.bins`, `imap.vb`) are counted on pounds from CR-2026-263 on, and such an aggregate carries `vu: 1`. An aggregate without `vu` was banded on piasters, so the screens name its bands by what they hold in pounds (under 50 thousand / 50 to 200 thousand / over 200 thousand, and the six map bands likewise). **Amounts (CR-2026-266).** The sheet's tax due and transaction value are in piasters. Aggregates built from CR-2026-266 on are summed in pounds and carry `mu: 1`. An aggregate without `mu` holds the amounts as read; `TSRF_GEO_DATA()` (and the screen's own reader) divides `offices[].tax`, `frTx.tax`, `frn.tx.*.tax`, `frn.tx.*.val`, `frn.tx.*.top` and `imap.pt` by 100 when it is read and marks the copy with `mu`, so nothing is divided twice. Counts are never touched.

**Per-year counts in the simp dataset: `actY` (CR-2026-450).** `actY` is `{ "<year>": { n, sap, xl, uniq, na, acts, top: [[activity, n, sap, xl], ...] } }`, keyed by the year of submission: requests, their SAP and Excel parts, distinct taxpayers, requests with no activity, the number of activities with 5 requests or more, and the 40 largest of them. Counts only; an activity with fewer than 5 requests is not written, and no identifier is. A dataset without `actY` was built before this change. **Dates in `simpx` records.** A form's `s` (submitted) and `m` (changed) are day serials read from a number, a text date (day-first or year-first) or a date cell; a record published between 20 December 2026 and the first update on this version may carry `s: null`.

**Core Taxation box: `core` (CR-2026-457, ADR-0042).** The `core` platform decrypts to `{ core: "<JSON text>", _m? }`; the text is `{ v:1, asof, F:[[form, status, office, n]], C:[[caseType, status, office, n]], fc:[[code, description]], sc:[[code, status]], oc:[[code, name]], ct:[[code, description]], cs:[[code, description]], dq:{ forms:{rows, used, total, totalRow, totalOk, noStatus, noStatusN, noOffice, bad}, cases:{…, office:{code, codeN, name, nameN, cut, cutN, none, noneN, unmatched, unmatchedN}} } }`. `F` and `C` hold indexes into the code tables (`-1` = unknown office) and a count; `asof` is the newest source file date. Counts only: no taxpayer, no identifier.

**Keys of the filmed stories: `film_<film>` (CR-2026-474, ADR-0046).** `"{\"k\":\"<base64, 32 bytes>\"}"`: the content key of the sealed picture package of one film. Each lies in the box of its platform; `film_lead` lies in the `tsrf` box. Not a dataset: `dash` does not read it, and `TL_ENCRYPT_PLATFORM` keeps it when a screen writes the whole box again.

### 2.3 Platform index files (CR-2026-320)

`simpr/index.json`, `simpr20/index.json` and `simpx/meta.json` are `{ v: 2, iv, ct }`: AES-GCM with the simp platform key over the JSON the app uses (`list` of weekly reports with counts, or `weeks`, `asof`, `records`). The app also reads the older plain form (`v: 1`).

### 2.4 Picture packages of the filmed stories (CR-2026-474, ADR-0046)

`film/<film>-<first 12 of its SHA-256>.bin` is `iv` (12 bytes) + AES-256-GCM ciphertext of: `TLFP`, the length of the table (u32, little endian), the table (JSON: for each part `n` name, `k` `v` moving shot / `i` still / `a` sound, `o` where it begins, `z` its size, or the size of each picture of a shot, `key` its whole pictures, `c` codec, `d` its avcC), then the parts. Shots are H.264, 1920 by 1080, 24 pictures a second. The app names each file with its size, SHA-256 and the print of its key (`web/ci/08_packs.js`). `film/keys.json` is `{ v:1, ek, iv, ct }`: the five content keys as JSON, sealed with a one-time AES key, itself sealed (RSA-OAEP, SHA-256) with the vault's `pwPub`. Made by `tools/film_pack.py` and `tools/film_keys.py`; the open keys are in no repository.

## 3. Client-side storage

| Store | Key | Content |
|---|---|---|
| Cache Storage `tl-v1` | `app-v1`, `app-v2`, `vault` | Cached app and last vault (offline) |
| Cache Storage `tl-shell-v3` | portal shell files | Service worker |
| Cache Storage `tl-film` | `film/<film>-<print>.bin` | The sealed picture package of each film that was opened (ADR-0046); an earlier one of the same film is removed |
| localStorage | `tl_ci_style` (the style chosen in «استديو الحكايات», its quality and hidden scenes; not secret, CR-2026-469); `tl_vpk` (public key that signs the vault) and `tl_vseq` (highest vault `seq` this device accepted), not secret (ADR-0023); `tl_ui`, `tl_sz`, `tl_cv_<ui>`, `tl_sig_<ui>` (signature of the cached app, ADR-0017), dismissed notices | Preferences, cached version. Never tokens or service keys: `tl_gh_token`, `tl_el_key` and `tl_log_key` are removed at sign-in (CR-2026-309); the chat refresh token lives in memory only and old `tlchat_rt_*` entries are removed (CR-2026-327) |
| sessionStorage | `tl_resume` (only for the reload after an app update) | `{u, iv, ct, plat, tab, y, ts}`: the session bundle encrypted with a one-time non-extractable key from IndexedDB `tl_resume`; both are deleted on the next load (CR-2026-327). A plain copy is never written or accepted |
| IndexedDB | remember-me key + encrypted password; one-time resume key `tl_resume` (CR-2026-327); folder handle for data update centre; dismissed notices | Non-extractable keys |

## 4. External data (Supabase)

| Object | Type | Use |
|---|---|---|
| `monitor_items` | REST table (read) | Monitoring items: posts, comments, videos with tone and topic |
| `provision` | Edge function | Signs a TAX Lens user in to the chat server if the owner opened chat (`grant_chat`) or monitoring (`mon` key) for him; the owner always, by his chat profile or by his signature (ADR-0043) |
| `monitor_topics` | REST table (admin write, RLS) | Custom monitoring topics (`t_xxxxxx` ids). `plat` on monitor tables accepts these ids; `mon_can()` lets everyone with monitoring see topics whose viewers = `mon`. Delete via RPC `tl_mon_topic_delete` (admin) |
| `monitor_ingest` | Edge function | Receives monitoring runs and comments |
| Chat tables | REST | Channels, messages, tasks <!-- VERIFY table names and RLS --> |

## 5. Source files (never published)

| Platform | Source | Location |
|---|---|---|
| tsrf | `tasrofat.xlsx`, sheet "Daily Data"; `retr.xlsx`; "Appointments Detials" export | Admin "Data Source" folder |
| simp | Weekly "ارقام_تسجيل_مقدمي_نموذج_المحاسبة_<date>.xlsx" | Same |
| reta | RETA performance report `.pptx` | Same |
| pay | Weekly "إحصائيات تشغيل المنظومة" PDF | Same |
| core | The forms report (column «Form Bundle Type») and the cases report (column «Case type Description») from the Core Taxation system, Excel | «Core Taxation» folder of the same Data Source folder (ADR-0042) |
