# Lens voice, terms and motion (CR-2026-199)

The Lens presentation layer (ADR-0009) speaks plain Egyptian Arabic to senior leadership. This guide keeps the words and the motion consistent across the home page, the three platforms (tsrf, simp, pay), reports and presentation mode. It covers presentation only: no figure, calculation or permission depends on it.

## Voice

- Speak to the reader directly and plainly: «اختار القسم»، «دوس على أي رقم». No bureaucratic filler.
- Name things by what the reader sees, not how the system is built: «المتحصلات» not «payments table».
- A button says what happens: «افتح التفاصيل»، «جدول»، «رسمة»، «تخطي»، «التالي»، «يلا نبدأ».
- Errors and empty states say what happened and what to do next. They never apologise and are never vague.
- Numbers keep Western digits, thousands separators and units after the number: «294.9 مليون ج.م»، «9,860 طلب».

## Terms (use exactly these)

| Term | Use for | Avoid |
|---|---|---|
| الموقف الحالي | The executive home view | الموقف دلوقتي، لوحة القيادة |
| المتحصلات | Money collected, always with its source platform tag | الإيرادات، التحصيل (as a page title) |
| عمليات التصرف | tsrf transactions (English: «transactions») | الصفقات |
| طلبات التسهيلات | simp requests | الطلبات (without the platform) |
| نسبة التقديم | Payroll submission rate | معدل الالتزام |
| اللي اتغيّر | The change strip on the home page | المستجدات |
| نظرة عامة، الاتجاه، الخريطة، التوزيع، المتابعة والمخاطر، التوقع والبيانات | The six platform sections (FR-UX-13) | Any other section names |
| التفاصيل الكاملة | The menu of original detail tabs | المزيد (that word is reserved for the top-bar menu) |
| وضع العرض | Full-screen presentation mode | وضع الاجتماع (the older card-cycling mode is «عرض كروت الشاشة») |
| آخر أسبوع، آخر 4 أسابيع، آخر 12 أسبوع، من الإطلاق | Period switch | الأسبوع الماضي |
| ▲ / ▼ / ■ | Up / down / no change against the comparison period, always followed by the period it compares to | Arrows without a comparison |

## Motion

Leadership asked for a modern, moving interface. Motion is always tied to an action or a change, and it all stops under the system's "reduce motion" setting.

| Motion | Where | Duration |
|---|---|---|
| Sliding section indicator | Platform section bar | 450 ms spring |
| Staggered entry of view chips and menu items | Section change, «المزيد», «التفاصيل الكاملة» | 35–45 ms per item |
| Menus open from their button | Top-bar «المزيد», «التفاصيل الكاملة» | 220 ms |
| Directional page slide | Section change and presentation mode (view transitions) | 280 ms out, 420 ms in |
| Count-up of header figures | First visit to a platform | 900 ms |
| Cards rise in when scrolled into view, soft glow under the pointer | Platform cards | 600 ms |
| Bars draw in, odometer digits | Lens charts and figures (CR-2026-196) | 600–900 ms |
| Slow background drift | Login screen and navy headers; paused when the tab is hidden | 40–50 s loop |
| Notifications slide in one at a time, then shrink to a small pill after 10 s | Bottom corner | 450 ms |

## Presentation mode

«وضع العرض» (top bar, or the F key) shows the current position and then each platform the user can see, full screen, with a progress bar that advances every 16 seconds. Arrows or Space move between slides, the pause button stops the timer, Esc closes it. It is hidden on phones.

## Reports

PowerPoint and PDF reports (`report_deck.js`) already use the same palette: navy `#14306A`, red `#D6202E`, blue `#2F6FD0`, light `#EEF3FA`. Keep new report slides on these colours.

## English (CR-2026-201)

- Real Estate Transactions (not Disposals), Tax Facilitation, Payroll, Media monitoring, tax office, taxpayer, seller, inquirer.
- Activity names use ISIC Rev.4 titles; tax-office and place names are translated or transliterated on screen (the data itself stays Arabic).
- Taxpayer and user names are shown as entered.
- Lens («الموقف الحالي») is Arabic only for now: in English the current design is shown.
