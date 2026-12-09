# Glossary

| Term | Arabic | Meaning |
|---|---|---|
| Platform | منصة | A module of TAX Lens for one tax system (tsrf, reta, simp, pay, mon) |
| Real Estate Transactions (`tsrf`) | التصرفات العقارية | Real-estate transactions (sales of units) and their tax; in English always «transactions», never «disposals» (CR-2026-201) |
| RETA (`reta`) | الضرائب العقارية | Real Estate Tax Authority e-declaration system |
| Simplified regime (`simp`) | التسهيلات الضريبية / نظام المحاسبة المبسط | Registrations in the simplified accounting regime |
| Payroll (`pay`) | منظومة المرتبات | Wage and salary tax system |
| Media monitoring (`mon`) | الرصد الإعلامي | News and social-media listening |
| Office | مأمورية | Tax office serving a jurisdiction |
| Governorate | محافظة | Administrative region |
| Declaration | إقرار | Tax return / declaration |
| Collection | التحصيل | Tax collected |
| Referral to audit | التحويل للفحص | Cases sent to tax audit |
| Vault | الخزنة | `vault.json`: encrypted data and access list |
| User bundle | حزمة المستخدم | Encrypted per-user record holding their platform keys and permissions |
| Platform key | مفتاح المنصة | AES-256 key that encrypts one platform's data |
| KEK | — | Key-encryption key derived from the user's password |
| Blind index | فهرس أعمى | HMAC of an identifier, so it can be looked up without exposing it |
| Data update centre | مركز تحديث البيانات | Admin screen that turns local source files into encrypted published data |
| Story | الحكاية | Narrated weekly walkthrough of a platform's figures |
| Notice | إشعار | Message in the bell: data update or admin message |
| Portal | البوابة | `etax-taxlens.github.io` loader page |
| Super-admin | السوبر أدمن | Owner account with all permissions |
| CR | طلب تغيير | Change Request |
| ADR | قرار معماري | Architecture Decision Record |
