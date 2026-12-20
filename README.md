# Hex v3.9.1 — نسخة عربية للأجهزة ذات العتاد القديم

بناء غير رسمي لـ Hex v3.9.1 موجّه إلى **الأجهزة ذات العتاد القديم** (معمارية AVX فقط، بدون AVX2 أو F16C أو FMA أو BMI2 أو Vulkan)، مع تعريب كامل.

> **تنبيه مهم:** الملفات التنفيذية **غير موقّعة رقمياً (Unsigned binaries)**، وقد يظهر تحذير من Windows SmartScreen عند التشغيل.

> **ملاحظة حول النموذج العربي:** اختيار النموذج العربي المناسب للأجهزة ذات العتاد القديم يجب أن يعتمد على النماذج الخفيفة والملائمة التي ناقشناها سابقاً (`Qwen3-ASR 0.6B` كخيار مختار، أو `Cohere Transcribe 2 Nano` كبديل أخف؛ راجع `src/transcription/models.rs` و`docs/`).

## التحميل والتحقق (Release: `v3.9.1-sandybridge-avx-ar`)

| الملف | التحميل المباشر | SHA-256 |
| :--- | :--- | :--- |
| `hex.exe` | [تحميل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex.exe) | `9DC7CBA01391BE7482C65C9E3E72D6F5F2B66253337C4C6A5BC64D120D0A4C08` |
| `hex-console.exe` | [تحميل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/hex-console.exe) | `9C62DDF6318686FEA2705F442C0F7491EFAB7291BAE9818C0AC4DD0BBCBAA99A` |
| `sha_hex.txt` | [تحميل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_hex.txt) | راجع الملف المرفق في الإصدار |
| `sha_con.txt` | [تحميل](https://github.com/khalid7rbsa/hex-sandybridge-ar/releases/download/v3.9.1-sandybridge-avx-ar/sha_con.txt) | راجع الملف المرفق في الإصدار |

## ما تم إنجازه
- حصر البناء على AVX وتعطيل Vulkan والتحديث التلقائي.
- إتمام التعريب العربي ومراجعة بصمات SHA-256 للأصول المرفوعة.
- إضافة لقطات الواجهة ضمن `screenshots/`.

## لقطات الواجهة
- الإعدادات: `screenshots/01-settings.png`
- النماذج الصوتية: `screenshots/02-models.png`

---

## English Summary

Unofficial Windows x64 build of Hex v3.9.1 targeting **legacy-hardware systems** (AVX only; no AVX2, F16C, FMA, BMI2, or Vulkan) with full Arabic localization.

- **Signing status:** Unsigned binaries (Windows SmartScreen may warn).
- **Arabic model note:** Choose a lightweight/suitable model for legacy-hardware systems as previously discussed (`Qwen3-ASR 0.6B`, or `Cohere Transcribe 2 Nano` as a lighter alternative; see `src/transcription/models.rs` and `docs/`).
- **Downloads & checksums:** Available on release `v3.9.1-sandybridge-avx-ar` (`hex.exe`, `hex-console.exe`, `sha_hex.txt`, `sha_con.txt`).
- **UI screenshots:** `screenshots/01-settings.png` and `screenshots/02-models.png`.
