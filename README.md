# Mirza Benchmark

Benchmark قابل‌تکرار برای محصولاتی که صوت، ویدئو یا YouTube را به خروجیِ قابل‌استفاده تبدیل می‌کنند.

این پروژه به سؤال «کدام محصول feature بیشتری دارد؟» جواب نمی‌دهد. برای یک ورودی و یک قرارداد تحویلِ یکسان، اندازه می‌گیرد که کدام محصول خروجی قابل‌استفاده‌تر، قابل‌اعتمادتر و کم‌اصطکاک‌تری می‌دهد.

## آنچه سنجیده می‌شود

- **Contract adherence:** آیا دقیقاً همان سندی را ساخت که خواسته شده؟
- **Fact quality:** آیا factهای gold را درست پوشش داده است؟
- **Grounding:** آیا claimها را می‌توان به timestamp یا بخش منبع برگرداند؟
- **Delivery:** آیا خروجی قابل‌ارسال/export است و با چند قدم و چه زمانی می‌رسد؟
- **Cost:** هزینهٔ مشاهده‌شدهٔ کاربر و سرویس، اگر قابل‌دسترسی باشد.

`blocked` نمرهٔ صفر نیست؛ نتیجهٔ غیرقابل‌سنجش است و جدا گزارش می‌شود.

## ساختار

```
examples/cases.json      تعریف caseها و gold contract
examples/runs.json       اجرای واقعی هر محصول
src/mirza_benchmark/     validate + report
docs/benchmark-spec.md   قرارداد benchmark و قواعد داده
```

## اجرا

```bash
PYTHONPATH=src python3 -m mirza_benchmark validate examples/cases.json examples/runs.json
PYTHONPATH=src python3 -m mirza_benchmark report examples/cases.json examples/runs.json
```

اجرای نمونه عمداً شامل یک مورد `blocked` است تا گزارش‌دهیِ صادقانه را نشان دهد؛ دادهٔ benchmark واقعی باید از corpus مجاز و gold بازبینی‌شده بیاید.

## قاعدهٔ انتشار نتیجه

هر عدد باید به یک run قابل‌بازرسی وصل باشد: تاریخ اجرا، plan/version، prompt، منبع، خروجی یا screenshot، و نام ارزیاب. تا پیش از آن، نتیجه فقط «مشاهدهٔ اکتشافی» است، نه ادعای benchmark.
