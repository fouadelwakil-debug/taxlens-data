# Roadmap and Open Questions

## Recommended roadmap (by risk reduction)

| # | Item | Addresses | Effort |
|---|---|---|---|
| 1 | ✅ Done 2026-11-30: recovered. Remaining: push the recovered `src/` to a **private** GitHub repo. Recover the 34 missing scripts from the live `app.html` into source files; then put all sources, build scripts, ETL and `TAX_Lens_Log.gs` in a **private** Git repo (without `credentials.csv` / `keys.json`) | RISK-01 | 1 day |
| 2 | Restrict the Google Maps key by referrer; scope and expire the GitHub token | RISK-04, RISK-02 | 0.5 day |
| 3 | Verify `app.html` SHA-256 from `version.json` in the portal; branch protection | RISK-05 | 1 day |
| 4 | Re-enable activity logging | RISK-08 | 0.5 day |
| 5 | Automated smoke tests (Playwright) + docs check in CI | RISK-06, NFR-MNT-03 | 2 days |
| 6 | PBKDF2 → 600k iterations + password policy; key-rotation tool | RISK-09, RISK-10 | 2 days |
| 7 | Review Supabase RLS + retention | RISK-12 | 1 day |
| 8 | Publish data through a restricted endpoint, not a raw token | RISK-02 | 3 days |
| 9 | WhatsApp notifications via Kapso (template, opt-in numbers) | Feature | 2 days |
| 10 | Migrate the bundle to modular sources with a bundler | RISK-06 | 2–3 weeks |

## Open questions for the owner (`<!-- VERIFY -->` items)

1. Is logging intentionally off (`logUrl` empty)? Note: this also stops password-change requests and update e-mails.
2. Are plaintext counts in `simpr/index.json`, `simpr20/index.json` and `simpx/meta.json` acceptable to publish?
3. What is the password policy and who issues passwords?
4. ~~What is `lk` used for?~~ Answered: it is the Apps Script `ADMIN_KEY`.
5. What are the Supabase table names and RLS policies, and how long is chat kept?
6. When will `pay` be released to users?
7. Are the original Python scripts still used? If so, who keeps them identical with the in-browser ports?
8. Was any alternative to GitHub (e.g. government hosting) required or rejected formally?
