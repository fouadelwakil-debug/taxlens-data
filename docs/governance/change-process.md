# Change Management Process

Goal: every change to TAX Lens is **known, assessed and recorded**, and the documents never drift from the code.

## 1. Flow

```mermaid
flowchart LR
  R[Request] --> CR[Change Request<br/>CR-YYYY-NNN]
  CR --> IA[Impact analysis<br/>IDs affected]
  IA --> D{Architectural?}
  D -- yes --> ADR[New ADR]
  D -- no --> B
  ADR --> B[Build + docs update<br/>same change]
  B --> C[check_docs.py<br/>+ smoke test]
  C --> REL[Release<br/>version.json + CHANGELOG]
```

## 2. Classification

| Class | Examples | Needs |
|---|---|---|
| **Data-only** | Weekly publish | Runbook §1; no CR |
| **Minor** | Wording, colour, new chart on existing data | CR (light), update FR if behaviour changed |
| **Major** | New tab/feature, new data id, permission change | CR + impact analysis + FR/NFR update + traceability |
| **Architectural** | New platform, new external service, crypto change, hosting change, schema change in `vault.json` | All of the above + **ADR** + security checklist |

An item is **architectural** if it touches any of these:
- Encryption or keys
- Trust boundaries or external services
- Top-level `vault.json` schema
- Build or deployment
- Platform isolation

## 3. Definition of Done

- [ ] CR filed and linked in the commit message (`CR-2026-014: …`).
- [ ] Affected `FR-` / `NFR-` / `RISK-` IDs updated; new requirements added to `tools/requirements.py`.
- [ ] ADR written if architectural.
- [ ] `python3 tools/check_docs.py` passes.
- [ ] Smoke test passed for every platform touched.
- [ ] Security checklist ([threat model §5](../security/threat-model.md)) done.
- [ ] `CHANGELOG.md` entry; `version.json` bumped.

## 4. Repository controls (to enable)

| Control | Where |
|---|---|
| `CODEOWNERS` so docs and `app.html` need owner review | `.github/CODEOWNERS` (provided) |
| PR template with the checklist above | `.github/pull_request_template.md` (provided) |
| CI running `check_docs.py` on every push | `.github/workflows/docs-check.yml` (provided) |
| Branch protection on `main` (require PR + check) | GitHub settings. Note: the in-app admin publisher writes directly to `main`; allow data paths only, see RISK-02 |
