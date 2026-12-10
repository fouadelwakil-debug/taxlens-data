# Operations Runbook

## 1. Weekly data update (admin)

1. Put the new source exports in the admin's **Data Source** folder: `tasrofat.xlsx`, `retr.xlsx`, appointments export, simp weekly xlsx, RETA pptx, payroll PDF.
2. Open TAX Lens in **Chrome or Edge** and sign in as admin. Open **Admin → data update centre**. Grant the folder the first time; the permission is remembered.
3. Pick the platform(s). The centre parses, aggregates, encrypts and publishes. Wait for the verify step to confirm.
4. Open each updated platform and check that headline totals match the source (FR-DATA-*).
5. A `data` notice is created and the e-mail notification is sent automatically (once per platform per 10 min).

**If figures look wrong:** do not publish again on top. Restore the previous `vault.json` from Git history (§4), fix, then publish.

## 2. Releasing a new app version

0. Work only in the private source repo `fouadelwakil-debug/taxlens-src`. Before any edit, run `tools/verify_build.sh <published app.html>` and confirm it prints `IDENTICAL`, so you know you start from what users run.
1. Build: `node build_single.js <web dir> access.json credentials.csv <out.html> <vault-out.json> <remote vault url> keys.json`. The build sources live outside Git (RISK-01).
2. Smoke test locally (Playwright or manually): sign in as one user per group; open every platform; generate one report; switch the language.
3. Run `python3 tools/check_docs.py`. Fix any drift (update docs or anchors).
4. Copy the build to `app.html` (and `app-v2.html`). Commit with message `version <YYYYMMDDHHmm>`.
5. Update `version.json` → `{v, force, sha}`. `sha` must be the **commit that contains the new `app.html`**: the portal fetches the app pinned to that commit. So commit the app first, then `version.json` in a second commit. Use `force:true` only for fixes users must get now.
6. Add a CHANGELOG entry referencing the CR.

## 3. User administration

| Task | Steps |
|---|---|
| Add user | Admin → users → add; set group, platforms, screens, features; publish; give the password through a separate channel |
| Disable user | Toggle disabled → publish. Their session ends ≤ 2 min. If they held platform keys that must stay secret, rotate keys (§5) |
| Reset password | Set a new password → publish. Or approve the user's encrypted change request in the users screen |
| Grant monitoring | Add `grant_mon_<platform>` |
| Give one user the Stories Studio | Users screen → edit the user → tick «استديو الحكايات» under permissions → apply → publish (adds `grant_studio`). Whole groups are enabled from the story settings instead |

## 4. Rollback

| What | How |
|---|---|
| App | `git checkout <prev> -- app.html app-v2.html`, bump `version.json` with `force:true`. Emergency: copy `backup/app-v1-stable.html` to `app.html` |
| Data | `git checkout <prev> -- vault.json` (and affected sidecar folders), commit, push |
| Portal | Revert commit in `etax-taxlens.github.io`; bump `CACHE` name in `sw.js` |

## 5. Platform key rotation (after removing a user with access)

1. Generate a new key for the platform; re-encrypt `vault[platform]` and its sidecar files.
2. Re-wrap the new key into every remaining user's bundle and into `pk`.
3. Publish; old copies of the key no longer decrypt new data.
<!-- VERIFY: whether the admin screen supports this today; if not, raise a CR -->

## 6. Incident: suspected token or password leak

1. Revoke the GitHub token immediately (GitHub → Settings → Developer settings).
2. Check recent commits on `taxlens-data` and `etax-taxlens.github.io` for unknown changes; revert.
3. Reset affected passwords; rotate platform keys (§5); issue a new token to admins.
4. Rotate ElevenLabs, Supabase service and Maps keys if their bundles were exposed.
5. Record the incident and a postmortem in `docs/incidents/`.

## 7. Monitoring the system

| Check | Frequency |
|---|---|
| Data freshness alert on home screen | Daily |
| GitHub commits list (only expected publishes) | Weekly |
| `check_docs.py` | Every release |
| Bundle size (< 5.5 MB alert) | Every release |
