# TAX Lens: Architecture Document

Structure follows arc42. Diagrams follow the C4 model, written in Mermaid so they are versioned with the text.

---

## 1. Introduction and Goals

**Purpose.** TAX Lens is a single analytics portal that tracks the operation of Egyptian tax systems for leadership and operating teams. It combines what used to be separate dashboards. Each user signs in once and sees only the platforms they are authorised for.

**Platforms (modules)**

| ID | Name (AR) | Name (EN) | Status |
|---|---|---|---|
| `tsrf` | التصرفات العقارية | Real-Estate Disposals | Live |
| `reta` | الضرائب العقارية | Real-Estate Tax Authority (e-declaration) | Live |
| `simp` | التسهيلات الضريبية | Simplified Tax Regime registrations | Live |
| `pay` | منظومة المرتبات | Payroll System | Built, hidden for everyone except super-admin |
| `core` | الميكنة الشاملة | Core Taxation (forms and cases on the system, historical) | Built, given by name only; today the owner only (ADR-0042) |
| `mon` | الرصد الإعلامي | Media & social monitoring | Live, granted per platform |
| `soon` | منصة جديدة | Placeholder for future platforms | Placeholder |

**Top quality goals** (detail in [NFR](../requirements/non-functional.md))

1. **Confidentiality:** each platform's data is readable only by its authorised users. Raw records never leave the device of the admin or of the data owner assigned to that platform (ADR-0040).
2. **Zero infrastructure:** no server to run, patch or pay for.
3. **Always available, even offline:** last data stays usable without a connection.
4. **Extensibility:** a new platform is added as a module without touching others.

**Stakeholders**

| Role | Concern |
|---|---|
| Leadership (ministry / authority) | Weekly figures, alerts, presentable reports |
| Platform teams | Detailed analysis of their own platform only |
| Admin / super-admin | Users, permissions, data publishing, releases |
| Developer (currently AI-assisted, one owner) | Clear structure, safe change |

---

## 2. Constraints

| Constraint | Consequence |
|---|---|
| No dedicated server or budget for hosting | Static hosting (GitHub Pages + public repo) |
| Data repository is **public** | All data must be encrypted client-side before publishing ([ADR-0002](../adr/0002-client-side-envelope-encryption.md)) |
| Source data comes as Excel / PowerPoint / PDF exports from operating systems | In-browser ETL ([ADR-0005](../adr/0005-in-browser-etl.md)) |
| Users are Arabic-first, on desktop and mobile | RTL UI, Arabic numerals/dates, PWA install, English as a secondary language |
| Single maintainer | Low operational overhead, everything publishable from the admin screen |

---

## 3. Context and Scope (C4 Level 1)

```mermaid
flowchart LR
  U[Platform user<br/>leadership / team]:::p
  A[Admin / super-admin]:::p
  TL((TAX Lens)):::s
  GH[(GitHub<br/>Pages + repo + API)]:::e
  SB[(Supabase<br/>chat + monitoring)]:::e
  GAS[(Google Apps Script<br/>log + e-mail)]:::e
  EL[(ElevenLabs<br/>TTS)]:::e
  CDN[(cdnjs / jsDelivr)]:::e
  GM[(Google Maps)]:::e
  SRC[/Source exports on admin PC<br/>xlsx · pptx · pdf/]:::e
  U --> TL
  A --> TL
  TL -- loads app + encrypted data --> GH
  TL -- admin publishes --> GH
  TL --> SB
  TL --> GAS
  TL -- admin generates voice --> EL
  TL -- on-demand libraries --> CDN
  TL --> GM
  SRC -- read locally by admin browser --> TL
  classDef p fill:#14306A,color:#fff;classDef s fill:#D6202E,color:#fff;classDef e fill:#eef1f6,color:#14306A
```

---

## 4. Solution Strategy

