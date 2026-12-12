# Source Map: Live Bundle → Source Files

> Generated 2026-11-30 by comparing each inline script of the live `app.html` (build `202611300210`) with the newest source snapshot on the owner's PC, `TAX_Lens_source_2026-11-16.zip` (folder `Desktop\TAX_Lens\local\tools`).
> **34 of 95 scripts have no source** in that snapshot. They exist only inside the built `app.html`. This includes the current security core (unlock, admin) and the full monitoring, chat and data-update-centre features. See RISK-01.
>
> **Resolved 2026-11-30:** all 95 scripts and 13 style sheets were recovered into `TAX_Lens_source_2026-11-30.zip`, which rebuilds the live app byte-for-byte. The names used there are listed in that tree's `web/index.html`.

| # | Size | Starts with | Source in 16-Nov snapshot |
|---|---|---|---|
| 0 | 273 KB |  https://d3js.org v7.9.0 Copyright 2010-2023 Mike Bostock !function(t,n){"object | `web/d3.min.js` |
| 1 | 0 KB | window.TL_SINGLE=true;window.TL_REMOTE="https://raw.githubusercontent.com/fouade | (inline config) |
| 2 | 4 KB |  TAX Lens web runtime: provides the small `dash` API the pages use, reading data | `web/dash_shim.js` |
| 3 | 41 KB |  Single-file mode: unlock data with the signed-in user's password. */ (function( | `build/unlock.js` |
| 4 | 20 KB | dash.calc('weekly', { title: 'الإجماليات الأسبوعية', description: 'مجموع الأرقام | `web/tsrf_calcs.js` |
| 5 | 49 KB | (() => { const root = document.querySelector('.ex'); const AR_M = ['يناير', 'فبر | `web/tsrf_extras.js` |
| 6 | 8 KB |  Motion layer for the eTax disposals dashboard. // The full entrance plays once  | `web/tsrf_motion.js` |
| 7 | 15 KB |  TAX Lens · نظام الحركة الموحد (كل المنصات + الرئيسية) 1 انتقال الكارت للمنصة وا | `web/tl_motion.js` |
| 8 | 43 KB |  eTax disposals dashboard — showcase features: // live collection counter, anima | `web/tsrf_extras.js` |
| 9 | 36 KB |  eTax disposals dashboard — Arabic / English switch, "Ask the data", card commen | `web/tsrf_i18n.js` |
| 10 | 200 KB | ! * Chart.js v4.4.1 * https://www.chartjs.org * (c) 2023 Chart.js Contributors * | `web/chart.js` |
| 11 | 6 KB |  حارس الرسومات: يمنع ظهور أي رسم بياني فاضي في كل المنصات */ (function(){ if(!wi | `web/tl_chartguard.js` |
| 12 | 95 KB | ! JSZip v3.10.1 - A JavaScript class for generating and reading zip files <http: | `web/jszip.js` |
| 13 | 6 KB |  RETA runtime adapter: serves the RETA page's saved reports and action plan from | `web/reta_rt.js` |
| 14 | 209 KB | window.RETA_START=function(){ (async()=>{ const BASE0=await (async()=>{const EMB | `web/reta_app.js` |
| 15 | 20 KB | (function(){/* الضرائب العقارية · «النسخة الجديدة»: تقييم النسخة الجديدة من التط | `web/reta_release.js` |
| 16 | 6 KB |  TAX Lens shell: sign-in, platform registry and switching. To add a platform: ad | `web/shell.js` |
| 17 | 80 KB |  TAX Lens · user management inside the shared file (admins only). Changes are pu | `build/remote_admin.js` |
| 18 | 19 KB | !function(t,e){"object"==typeof exports&&"undefined"!=typeof module?e(exports):" | `web/html2img.js` |
| 19 | 355 KB |  @license * * jsPDF - PDF Document creation from JavaScript * Version 2.5.1 Buil | `web/jspdf.js` |
| 20 | 466 KB |  PptxGenJS 3.12.0 @ 2023-03-20T03:12:31.375Z */ !function(t){"object"==typeof ex | `web/pptxgen.js` |
| 21 | 418 KB | window.REP_IMG={"rTitle": "data:image/jpeg;base64,/9j/4AAQSkZJRgABAQAAAQABAAD/2w | `web/rep_assets.js` |
| 22 | 16 KB |  TAX Lens · deck engine. A deck is described once (positions in inches, like the | `web/report_deck.js` |
| 23 | 9 KB |  TAX Lens · report page: pick the week/day, page through the full deck, then dow | `web/report_core.js` |
| 24 | 19 KB |  RETA performance report: a faithful port of build_presentation.py (same 19 slid | `web/report_reta.js` |
| 25 | 15 KB |  Disposals weekly operating report: the WW13 deck (11 slides) rebuilt from live  | `web/report_tsrf.js` |
| 26 | 31 KB |  TAX Lens extras: disposals upload, home summary + alerts + freshness, Excel exp | `web/tl_more.js` |
| 27 | 306 KB |  دليل مقار الضرائب المصرية والعقارية (عناوين منشورة رسمياً) — بالمحافظة */ windo | **missing** |
| 28 | 3 KB |  أدوات دليل المقار: بحث بالاسم، رابط خريطة، عدد بالمحافظة */ (function(){ var ST | **missing** |
| 29 | 42 KB | (function(){/* التصرفات العقارية · تبويب «الخريطة والمأموريات» — من شيت retr.xls | `web/tl_tsrfgeo.js` |
| 30 | 249 KB | window.TL_WORLD={"W":1000,"H":520,"sphere":"M229.032,4L500,4L770.968,4L793.905,6 | `web/tl_world.js` |
| 31 | 20 KB |  التصرفات العقارية · تبويب «الأجانب»: خريطة العالم بالأعلام + مقارنة بالمصريين.  | `web/tl_foreign.js` |
| 32 | 13 KB |  التصرفات العقارية · تبويب «قنوات التسجيل»: الموقع / آيفون / أندرويد. من شيت الم | `web/tl_channels.js` |
| 33 | 139 KB |  TAX Lens · «الخرائط التفاعلية» للضرائب العقارية والتصرفات العقارية (كل منصة لوح | `web/tl_imap.js` |
| 34 | 6 KB |  TAX Lens · «الشاشة كلها» لخرايط المنصات: خريطة العقارية، والخريطة والمأموريات،  | `web/tl_mapfs.js` |
| 35 | 26 KB |  TAX Lens · مشاهد الخرايط في حكاية التصرفات العقارية (5 مشاهد متحركة من غير تحكم | `web/tl_storymap.js` |
| 36 | 2 KB |  TAX Lens · ترحيب باسم المستخدم في أول الحكاية. الاسم بالعربي من خانة «الاسم». ا | `web/tl_hello.js` |
| 37 | 8 KB |  TAX Lens · إدارة «ترحيب الحكاية» من شاشة الأدمن: تسجيل اسم بصوت العمدة، سماعه،  | `web/tl_hellomgr.js` |
| 38 | 16 KB |  TAX Lens · تصميم الموبايل الزجاجي (منصة التصرفات أولاً) بيشتغل بس على شاشات الم | **missing** |
| 39 | 4 KB |  TAX Lens · بطاقة المستخدم أعلى يمين الصفحة الرئيسية (بدل سطر «أهلاً … · …» اللي | **missing** |
| 40 | 4 KB |  TAX Lens · لوجوهات الجهات: شريط كحلي في صفحة الدخول، سطر في الرئيسية، ونسخة صغي | **missing** |
| 41 | 51 KB |  TAX Lens · طبقة «المنصة العالمية» أساس موحّد (حركة، أرقام، تركيز، عمق) · دخول س | **missing** |
| 42 | 23 KB |  التصرفات العقارية · تبويب «الوظائف الجديدة» — حجز المواعيد في وحدات التصرفات. ا | **missing** |
| 43 | 10 KB |  معالجة ملف حجز المواعيد (Appointments Detials) داخل المتصفح. المخرجات أرقام مجم | **missing** |
| 44 | 2 KB |  التصرفات العقارية: شيت «Daily Data» في RTA\tasrofat.xlsx → daily.csv (نفس الموص | **missing** |
| 45 | 28 KB |  التسهيلات الضريبية: نفس حسابات simp_prep.py + simp_xl.py داخل المتصفح. أرقام مج | **missing** |
| 46 | 5 KB |  الضرائب العقارية: نفس أداة reta_update.js لقراءة تقارير RETA (pptx) داخل المتصف | `pipelines/reta/reta_update.js` |
| 47 | 4 KB |  منظومة المرتبات: نفس منطق run2.py/build.py لقراءة تقرير «إحصائيات تشغيل المنظوم | **missing** |
| 48 | 2 KB |  أسباب التحويل للفحص (PDF أسبوعي): التاريخ من تاريخ إنشاء الـPDF، الإجماليات من  | **missing** |
| 49 | 2 KB |  بناء/تحديث بيانات رقم التسجيل (بيشتغل في الـ Worker) */ var __tlSimpx=function( | **missing** |
| 50 | 52 KB |  مركز تحديث البيانات (للأدمن): يقرا ملفات «Data Source» من جهاز الأدمن، يحسب الأ | **missing** |
| 51 | 4 KB |  App version check, refresh without re-login, admin force-update */ (function(){ | **missing** |
| 52 | 16 KB |  التسهيلات: بيانات رقم تسجيل — بحث مشفّر + حكاية الرقم */ (function(){ var BASE= | removed in CR-2026-350 (the lookup screen left Facilitation) |
| 53 | 10 KB |  التسهيلات: صفحة التقارير الأسبوعية (ملفات Excel متشفّرة) */ (function(){ var BA | **missing** |
| 54 | 18 KB |  التسهيلات: خريطة المأموريات التفاعلية */ (function(){ var GEO='https://raw.gith | **missing** |
| 55 | 3 KB |  زرار اللغة في أول كل صفحة (الدخول، الرئيسية، كل المنصات) */ (function(){ functi | **missing** |
| 56 | 82 KB |  TAX Lens · المحادثات (Supabase) — قنوات، رسايل خاصة، إعلانات، «📎 ابعت للشات»، ط | **missing** |
| 57 | 42 KB |  TAX Lens · تبويب «رصد» — رصد السوشيال ميديا للعقارية والتصرفات (القراءة فقط، من | **missing** |
| 58 | 22 KB |  TAX Lens · تقرير الرصد — بيتولّد من بيانات تبويب «رصد» لفترة يختارها المستخدم * | **missing** |
| 59 | 23 KB |  TAX Lens · الرصد الإعلامي — تبويب «التحليل»: إنذار مبكر، المشاعر والنية، الرواي | **missing** |
| 60 | 14 KB |  TAX Lens · الرصد الإعلامي — أدوات الشغل: متابعة الرد، مقترح رد، عروض محفوظة، ال | **missing** |
| 61 | 42 KB |  TAX Lens · الرصد الإعلامي — «غرفة الفيديو»: الفيديوهات الرسمية وقياس تفاعلها، ا | **missing** |
| 62 | 5 KB |  TAX Lens · الرصد الإعلامي — عداد الجولة الشغالة */ (function(){ var EXP={cloud: | **missing** |
| 63 | 9 KB |  TAX Lens · الرصد: زرار «شغّل رصد الآن» + زرار فيسبوك في المتصفح + استقبال التعل | **missing** |
| 64 | 11 KB |  TAX Lens · الرصد الإعلامي — الطبقة البصرية (Newsroom): رأس داكن، خط Noto Kufi A | **missing** |
| 65 | 2 KB |  TAX Lens · responsive safety net — يتحط آخر حاجة علشان يغلب أي تنسيق تاني */ (f | **missing** |
| 66 | 88 KB |  مقار مصلحة الضرائب المصرية بالإحداثيات المنشورة (Egypt_Tax_Offices.xlsx) */ win | **missing** |
| 67 | 0 KB | window.TL_GMAPS_KEY='AIzaSyAY7hB3JOJfMqELYQW3I3daWVTe0mUkzag';  | (inline config) |
| 68 | 62 KB |  التصرفات · تبويب «خريطة المأموريات» - المأمورية المختصة بالمحافظة ← القسم/المرك | **missing** |
| 69 | 58 KB | (function(){/* شعار وزارة المالية + وضع حفل الإطلاق */ var LOGO='data:image/webp | `web/tl_launch.js` |
| 70 | 27 KB |  TAX Lens v2 shell: builds the unified top bar and side navigation over the exis | `web/tl_v2.js` |
| 71 | 21 KB |  TAX Lens · التصميم الجديد «أبيض نضيف» — بيتفعّل لكل مستخدم من إدارة المستخدمين  | `web/tl_clean.js` |
| 72 | 71 KB |  TAX Lens · التصميم الاحترافي (ui=pro) — بيتفعّل لكل مستخدم من إدارة المستخدمين. | **missing** |
| 73 | 7 KB |  إدارة المستخدمين: تبويبات بدل الصفحة الطويلة + بحث + قائمة/مصفوفة */ (function( | `web/tl_admin2.js` |
| 74 | 2 KB |  Ctrl+K: شريط أوامر سريع (للتصميم الجديد) */ (function(){ function on(){return d | `web/tl_cmdk.js` |
| 75 | 7 KB |  التصميم الجديد · الدفعة 2: أيقونات Lucide + تبويبات + رسوم + تحميل + حالات فاضي | `web/tl_clean2.js` |
| 76 | 2 KB |  Powered by eTax + لوجو الشركة في آخر كل صفحة (الدخول، الرئيسية، كل منصة) */ (fu | `web/tl_powered.js` |
| 77 | 1 KB |  انتقال موحّد بين الصفحات: الصفحة الجديدة بتظهر بفيد خفيف وحركة لفوق (220ms) — ن | `web/tl_trans.js` |
| 78 | 19 KB | (function(){/* Phase 7: اسأل عن بياناتك — محرك محلي لكل منصة على حدة، كتابةً وصو | `web/tl_retaflow.js` |
| 79 | 15 KB | (function(){/* Phase 8: موديلات التحليل العشرة — تُحسب محلياً لكل منصة وتُفعَّل  | `web/tl_retaflow.js` |
| 80 | 12 KB | (function(){/* Phase 9: ملخص الصباح، لوحتي، الروابط المباشرة، الجولة التعريفية،  | `web/tl_extra.js` |
| 81 | 7 KB | (function(){/* المتبقي: العربية/الإنجليزية، التعمّق في التفاصيل، ملاحظات على الر | `web/tl_more2.js` |
| 82 | 147 KB | window.TL_EG_PATHS_FB={"شمال سيناء": "M426.0,44.1L425.8,44.8L426.9,51.2L427.4,56 | `web/reta_app.js` |
| 83 | 20 KB | (function(){/* «مصر بتنوّر»: آخر مشهد في حكاية كل منصة — طبقات نور على خريطة مصر | `web/tl_egylight.js` |
| 84 | 20 KB | (function(){/* الصفحة الرئيسية (تصميم 2): كارت واحد لكل منصة + أخبار الأسبوع + أ | `web/tl_home2.js` |
| 85 | 93 KB | (function(){/* English for the home page, Tax Facilitation and Payroll (and the  | **missing** |
| 86 | 36 KB |  English, part 2: strings found missing in a full review of every page (login, h | **missing** |
| 87 | 63 KB |  TAX Lens · تعديل التصميم + منصتي - وضع تعديل: سحب وترتيب الكروت، إخفاء، عريض/عا | `web/tl_design.js` |
| 88 | 24 KB |  TAX Lens · «مصر بتنوّر» في صفحة القيادة (نموذج للمراجعة) خريطة مصر في النص + بط | `web/tl_leadmap.js` |
| 89 | 23 KB |  TAX Lens · «مصر بتنوّر — ليلة الأرقام» فيلم سينمائي بيشتغل لوحده: خريطة مصر ماي | `web/tl_cine.js` |
| 90 | 13 KB | (function(){/* «قصة الأسبوع» للضرائب العقارية: الرسم ثابت يمين، والقصة شمال، وكل | `web/tl_retaflow.js` |
| 91 | 4 KB | (function(){/* نفس رسم «مسار المستخدم» بتاع التصرفات، كدالة عامة: TL_FLOW(box,[{ | `web/tl_flowviz.js` |
| 92 | 8 KB | (function(){/* «مسار المستخدم» للضرائب العقارية: من فتح الحساب لحد السداد */ var | `web/tl_retaflow.js` |
| 93 | 59 KB | (function(){/* «التسهيلات الضريبية»: نماذج التسجيل في نظام المحاسبة المبسط. أرقا | `web/tl_retaflow.js` |
| 94 | 51 KB | (function(){/* «منظومة المرتبات»: منظومة احتساب الأجور والمرتبات. أرقام مجمّعة ع | `web/simp_app.js` |
