# ADR-0026: The app's libraries are served from the portal first, jsDelivr second

- **Status:** Accepted
- **Date:** 2026-12-12
- **Deciders:** Owner (approved «انشر», 2026-12-12)
- **Related:** FR-AUTH-08, RISK-35, ADR-0019, ADR-0020, ADR-0018, CR-2026-367

## Context
The app loads its libraries (charts, maps, PDF, Excel, OCR, 3D) by URL from `lib/`, each pinned by an SRI hash. The first source was jsDelivr's GitHub mirror of `taxlens-data`; the second, raw.githubusercontent.com, sends files as `text/plain` with `nosniff`, so browsers refuse them as scripts (CR-2026-170). jsDelivr does not support GitHub packages larger than 50 MB, and the tracked files of `taxlens-data` are about 270 MB (mostly the weekly Facilitation reports). jsDelivr refused once, which left only a source that cannot work. The owner pays for no service (2026-12-12).

## Decision
The library files the app names (20 at the time of this decision; 21 since CR-2026-469 added `ci`, the engine of the cinematic films) are also kept in `lib/` of the portal repository `etax-taxlens/etax-taxlens.github.io`, served by GitHub Pages as JavaScript and CSS from the same origin as the app. When the app runs on the portal, the loader (`TL_LIB`, `TL_LIBTEXT`) tries the portal first, then jsDelivr, then raw. The SRI hash of each file is unchanged, so a copy changed anywhere is refused. The release workflow stops before signing when a library the new app names is missing from the portal or differs from the build; the copy is made in the same change.

## Consequences
Libraries load from the origin that already serves the portal, with no new host and no change to the Content-Security-Policy (`'self'`). jsDelivr remains a fallback. A library change needs one extra commit to the portal repo (rare: names carry the content hash). The portal service worker caches the library files it serves (about 13 MB per device, immutable names).

## Alternatives considered
- A separate small repository for the app and libraries (ADR-0018): fixes the size for jsDelivr too, but waits for the owner to create the repository.
- A paid CDN or Supabase storage: rejected, the owner pays for no service.
- raw.githubusercontent.com only: browsers refuse its scripts.