| Goal | Strategy | Decision |
|---|---|---|
| No server | Static portal + single-file app + data as files in Git | [ADR-0001](../adr/0001-static-hosting-on-github.md), [ADR-0003](../adr/0003-single-file-app-bundle.md) |
| Confidentiality on public storage | Envelope encryption: per-platform AES keys, wrapped per user with a password-derived key | [ADR-0002](../adr/0002-client-side-envelope-encryption.md) |
| Fast load despite 5 MB app | Portal is cache-first and re-downloads only when `version.json` changes | [ADR-0004](../adr/0004-portal-loader-and-versioning.md) |
| Raw data never published | ETL runs in the admin's browser and only publishes aggregates | [ADR-0005](../adr/0005-in-browser-etl.md) |
| Extensible platforms | Platform registry + one `<section id="plat-…">` per module + one key per platform | [ADR-0006](../adr/0006-platform-registry-and-isolation.md) |
| Look-up of a single record without exposing all | HMAC blind index + 64 encrypted shards | [ADR-0007](../adr/0007-blind-index-sharded-lookup.md) |
| Real-time collaboration | Supabase for chat & monitoring only, no tax data | [ADR-0008](../adr/0008-supabase-for-realtime-features.md) |

---

## 5. Building Block View

### 5.1 Containers (C4 Level 2)

```mermaid
flowchart TB
  subgraph Pages["etax-taxlens.github.io (GitHub Pages)"]
    P[Portal loader<br/>index.html]
    SW[Service worker sw.js<br/>shell cache tl-shell-v7]
    M[manifest.webmanifest<br/>PWA]
    TP[t/<br/>gives a tablet its app, ADR-0045]
  end
  subgraph Repo["fouadelwakil-debug/taxlens-data (public repo)"]
    V[version.json]
    APP[app.html / app-v2.html<br/>single-file app]
    VA[vault.json<br/>access + platform blobs]
    SC[Sidecar encrypted data<br/>simpr/ simpr20/ simpx/ story/]
    GEO[geo/ geo2/<br/>public map geometry]
  end
  Browser[[User browser<br/>Cache Storage · localStorage · IndexedDB]]
  P -->|1. version check| V
  P -->|2. fetch if new| APP
  APP -->|3. fetch| VA
  APP -->|on demand| SC
  APP -->|on demand| GEO
  P <--> Browser
  APP <--> Browser
```

### 5.2 Components inside the app bundle (C4 Level 3)

The bundle has **95 inline scripts** and 21 style blocks. Grouped by responsibility:

| Layer | Component | Code anchor (header comment or global) |
|---|---|---|
| **Runtime** | `dash` API: data registry, events, redraw on show | `TAX Lens web runtime` |
| **Security** | Unlock, vault fetch, key unwrapping, session, remember-me, password change | `Single-file mode: unlock data` · `TL_UNLOCK` |
| **Shell** | Sign-in screen, platform registry, cards, switching | `TAX Lens shell: sign-in, platform registry` |
| **Shell v2** | Unified top bar + side navigation over the first shell's own controls; one search of platforms and pages (Ctrl+K, in `tl_global.js`; the older `tl_cmdk.js` left with CR-2026-480) | `TAX Lens v2 shell` · `TL_CMDK` |
| **Admin** | User management, publishing, story settings, scheduled report | `user management inside the shared file` |
| **Data update centre** | Reads admin's local source folder, aggregates, encrypts, publishes | `مركز تحديث البيانات` |
| **ETL adapters** | `tsrf` daily sheet, appointments, `simp` (port of `simp_prep.py`/`simp_xl.py`), `reta` (port of `reta_update.js`), `pay` (port of `run2.py`/`build.py`) | see [traceability](../governance/traceability.md) |
| **Platform modules** | `tsrf` tabs, `reta` app (`RETA_START`), `simp`, `pay`, `mon` | `<section id="plat-*">` |
| **Analytics** | Ask-your-data (local engine), 10 analysis models, what-if simulation | `Phase 7` · `Phase 8` |
| **Reporting** | Deck engine → PPTX (PptxGenJS) / PDF (jsPDF); RETA 18-page and disposals 12-page reports | `deck engine` |
| **Story** | Narrated weekly story with encrypted audio, "Egypt lights up" finale, personal welcome | `TL_STORY_*` |
| **Collaboration** | Chat, DMs, announcements, tasks, weekly summary (Supabase) | `المحادثات (Supabase)` |
| **Words** | The noun follows its number (`tl_count.js`), English of what is worked out from figures (`tl_en7.js`) and of pictures for downloading (`TL_EN_CTX`); windows and questions before deleting (`tl_dialog.js`) | `TL_COUNT` · `TL_EN` · `TL_CONFIRM` |
| **Monitoring** | Media monitoring tabs, analysis, video room, report, run trigger | `تبويب «رصد»` |
| **Geo** | Egypt geometry, offices directory, interactive maps, full-screen maps | `TL_EG_PATHS` · `TL_OFFICES` |
| **Cross-cutting** | Version check & force update, chart guard, i18n AR/EN, motion (script-driven motion goes through `TL_IM`; how a page arrives and how a chart opens is `tl_im_page.js`, FR-UX-47 and FR-UX-84), the unified opening of a platform (`tl_open.js`, FR-UX-82), the operations room's still map (`tl_opsmap.js`, FR-UX-83), responsive net, a11y | `App version check` · `TL_CHARTGUARD` · `TL_EN` · `TL_IM_PAGE` |

