# Corpus plan v0.1

هدف v0.1 ساختن یک leaderboard نیست؛ ساختن هشت case کوچک و قابل‌تکرار است که بتوان با آن‌ها یک محصول را در هر release و رقبا را در هر plan دوباره سنجید.

| ID | خانواده | زبان | منبع | هدف آزمون | وضعیت |
| --- | --- | --- | --- | --- | --- |
| study-fa-public-001 | Study | فارسی | YouTube عمومی | brief دقیق و citation | اجرا شده: Mirza + NotebookLM |
| study-fa-public-002 | Study | فارسی | ویدئوی آموزشی عمومی | مفاهیم و مراحل | باید انتخاب شود |
| study-en-public-001 | Study | انگلیسی | lecture عمومی | محدود نبودن به فارسی | باید انتخاب شود |
| study-en-public-002 | Study | انگلیسی | tutorial عمومی | خروجی عملی/export | باید انتخاب شود |
| meeting-fa-synthetic-001 | Meeting | فارسی | جلسهٔ script‌شده | تصمیم، مالک، موعد | باید ضبط و gold شود |
| meeting-fa-synthetic-002 | Meeting | فارسی | جلسهٔ script‌شده | ابهام و مسئلهٔ باز | باید ضبط و gold شود |
| meeting-en-synthetic-001 | Meeting | انگلیسی | جلسهٔ script‌شده | speaker/owner attribution | باید ضبط و gold شود |
| meeting-consented-001 | Meeting | فارسی یا انگلیسی | ضبط واقعی با رضایت | usefulness واقعی | فقط داخلی |

## تعریف آماده‌بودن هر case

یک case فقط وقتی وارد benchmark می‌شود که همهٔ این موارد حاضر باشند:

1. منبع قابل‌اجرا و مجاز، با مدت و زبان ثبت‌شده.
2. یک brief ثابت و غیرقابل‌تغییر بین محصولات.
3. gold کوچک و قابل‌راستی‌آزمایی: sectionهای الزامی، factها و برای جلسه owner/due date.
4. دو ارزیاب یا یک ارزیاب + بازبینی صاحب case برای verdictهای کیفی.
5. evidence برای هر run: URL/artifact/screenshot، تاریخ، plan/version و دلیل `blocked` در صورت وجود.

## ترتیب ساخت

اول دو case synthetic meeting بسازید؛ هم مالک و موعدِ قطعی دارند، هم هیچ دادهٔ کاربر وارد repo نمی‌شود. سپس سه case عمومیِ Study اضافه کنید. caseهای consented فقط وقتی اضافه می‌شوند که رضایت و مسیر نگهداری داخلی روشن باشد.
