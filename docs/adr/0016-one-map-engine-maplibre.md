# ADR-0016: One map engine (MapLibre GL JS), bundled on demand, with no external map service

- **Status:** Accepted (2026-12-10)
- **Deciders:** Platform owner
- **Related:** ADR-0003, ADR-0011, NFR-SEC, NFR-PERF, NFR-ACC-01, RISK-07, FR-GEO-13, CR-2026-264

## Context
The platform draws maps with four different engines (SVG strings, a hand-written Canvas 2.5D projection, three.js, and Leaflet with third-party tiles). They do not share cartography, camera behaviour, labels or accessibility handling, and the governorate geometry used by most of them is a pre-projected SVG path set with no recorded provenance. The owner asked for one coherent geographic experience ("Egypt in Focus").

`docs/guides/intelligence-in-motion.md` had recorded MapLibre and Deck.gl as rejected because map libraries usually bring external tiles, which would add a trust boundary and break offline use.

## Decision
1. **MapLibre GL JS 5.24.1** (BSD-3-Clause, single-file build from npm `maplibre-gl@5.24.1`) is the one map engine. It is released like three.js under ADR-0011: written to `lib/maplibre-<sha256-12>.js`, loaded by `TL_LIB('maplibre')` with SRI and `crossorigin=anonymous` from the platform's own repository (jsDelivr first, raw GitHub as the fallback). SRI: `sha384-nXMl9YiLoSG5KBPTFgvxVuIqQQcqIvo0bFrvoEaGJC6r7IibIzF1S36Zbf/sKBtL`.
2. **No external map service.** The style is blank: no tile, glyph, sprite, terrain or geocoding endpoint is configured. Geometry is the platform's own public data. Labels are HTML in the platform typeface, so no font server and no right-to-left text plugin are needed. The library stylesheet is not bundled; the few rules needed are in `style_07.css`.
3. **Boundaries.** National and governorate levels use the administrative boundaries in `geo/` (HDX COD-AB Egypt, sourced from CAPMAS), embedded as `TL_EG_GEO` so the map works offline. The shapes in `geo2/` are tax-jurisdiction coverage areas and are used only for jurisdiction lookup; the two sets are never mixed in one layer.
4. **Fallback.** Every screen keeps its previous map. If the library cannot be loaded or WebGL is not available, `TL_EIF.mount` rejects and the previous map stays.
5. **Rollout.** One screen per change request. First: the Transactions governorate map (CR-2026-264). The interactive map, the leadership map, the foreign-buyers map and the jurisdiction map follow; three.js and Leaflet are retired for maps as their screens move. Deck.gl, Cesium, tile hosting and paid services are not adopted.
6. This decision supersedes the "MapLibre, Deck.gl: rejected" row of the design guide for MapLibre only.

## Consequences
**Positive.** One camera, one cartography, one label system and one accessibility baseline (reduced motion, keyboard-reachable controls, exact 2D view always available). No new host, key or cost. Offline use is unchanged after the library is cached.
**Negative.** One more on-demand library (about 1.06 MB) fetched the first time a map opens in a session. Two engines coexist until the rollout is finished. WebGL is required for the new maps; devices without it keep the previous maps.
**Risks.** RISK-07 is not widened: the library is pinned and integrity-checked, and it is served from the same hosts as the app. The street-level jurisdiction map still loads Leaflet and third-party tiles without SRI; that stays listed under RISK-07 until that screen is moved.

## Alternatives considered
- Keep four engines and restyle each: rejected, the inconsistency is the problem.
- three.js only with a hand-written camera, picking and labelling: rejected, it rebuilds what the engine already provides.
- MapLibre with a tile provider: rejected, external service and trust boundary.
- Deck.gl or Cesium: rejected for size and, for Cesium, the need for terrain and imagery services.

## Amendment (2026-12-22, CR-2026-458)
The map scene of the operations room (`web/tl_opsmap.js`, FR-UX-83) is a still picture: it has no pan, zoom, camera or tiles. It is drawn as SVG straight from the same embedded boundaries (`TL_EG_GEO`), with the Nile from Natural Earth river centre lines (public domain) embedded as one path, and the engine is not started for it. Every map a reader can move stays on the one engine. No new service, library or host.
