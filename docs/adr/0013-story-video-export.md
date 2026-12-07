# ADR-0013: Weekly story video export from the admin device

- **Status:** Accepted
- **Date:** 2026-12-07
- **Deciders:** Platform owner
- **Related:** FR-STORY-04, FR-STORY-05, FR-STORY-06, FR-STORY-07, RISK-15, CR-2026-150

## Context
The minister asked for the Transactions, Facilitation and leadership stories to be sent every week as videos to internal and external parties, in Arabic, English and French. Until now the stories only played inside the portal, where every figure is protected by the platform keys. A video file leaves that protection once it is created.

## Decision
- Videos are made **only on the admin device**, in a studio window opened from «إدارة المنصة» ← الحكاية. The window is sized to the video (16:9 at 1280×720 or 9:16 at 540×960), and the browser records that tab with `getDisplayMedia` + `MediaRecorder` (MP4/H.264 where the browser supports it, otherwise WebM). Nothing is uploaded; the file is saved to the admin's downloads.
- **Sending is manual.** No mail, chat or cloud service receives the video from TAX Lens. The «استديو الحكايات» tab (admin only) lists the videos kept on this device (IndexedDB `tl_studio`, last 12) with **Download** and **Share**; Share hands the file to the device's own share sheet (Web Share API, e.g. WhatsApp), and where the browser cannot share files it downloads the file and opens WhatsApp Web for the admin to attach it by hand.
- Two editions: **internal** (all figures) and **external**, which removes every money figure (collections, tax, penalties, collection rate, money milestones, the money layer of «مصر بتنوّر», and money rows in the leadership summary). Scenes whose narration changes in the external edition have their own recorded voice (`<id>_x`).
- Each export is logged on the admin device (`localStorage.tl_studio_log`) and through `TL_LOG('story_export', …)`. An admin-only reminder appears when no video was made in the last 7 days.
- Only aggregated figures that the story already shows are in the video; no raw records are ever rendered.

## Consequences
**Positive.** A weekly product without new servers, keys or external services; the trust boundary moves only by an explicit, logged admin action.

**Negative / risks.** Videos stay on the admin device until deleted or pushed out of the last 12. A video, once sent, cannot be revoked and carries the figures outside the encryption (RISK-15). The external edition depends on the money filter staying complete when new scenes are added. Recording depends on the browser (Chrome/Edge) and the admin keeping the studio window visible.

**Amendment (CR-2026-159..163): in-page preview and download.** The studio page shows the story in a same-origin preview frame (`window.name='tlpreview'`) and records that frame with Region Capture. The frame does not ask for a password: it takes the signed-in admin's unlocked bundle from the opening page through `window.parent` (same origin, memory only, never written to storage), using the existing resume-after-update path. The frame refuses the hand-off if the parent is not the same origin. The frame writes no activity-log entries and shows no update bar. Audio is no longer taken from the tab: the story mixes its voice, effects and music into its own Web Audio track (`TL_STORY_TAP`) that is added to the recording, so the video has sound whatever the admin ticks in the browser's share dialog. Music and effects are fetched with CORS (`crossOrigin='anonymous'`) so the mix is not silenced. No new trust boundary or external service.

**Amendment (CR-2026-168): rendering in the background replaces screen capture.** The owner rejected both capture-based flows (the browser's share prompt shows the hosting address, the story plays in front of the admin, and CR-2026-167 opened a window per video). «⬇ تنزيل» now renders the video without any capture: a hidden same-origin frame (`window.name='tlrender_<id>'`, off-screen, takes the admin's unlocked bundle from its parent in memory only, writes no activity log) plays the story under a virtual clock driven by `web/tl_render.js` (timers, animation frames and CSS animations advance frame by frame); each frame is rasterised from the story DOM through an SVG `foreignObject` (fonts embedded from Google Fonts, canvases copied as images) and encoded to H.264 with WebCodecs; the sounds the story starts are logged instead of played and mixed with `OfflineAudioContext`, encoded to AAC and packed into MP4 by `mp4-muxer` 5.2.2, a pinned on-demand library served from `lib/` with SRI (see integrations). Jobs run one after another in a queue with a progress bar each; the admin can keep using the platform while they render. Nothing leaves the device. Recording windows (CR-2026-167) were removed.

**Superseded (CR-2026-167): background downloads.** «⬇ تنزيل» no longer records the in-page preview. Each video is recorded in its own small same-origin window (`window.name='tlstudio_<id>'`, opened by the studio page), which takes the job and the admin's unlocked bundle from `window.opener` (same origin, memory only), asks once for tab capture, records the story with its internal audio track routed to the recording only (no speakers, so several windows can run at once), reports progress to the studio page and posts the finished file back to it; the studio page names the file «platform - language - date» (plus «خارجية»/«طولي» when not the default), saves it in IndexedDB and downloads it. Several downloads can run at the same time. The recording windows write no activity-log entries; the export is logged once by the studio page.

## Alternatives considered
- Server-side rendering (headless browser in CI): rejected; it would need the platform keys outside the admin device.
- Sharing a link to the portal instead of a file: rejected; recipients outside the organisation have no account.
- Screen-recording tools outside TAX Lens: rejected; no edition control and no log.
