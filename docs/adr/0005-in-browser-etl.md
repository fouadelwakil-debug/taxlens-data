# ADR-0005: In-browser ETL on the admin device

- **Status:** Accepted (recorded retrospectively 2026-11-30)
- **Deciders:** Platform owner

## Context
Source data are Excel, PowerPoint and PDF exports that contain personal and taxpayer identifiers. They must not be uploaded anywhere.

## Decision
The *data update centre* reads a local "Data Source" folder (File System Access API, permission kept in IndexedDB). Ports of the original Python and Node scripts (`simp_prep.py`, `simp_xl.py`, `reta_update.js`, `run2.py`/`build.py`) compute aggregates in the browser. These are encrypted and published.

## Consequences
**Positive.** Raw files never leave the device. No ETL server.

**Negative / risks.** Logic exists twice if the Python scripts are still used: they must stay identical. Large files depend on the admin device's memory. File System Access works only in Chromium browsers.

## Alternatives considered
Upload to a cloud function (rejected: data residency and privacy).
