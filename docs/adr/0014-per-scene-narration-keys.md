# ADR-0014: Per-scene keys for story narration

- **Status:** Accepted
- **Date:** 2026-12-08
- **Deciders:** Platform owner
- **Related:** FR-STORY-02, FR-STORY-07, FR-STORY-09, RISK-16, ADR-0006, ADR-0013, CR-2026-191

## Context
Narration is published as encrypted sidecar files (`story/<story>[-<lang>].json`). Until CR-2026-191 each file had one key for all its scenes (`k`). The leadership story mixes platforms: its pack was encrypted with the Transactions key, yet it held the spoken Facilitation chapter (e.g. "239,859 applications") and two Egypt-map tour lines with Facilitation figures. Anyone holding only the Transactions key could decrypt those figures, which breaks rule 2 (one AES key per platform). The owner also decided to open «استديو الحكايات» to selected groups (ADR-0013 amendment), which makes a correct key per scene a precondition.

## Decision
- Each scene entry carries its own key spec: `scenes[id] = {h, k, iv, ct}`. `k` names the platform whose figures the scene speaks (`tsrf`, `simp`, `reta`, `pay`). A scene that speaks figures from two platforms is encrypted with both keys in turn (`k: "tsrf+simp"`, `iv: "<iv1>.<iv2>"`), so only a holder of both keys can play it. A scene with no platform figures (intro, outro, greetings) takes the pack key.
- The key is chosen by one shared rule, `TL_STORY_SKEY(story, scene)` in `tl_story.js`: the scene's platform (`p`), its id prefix (`tsrf_…`, `gm_simp`), a short explicit map for tour lines without a prefix (`gm_sx_portal → simp`, `gm_sx_out/gm_sx_xp → tsrf`, `duo → tsrf+simp`), and otherwise the pack key.
- The admin recorder re-keys scenes that are already recorded: it decrypts the old entry and encrypts it again with the new spec, so no voice credit is spent. Packs written this way carry `v: 2`; the pack-level `k` stays as the default for readers and for greeting entries.
- Readers decrypt per scene, layers in reverse; a scene whose key the user lacks stays silent. Old packs without per-scene `k` still read with the pack key.

## Consequences
**Positive.** Rule 2 holds for narration: hearing a figure requires that platform's key. The studio can be opened to groups without leaking another platform's spoken figures.

**Negative / risks.** Earlier versions of `story/lead*.json` remain in the public repository history, encrypted with the Transactions key; a Transactions key holder who reads that history can still hear the Facilitation figures as they were before 2026-12-08 (RISK-16, accepted: historical aggregates only). Scenes that mix platforms need both keys, so a user with one key hears less.

**Amendment (CR-2026-474).** The pictures of the filmed stories follow the same rule in another way: each film has a content key of its own, carried inside the sealed data of its platform, and the leadership film's with Transactions (ADR-0046). It holds pictures and no figure, so unlike the narration it needs no key for each scene: a figure of a platform can only be drawn when that platform's own data are open. Their narrator (FR-STORY-26) follows this decision as it stands: `story/<film>-ci.json`, version 2, a key specification for every line; a line that says no figure takes the key of its film (Transactions for the leadership film).

## Alternatives considered
- Separate narration files per platform for the leadership story: rejected; it splits one story across files and complicates caching and greetings.
- Keep one key and remove Facilitation figures from the narration: rejected; the leadership story is meant to speak them.
- Rewrite repository history to remove old packs: rejected; it is destructive for a public repo and does not recall copies already fetched.