**Third-party libraries** bundled: d3 7.9.0, Chart.js 4.4.1, JSZip 3.10.1, jsPDF 2.5.1, PptxGenJS 3.12.0.
**Loaded on demand from CDN:** SheetJS xlsx 0.18.5, pdf.js 3.11.174, PDFObject 2.1.1, qrcodejs 1.0.0, tesseract.js.

---

## 6. Runtime View

### 6.1 Start-up and sign-in

```mermaid
sequenceDiagram
  autonumber
  participant B as Browser
  participant P as Portal (Pages)
  participant R as taxlens-data repo
  B->>P: open etax-taxlens.github.io
  P->>R: GET version.json
  alt cached app matches version
    P->>B: load app from Cache Storage (app-v1/app-v2)
  else new version / force
    P->>R: GET app.html (contents API, raw fallback, 45 s timeout)
    P->>B: store in cache, document.write(app)
  end
  B->>R: GET vault.json (contents API → raw → offline cache)
  Note over B: user enters username + password
  B->>B: id = SHA-256("tl:"+username) → access.users[id]
  B->>B: KEK = PBKDF2-SHA256(password, salt, 200 000) → AES-GCM-256
  B->>B: bundle = AES-GCM-decrypt(KEK, ct) → {k:{platform:key}, a?, t?, s, x, ...}
  loop each platform in bundle.k
    B->>B: decrypt vault[platform] → TL_DATA
  end
  B->>B: events tl-data, tl-unlocked → modules render
```

### 6.2 Publishing new data (admin)

```mermaid
sequenceDiagram
  autonumber
  participant A as Admin browser
  participant FS as Local "Data Source" folder
  participant R as GitHub API
  A->>FS: read xlsx / pptx / pdf (File System Access, permission kept in IndexedDB)
  A->>A: parse + aggregate (port of Python scripts), drop identifiers
  A->>A: encrypt with platform key (AES-GCM, fresh IV)
  A->>R: GET latest vault.json (avoid stale base)
  A->>A: merge only changed parts
  A->>R: PUT vault.json / sidecar files (token from admin bundle)
  A->>R: GET again and compare (verify)
  A->>R: PUT version.json (optional force)
  Note over A,R: open sessions poll; new data is decrypted and redrawn in place
```

### 6.3 Session lifecycle

