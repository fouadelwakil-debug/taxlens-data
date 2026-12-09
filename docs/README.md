# TAX Lens: Engineering Documentation

> **Status:** Baseline v1.0, reverse-engineered from the deployed system on 2026-11-30 (app build `202611300210`).
> **Owner:** TAX Lens platform owner (super-admin).
> **Rule:** If the code and these documents disagree, it is a defect in one of them. Raise a Change Request (see [governance](governance/change-process.md)).

## ملخص تنفيذي (Arabic Executive Summary)

TAX Lens بوابة تحليلات واحدة لمتابعة تشغيل المنظومات الضريبية: التصرفات العقارية، والضرائب العقارية، والتسهيلات الضريبية، ومنظومة المرتبات، والرصد الإعلامي. المستخدم بيدخل مرة واحدة ويشوف بس المنصات المسموح له بيها.

المنظومة مبنية بنمط **"Serverless, Zero-Trust Static Data"**:
- مفيش سيرفر تطبيقات. الواجهة صفحة واحدة بتتحمّل من GitHub Pages.
- كل البيانات متشفّرة (AES-256-GCM) ومتخزنة كملفات على GitHub. **فك التشفير بيحصل في متصفح المستخدم بس**، بكلمة السر بتاعته.
- كل منصة ليها مفتاح تشفير منفصل. فمستخدم منصة واحدة ميقدرش يفك بيانات منصة تانية، حتى لو حمّل الملف.
- تحديث البيانات بيحصل من جهاز الأدمن: الملفات الأصلية (Excel / PowerPoint / PDF) بتتقري وتتجمّع في المتصفح، والأرقام المجمّعة بس هي اللي بتتشفّر وتتنشر. **البيانات الخام ما بتطلعش من الجهاز.**
- خدمات مساعدة: Supabase (المحادثات والرصد الإعلامي)، وGoogle Apps Script (السجل والبريد)، وElevenLabs (صوت الحكاية).

**أهم المخاطر اللي محتاجة قرار:** (التفاصيل في [Threat Model](security/threat-model.md))
1. الكود المصدري وسكريبت البناء **مش موجودين في Git**. وأحدث نسخة مصدر على جهاز المالك (16 نوفمبر) ناقصها 34 سكريبت من 95 شغالين في النسخة الحالية. يعني النسخة الحالية **ماينفعش تتبني تاني من المصدر**.
5. سجل النشاط متوقف (`logUrl` فاضي). وده كمان بيوقف طلبات تغيير كلمة السر وإيميلات التحديث.
2. توكن GitHub للنشر متخزن جوه حزمة الأدمن المشفّرة. لو كلمة سر أدمن اتسربت، المهاجم يقدر ينشر نسخة معدّلة لكل المستخدمين.
3. صلاحية السوبر أدمن متحددة باسم المستخدم جوه الكود، وإخفاء منصة المرتبات بيتعمل في الواجهة بس.
4. مفتاح Google Maps مكتوب بشكل مكشوف في ملف عام.

## Document Map

| # | Document | Purpose | Standard |
|---|---|---|---|
| 1 | [Architecture](architecture/architecture.md) | How the system is built and why | arc42 + C4 |
| 2 | [ADRs](adr/) | Every significant architectural decision | Nygard ADR |
| 3 | [Functional Requirements](requirements/functional.md) | What the system does (IDs `FR-*`) | IEEE 29148 |
| 4 | [Non-Functional Requirements](requirements/non-functional.md) | Quality targets (IDs `NFR-*`) | ISO/IEC 25010 |
| 5 | [Data Model](data/data-model.md) | Every published file and its schema | — |
| 6 | [Security & Threat Model](security/threat-model.md) | Threats, controls, open risks (IDs `RISK-*`) | STRIDE |
| 7 | [Integrations](integrations/integrations.md) | GitHub, Supabase, Apps Script, ElevenLabs, CDNs, Maps | — |
| 8 | [Operations Runbook](operations/runbook.md) | Publish data, release, recover | — |
| 9 | [Add a Platform](guides/add-platform.md) | Step-by-step for a new platform module | — |
| 10 | [Change Process](governance/change-process.md) | How any change is assessed and recorded | — |
| 11 | [Traceability Matrix](governance/traceability.md) | Requirement → code anchor → verification | — |
| 12 | [Glossary](glossary.md) | Shared vocabulary, Arabic ↔ English | — |
| 13 | [Lens voice, terms and motion](guides/lens-voice-and-motion.md) | Words and motion rules for the Lens presentation layer | — |
| 13 | [Roadmap & Open Questions](roadmap.md) | Planned work, items needing owner confirmation | — |
| 14 | [Source Map](architecture/source-map.md) | Each live script → its source file, or *missing* | — |
| 15 | [Intelligence in Motion design](guides/intelligence-in-motion.md) | The opt-in third design: how users get it, files, coverage, technology decisions, what was verified | — |
| 16 | [Transformation record](guides/transformation-record.md) | Where the Intelligence in Motion transformation stands: direction chosen, screens done and remaining, next steps | — |

## How these docs are tied to the code

1. **Stable IDs.** Every requirement (`FR-`, `NFR-`), decision (`ADR-`) and risk (`RISK-`) has a permanent ID. IDs are never reused.
2. **Code anchors.** The deployed app is a single bundled file, so each requirement is linked to a **code anchor**: a unique string such as a global name or header comment. See [traceability](governance/traceability.md).
3. **Automatic check.** `tools/check_docs.py` confirms that every anchor still exists in `app.html`. It fails when code changed and the docs were not updated. Run it before each release.
4. **Change Requests.** Every change starts with a [CR](governance/change-request-template.md) that lists the IDs it touches.

## Conventions

- `<!-- VERIFY -->` marks a statement inferred from the code whose *intent* needs confirmation by the owner.
- Secrets are **never** written in these docs. They are named only by location, e.g. "ElevenLabs key, inside the user bundle field `el`".
