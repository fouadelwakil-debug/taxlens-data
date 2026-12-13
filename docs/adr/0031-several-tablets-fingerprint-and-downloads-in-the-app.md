# ADR-0031: Several tablets, each with its own mailbox; fingerprint and downloads inside the app

- **Status:** Accepted · built 2026-12-13 (CR-2026-389); the app part needs a new APK and a test on the owner's tablet (the session cannot reach a tablet or an emulator)
- **Date:** 2026-12-13
- **Deciders:** Owner («انا هيكون عندي اكتر من تابلت وكل تابلت ليه ايميل منفصل … وهبقة عاوز الدخول بالبصمة يشتغل ومن استديو الحكايات لازم يكون متاح تنزيل الحكاية زي ما هي شغاله دلوقتي», then «ابدا»)
- **Related:** ADR-0030 (tablet app and packages by mail), ADR-0022 (biometric sign-in), ADR-0023 (signed vault), ADR-0028 (control panel), RISK-32, RISK-40, RISK-41, FR-AUTH-16, FR-AUTH-21, FR-STORY-16

## Context
ADR-0030 paired one tablet with one mailbox. The owner will run several tablets, each signed in to its own mailbox. In the app the platform is served from `http://127.0.0.1:8790` inside an Android WebView: the browser's WebAuthn (used for «الدخول بالبصمة» on the web, ADR-0022) is not available there, and a WebView does not save a file that a page offers as a `blob:` link, so the story studio's «تنزيل» did nothing.

## Decision
- **One pairing per tablet.** The PC keeps each tablet in its own folder (`private\tablet\<id>\`: pairing key, mailbox password, state) and its own out folder (`tablet-out\<id8>\`). A pairing takes a name (shown in the panel), the tablet's mailbox and its app password; each gets its own random key and one-time code. One round on the PC sends to every paired tablet through that tablet's mailbox; a tablet that is off or offline does not hold back the others. «افصل» on one tablet removes only its folder, key and password. Mailboxes on another provider take their server settings by domain (`tabletMailByDomain` in the server config); Gmail is the default. The tablet side is unchanged.
- **Users and permissions on a tablet** are the signed vault, as on the web: the admin's changes reach a tablet in the next package and apply at its next sign-in check; a removed user's session there ends. No separate list is kept on a tablet.
- **A private channel from the app to its page.** After each page load the app hands the main frame of `http://127.0.0.1:8790` one end of a message channel (`WebView.postWebMessage` with that exact origin). The page takes a channel only from a message with no sending window (the app's), so a frame from another site cannot pose as the app; frames never get it. The page knows it runs in the app from a marker the app adds to the user agent, and waits at most 3 seconds for the channel. The channel carries four kinds of request and nothing else: is a device check available, run the device check, save a file in parts, and one fixed notice. No JavaScript interface is added to the WebView.
- **Fingerprint in the app.** «الدخول بالبصمة» keeps the web's flow and storage (remember-me record under the non-extractable device key, ADR-0022); in the app the check is Android's own prompt (`BiometricPrompt`, Android 9 and later; on Android 11 and later fingerprint, face or the screen lock, as WebAuthn allows on the web). Below Android 9 the offer does not appear and the password works as before.
- **Downloads in the app.** In the app only, a `download` link on a `blob:` or `data:` address (the studio's videos, exports, reports), clicked by the page or by hand, goes through the channel in parts of 768 KB to `Downloads/TaxLens` with the name the platform gave it (cleaned of path characters; at most 150 characters; at most 2 GB). Android 7 to 9 keep it in the app's own Downloads folder. A plain link to a file of the copy is fetched by the app with the page's sign-in cookie. A link to another site opens in the browser. In a browser nothing changes.

## Consequences
**Positive.** One PC serves any number of tablets, each on its own mailbox, with no extra step for the owner beyond pairing each one. The app signs in with the fingerprint and saves the stories and reports the way the web does.
**Negative / risks.** The fingerprint in the app is a gate on the device like the web's (RISK-32), now through the app's channel (RISK-41). Each tablet's mailbox password is one more secret on the PC (RISK-40 per tablet).

## Alternatives considered
- One shared mailbox for all tablets: each tablet would read every other tablet's packages and answers; refused for separation, and the owner has one mailbox per tablet.
- `addJavascriptInterface`: it reaches every frame of the page, including frames from other sites; the message channel reaches the main frame of the app's own address only.
- The AndroidX WebAuthn support for WebView: needs the AndroidX libraries and a Gradle build, and a recent WebView on the tablet; the system prompt works from Android 9 with no new library.
- Leaving downloads to the browser: the copy lives inside the app, so the browser cannot reach `127.0.0.1:8790` once the app is in the background.