- Access re-check every **2 minutes** and on tab focus. If the user's `rev` changed (edited, kicked, disabled), the session signs out.
- Auto sign-out after **30 idle minutes**.
- *Remember me:* the password is stored encrypted under a **non-extractable** key in IndexedDB. It is cleared on sign-out, on a wrong or changed password, and on admin changes.
- *Biometric sign-in (ADR-0022):* the remember-me record plus the id of a WebAuthn credential on the device's own authenticator. It is offered after a password sign-in and from the account menu; the sign-in screen then asks for the biometric by itself. It is a check on the device, not a cryptographic lock (RISK-32).
- *Change my password:* the request is encrypted with the admin RSA-OAEP-256 public key (`pwPub`). It is applied the next time an admin opens user management.

---

## 7. Deployment View

| Node | Content | Notes |
|---|---|---|
| GitHub Pages `etax-taxlens.github.io` | Portal, service worker, manifest, icons, org logos; `/t/`, the page a tablet opens to get the app (ADR-0045), which the service worker leaves alone | Changes rarely. Tells you which app file to load (v1/v2 via `localStorage.tl_ui`) |
| GitHub repo `fouadelwakil-debug/taxlens-data` (public, `main`) | App bundle, encrypted data, geometry, audio, backups | Every publish is a commit, so Git history = audit trail of data releases |
| Supabase project | Chat tables, `monitor_items`, edge functions `provision`, `monitor_ingest` | Separate trust zone, see [integrations](../integrations/integrations.md) |
| Google Apps Script web app (`TAX_Lens_Log.gs` + Google Sheet) | Activity log, presence, password-change queue, e-mail notifications | Deployment *TAX Lens* (v6, 9 Nov), access *Anyone*. Restored on 2026-11-30 (RISK-08) |
| Client device | Cache Storage `tl-v1` (app, vault), `tl-shell-v3` (shell), localStorage, IndexedDB | Offline operation |
| Owner's tablet app (ADR-0030) | Android app with Node.js inside: the same read-only server and the tablet side of the update packages, WebView on `127.0.0.1:8790` | Carries the published copy; updated by sealed packages from the PC through a dedicated mailbox (or by cable); no publishing; works with no connection |
| Tablet programs (ADR-0037) | A fixed starter (`boot.js`) inside the app file picks the programs: those of the app file, or a newer set received in the package whose list (`tablet-code.json`, names and hashes only) is signed by the release workflow with the platform's signing key | The list is published beside the copy; the programs travel from the PC's server folder in the package, only when they match the signed list; a set that stops early three times is dropped |
| Pairing window (ADR-0038) | The panel opens, for one tablet and ten minutes at most, UDP 8796 and TCP 8795 on the office network: the tablet finds the PC and fetches the pairing file locked with the code shown on the PC | The only thing the PC ever answers on the network; the platform and the data stay on 127.0.0.1 |
| Scan window (ADR-0044) | The panel shows a QR code and opens, for one tablet and ten minutes without use, TCP 8797 on the PC's private addresses (`server/scan-pair.js`): a page, the tablets' app file (`server/app-file.js`, published locked as `tablet-app.bin`), and a sealed talk that gives the app its pairing and the whole copy | The second way of adding a tablet, beside the pairing window; the platform, the data and the panel are not on it. The app opens on its own page (`/tl-open`), which takes the update that waits before the platform opens |
| Square for any network (ADR-0045) | The panel makes a link shown as a QR code (`server/net-pair.js`) that the owner takes along, and mails the PC's list of its copy. The page behind it (`/t/` on the portal) gives the tablet the app; the app asks for the owner's six-digit number, finds the list in the mailbox and takes the files from the public address, each checked against the list | The third way of adding a tablet. Nothing of the PC answers on the internet; the PC may be off and learns of the tablet from the mailbox. The square's key gives way to a key of the tablet's own at its first answer |
| Office-network door (ADR-0041) | With `"lan": true` the PC's server also answers over HTTPS on port 8443, on the PC's private addresses only, with a certificate made on the PC (`server/lan-https.js`); requests through it are treated as from outside (sign-in gate, sessions). Off by default; opened and closed from the panel; never on a read-only copy. |
| Server programs (ADR-0039) | The `server-code` workflow publishes the server folder as a bundle locked to each PC's public key, with a signed list; the panel applies it with one press and keeps the programs of before | The PC's private key never leaves it; a panel that does not answer after an update brings the programs of before back by itself |
| Platform data files (ADR-0040) | `data/<platform>.json` on the internal server: the platform's box signed by a data owner's personal key; the vault names the keys allowed per platform; the app and the server check the signature, the server holds no key | Updating figures without the admin: a data owner's account can change one platform's figures and nothing else |
| Owner's tablets (ADR-0031, ADR-0044, ADR-0045) | Any number of tablets with the app, each paired with its own key; a mailbox of its own, or one it shares with tablets already registered | Each follows the PC through its mailbox and opens only what was made with its key; one tablet off does not hold back the others; users and permissions are the signed vault. The page reaches the device only through a channel the app hands its main frame: the fingerprint check and saving files to Downloads (RISK-41) |
| Encrypted external drive (ADR-0035) | A copy of the internal server: server, published copy, locked tablet secrets, portable Node; raw files when the PC has a source folder set (ADR-0036) | BitLocker To Go, opened on the owner's own Windows machines; the tablet secrets open with a drive password typed at start; one copy (PC or drive) is active and sends to the tablets, the others are standby |
| Copy on a Windows laptop (ADR-0047) | The published copy, the PC's server in read-only mode (`127.0.0.1:8795`) and Node.js, in the user's own folder; `laptop/laptop.js` starts it and opens it in a window of Edge or Chrome | Brought on a flash drive that `laptop/make-flash.js` makes on the PC. With a square on the flash (ADR-0048) it is linked by mail like a tablet: it runs the tablets' programs, and its pairing and mailbox password lie on its disk only under Windows' own lock (`laptop/keep.js`). Without one, or until the number is typed, it holds no secret and renews itself from the published files. No administrator rights; it ends after its window is closed |
| «ربط جهاز» (ADR-0048) | A page on `127.0.0.1` on the owner's PC (`laptop/link.js`): a name, a mailbox and a number once, then a square for a phone and a tablet and a flash for a laptop, the steps of each with its screens, the devices of each mailbox, and letting go of one or of all | It works through the panel's own doors and keeps names only (`private\link-devices.json`). The same page, without the part that works, is the owner's guide on his phone (`laptop/make-guide.js`) |

**Build.** `build_single.js` concatenates the web sources (`web/`, `web2/`), `access.json`, `credentials.csv`, `keys.json` into one HTML file and an encrypted vault. **These sources are not in any repository.** The owner's PC (`Desktop\TAX_Lens\local`) holds older sources: `web/` (9 Nov), `tools/` (build, unlock, remote_admin, ETL scripts, Apps Script) and source snapshots dated 10 and 16 Nov. The live build (30 Nov) is newer than all of them. See the [source map](source-map.md) and [RISK-01](../security/threat-model.md).

---

## 8. Cross-cutting Concepts

| Concept | Implementation |
|---|---|
| **Encryption** | WebCrypto only. AES-256-GCM with random 96-bit IVs. PBKDF2-SHA256 for password keys: 600k for bundles written since CR-2026-312 (count stored per bundle as `it`), 200k for older ones. RSA-OAEP-256 for password-change requests. HMAC-SHA256 for blind indexes |
| **Key rotation** | One click per platform in the admin screen: new key for the box, goal, notices and side files, new bundles for the users who keep it, date recorded; blind-index HMAC key kept stable as `_ik` (ADR-0024) |
| **Authorisation** | Groups (`admin`, `ret_team`, `reta_team`) + per-user platform list + per-user screens (`s`) and disabled features (`x`) + grants (`grant_force`, `grant_announce`, `grant_studio`, `grant_mon_<platform>`) |
| **App integrity** | Releases built, signed and published by the `release` workflow of `taxlens-src` (ADR-0020), with the owner's key as backup; the portal runs only a verified app (ADR-0017). Libraries load from `lib/` with SRI; workers run from verified text |
| **Vault integrity** | Every publish signs `vault.json` (ECDSA P-256, key in publishers' bundles, public key in every bundle) and raises `seq`; devices refuse a vault that does not verify or is older than one they accepted, and use the last good copy (ADR-0023) |
| **Content Security Policy** | Allow-list for where the app may send data and load scripts; blocked requests logged (ADR-0019) |
| **Secrets on devices** | Tokens and service keys only in the encrypted bundle and in memory, never in browser storage (CR-2026-309) |
| **Data minimisation** | Only aggregates are published. Registration numbers are used only to de-duplicate and are never written to output (`simp`) |
| **Data-driven UI** | `dash.data(id)` registry + `dash.onData`. Modules draw when their data is present |
| **Chart guard** | Prevents any empty chart rendering on any platform |
| **i18n** | Arabic primary, RTL. English via a phrase dictionary with number and month templates (`TL_EN`) |
| **One design** | Intelligence in Motion for everyone, on the second shell; no choice per user or per group (ADR-0009, CR-2026-467) |
| **Offline** | Last vault + app kept in Cache Storage. Offline banner shown |
| **Accessibility** | `prefers-reduced-motion` respected, adjustable font size, focus styles |
| **Notifications** | `notices` in vault (data / message types, 30-day window), bell, dismissals kept in localStorage + IndexedDB |

---

## 9. Architecture Decisions

See [`/adr`](../adr/). Index:

| ADR | Title | Status |
|---|---|---|
| 0001 | Static hosting on GitHub (Pages + public repo) | Accepted |
| 0002 | Client-side envelope encryption | Accepted |
| 0003 | Single-file application bundle | Accepted |
| 0004 | Portal loader with version-based caching | Accepted |
| 0005 | In-browser ETL on the admin device | Accepted |
| 0006 | Platform registry and per-platform key isolation | Accepted |
| 0007 | Blind-index sharded record lookup | Accepted |
| 0008 | Supabase for real-time features only | Accepted |
| 0017 | Signed app releases, checked by the portal | Accepted (in force once the public key is set) |
| 0018 | Move the app to its own repository | Deferred |
| 0019 | Content Security Policy for the app | Accepted |
| 0020 | Automatic build, signing and publishing on GitHub | Accepted |
| 0021 | Chat sign-in without the password | Accepted |
| 0022 | Biometric sign-in on the device | Accepted |
| 0023 | Signed vault and protection against rollback | Accepted (strict since 2026-12-12) |
| 0024 | Platform key rotation from the admin screen | Accepted |

---

## 10. Quality Scenarios

| ID | Scenario | Expected response |
|---|---|---|
| QS-1 | A user of `tsrf` downloads `vault.json` and tries to read `reta` | Impossible, no `reta` key in their bundle |
| QS-2 | Admin publishes new data while 20 users are signed in | All see new data within one polling cycle, without signing in again |
| QS-3 | User opens TAX Lens on a plane | App and last data load from cache, offline banner shown |
| QS-4 | Admin disables a user | User is signed out within 2 minutes |
| QS-5 | A new platform is needed | Added in ≤ 1 day following [add-platform](../guides/add-platform.md), with no change to other modules |

---

## 11. Risks and Technical Debt

Summary only. Full list with owners in the [threat model](../security/threat-model.md).

| ID | Item | Severity |
|---|---|---|
| RISK-01 | Source code and build script are not version-controlled | High |
| RISK-02 | Publishing token lives inside admin bundles | High |
| RISK-03 | Super-admin by hard-coded username, `pay` hidden in UI only | Medium |
| RISK-04 | Google Maps API key in plain text in public file | Medium |
| RISK-05 | No integrity signature on `app.html` (supply chain) | High |
| RISK-06 | 5.2 MB monolith with 95 scripts: hard to test and change safely | Medium |
| RISK-07 | Third-party CDN scripts loaded without Subresource Integrity | Medium |
| RISK-08 | Logging endpoint empty, so there is no audit of sign-ins | Medium |

---

## 12. Glossary

See [glossary](../glossary.md).
