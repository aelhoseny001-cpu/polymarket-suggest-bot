# اقتراحات بوليماركت

آخر تحديث: 2027-01-01 06:00 UTC

ورق بس. مفيش أي أوردر اتنفذ.

**مفيش حاجة تستاهل تاخدها في التشغيل ده.** دي الحالة العادية، والأرقام تحت بتقول كل حاجة وقفت فين.
- تسعير حسابي غلط: مفيش، بعد فحص 18 زوج من ناحيتين و85 مجموعة متعددة النتائج.
- الأسواق: 2,097 سوق مفتوح في القايمة، 68 عدّوا الفلاتر الصعبة (33 حدث مختلف بعد ضم 35 سوق مكرر لنفس الحدث)، 18 وصلوا للتحليل الكامل.
- Companies: 10 watched companies, 21 stories, 11 new stories since the last check.
- أقرب حالة: Will Hull City AFC win on 2027\-01\-02? (وقفت لأن التحليل مدّاش سبب إن السعر غلط).

## تكلفة تأخير تشغيل واحد

البوت بيقرر على سعر ومش قادر ينفذ غير على سعر تاني: الوسيط في السجل 57.4 دقيقة على آخر 23 فترة، بس الحد الأدنى بينطّي أي تشغيل جوه 720 دقيقة من اللي قبله، فالتأخير محسوب على 720 دقيقة. على 12 سوق بص لهم، و1,752 نافذة 720 دقيقة في مسارات أسعارهم، سعر YES اتحرك بوسيط 1.0 نقطة في 720 دقيقة، واتحرك 6 نقاط على الأقل - اللي هو الحد الأدنى للميزة - في 44 من 1,752 (2.5%).

الانحراف ده مش خسارة - بيجي في الاتجاهين - بس ده الغلط اللي بيدفعه أي إعادة تشغيل لما تملا التشغيل متأخر بدل سعر القرار، وهو حجم الغلطة لما الميزة تبقى رفيعة. ولما المسار ما يوصلش لبعيد كده، التنفيذ بيبقى على سعر القرار والصفقة بتتحسب مش قابلة للقياس.

- مسارات أسعار متخزنة: 12 (متطلوبة بنطاق 1 يوم كل 300 ثانية، ومضموعة تشغيل ورا تشغيل فكل واحد بيرجع لأول جلب للسوق ده: من 23.9 لـ 48.6 ساعة هنا، 3 من 12 اتقلّوا لنقطة كل 600 ثانية، والباقي متساب على 300 ثانية زي ما اتجابوا)
- مسارات اتجابت التشغيل ده: 12

الاختبار الرجعي مش بيخلي نسبة الإصابة تزيد. بيقدر يقول أي قاعدة كانت هتعمل أحسن على البيانات اللي في السجل، وممكن يتحاكى على البيانات دي نفسها.

## تسعير حسابي غلط

دي مش محتاجة رأي في المستقبل. لو مجموعة نتايج لازم تدفع $1 بالظبط اشتريت بأقل من $1 بعد الرسوم، المكسب حسابي. ولسه ورق بس: مفيش حاجة بتتشرى هنا.

None found this run. Checked 18 two-sided pairs and 85 multi-outcome sets, and priced 0 of them at the real asks.

## التشغيل ده
- بدأ: 2027-01-01 05:51 UTC
- التشغيل اللي قبله خلص: 2027-01-01 05:00 UTC (قبل ده بـ 51 دقيقة)
- تليجرام: اتبعت.
- أسواق مفتوحة في القايمة: 2097
- أسواق عدّت الفلاتر الصعبة: 68
- صحة فيد الأسواق: تمام (2095 من 2097 سوق مظبوط)
- أسواق مكررة لنفس الحدث: 35
- Markets selected for the full analysis: 33
- أسواق وصلت للتحليل الكامل: 18
- Resolution windows: 34 markets within 48 hours of resolution; 0 of them reached the deep analysis
- نداءات موديل اتصرفت: 71 (الحد 890)
- أسواق وصلت للموديل: 18 (الحد 110)
- اختيارات اتاخدت: 0
- مسار القياس: 8 جهة اتسعّرت، 8 جوه نطاق 15-85، 6 عند فرق 6 نقطة، 6 عند ميزة 6 نقطة، 0 اتسجلوا
- البعد عن السعر: مرحلة الدفعة 25.9 نقطة في المتوسط، المرحلة العميقة 16.6، على 11 سوق وصلوا ليها
- مكان التقدير الأعمى، بالمجل (مرحلة الدفعة، محفوظ على التشغيلات): رياضة 21 سوق، 17.4 نقطة في المتوسط؛ جيوسياسة 15 سوق، 27.7 نقطة في المتوسط؛ أخرى 7 سوق، 20.6 نقطة في المتوسط؛ كريبتو 6 سوق، 24.6 نقطة في المتوسط؛ شركات وأرباح 3 سوق، 18.0 نقطة في المتوسط
- ثبات التقدير من آخر تشغيل: الدفعة 630 سوق، الوسيط 5.0 نقطة (الأسوأ 60.0)؛ العميق 6 سوق، الوسيط 1.5 نقطة (الأسوأ 12.0)
- Deep stage distance from the price: blind median 14.6 points over 11 markets; after the evidence audit 14.6 points. Measured on fallback, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
- ملفات مرفقة: markets-en.csv, markets-ar.csv

## عينة المعايرة

- قاعدة العينة: كل سوق جاوبت عليه المرحلة العميقة، زائد 100 سوق من الدفعة الأقرب للحل، صف لكل سوق في كل تشغيل. العينة بطبيعتها متقلّة ناحية الأسواق اللي بتحل قريب، فالأرقام دي بتوصف الأسواق القريبة أحسن من الفيد كله.
- متخزن دلوقتي: 398 صف على 49 سوق مستنيين الحل؛ 0 صف انتهت صلاحيتهم من غير تقييم من بداية السجل (أقدم من 7 يوم).
- اتقيّموا: 2 سوق، 3 صف.
- قليلين إننا نقرأهم: 2 سوق اتقيّم، ومحتاجين 30 قبل ما الرقم يقول أي حاجة.
- Deep prompt fingerprint: 06e5b706a6cf
- Model provider: fallback (gemini-3.5-flash-lite), because the primary refused
- مفاتيح الموديل النهارده: fallback 72/450، fallback-2 71/450، fallback-3 71/450، fallback-4 70/450، fallback-5 70/450

الأسواق اللي عدّت الفلاتر، بالمجل: رياضة 11، جيوسياسة 10، أخرى 6، كريبتو 5، شركات وأرباح 1 (أخرى 6 من 33، 18%)
كل السوق، بالمجل: أخرى 771، رياضة 557، جيوسياسة 280، كريبتو 164، سياسة وانتخابات 130، شركات وأرباح 125، اقتصاد والفيدرالي 70 (أخرى 771 من 2097، 37%)

فين الباقي راح:
- القواعد مش بتحدد السؤال: 0
- مفيش أخبار تنفع: 0
- البحث عن الأخبار فشل: 0
- الخبر متسعّر خلاص: 15
- الفرق بين الشراء والبيع واسع: 0
- مفيش دفتر أوردرات: 0
- دفتر الأوردرات مش مقروء: 0
- مفيش مقال اتقرأ: 0
- الموديل مالوش رأي: 7
- إجابة الموديل مش صالحة: 0
- ثقة الموديل واطية: 0
- مزوّد الموديل مردّش: 0
- مفيش مفتاح موديل متظبط: 0
- سجل البوت نفسه وقفه: 0
- تقدير أعمى من غير سبب بتاريخ: 1
- بعيد عن السوق أكتر من إننا نرشحه: 1
- السبب بيقول السوق اتحل خلاص: 0
- التقدير اتحرك أكتر من 25 نقطة من آخر تشغيل: 0
- التقديرين اختلفوا: 0
- الصياغتين مش عدّوا الشرط على نفس الجهة: 0
- القواعد مش مقروءة بثقة: 0
- مفيش سبب إن السوق غلط: 3
- الفحص المضاد كسر الفكرة: 0
- الميزة صغيرة بعد الرسوم: 0
- دفتر الأوردرات مش قادر يملا الستيك: 0
- التنفيذ هيعدّي الحد: 0
- الميزة أرفع من إننا نحدد ستيك: 3
- مفيش رأس مال فاضي للاختيار ده: 0
- الستيك أقل من أقل أوردر في السوق: 3

إجابات الموديل التشغيل ده جت من المزوّد البديل (gemini-3.5-flash-lite). الأساسي مكانش متاح، فده موديل مختلف عن اللي البرومبتات اتكتبت له.

ملاحظات التشغيل:
- Santiment: متخزن من 2026\-12\-31 12:45 UTC \(17 ساعة قديم\)؛ مفيش نداء اتعمل التشغيل ده\.
- تقديرات الدفعة: 713 من 713 سوق رجعوا برقم في 29 دفعة \(أكبر 25، 271 ثانية وقت موديل، 0 من غير إجابة، 0 معرفش نسأل عليه\)\.
- This pass ran 52 minutes after the last one, inside the 720\-minute floor, because 34 markets in the feed had crossed a resolution window since that pass\. This pass booked them\.
- برومبتات التقدير مكانش فيها سعر التشغيل ده: الموديل اتسأل أعمى، والسعر اتقارن بالإجابة في الكود بعدها\.
- 3 سوق اتفق فيهم القارئين على بعد 15 نقطة على الأقل عن السعر\. قارئين يتفقوا بعيد كده عن السعر هما موديل واحد بانحياز واحد لحد ما السجل يقول غير كده، مش تأكيدين\.
- This run carried the weekly read of the record\.

## أقرب حالة التشغيل ده

Will Hull City AFC win on 2027\-01\-02? (رياضة) وقفت هنا: مفيش سبب إن السوق غلط. ده أبعد ما وصل له أي سوق في التشغيل ده.

## أسواق وصلت للترتيب العالي

4 سوق وصلوا له التشغيل ده. كلهم مكتوبين، حتى اللي مبقوش اختيار، مع البوابة اللي وقفتهم.

| السوق | الجهة | سعر السوق | تقدير البوت | الفرق | الميزة بعد الرسوم | كيلي | وقفت عند |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Georgia Bulldogs win the 2027 CFP National Championship?](https://polymarket.com/market/will-georgia-bulldogs-win-the-2027-cfp-national-championship) | NO | 50% | 65% | +14 | +13.3 | $1.37 | الستيك أقل من أقل أوردر في السوق |
| [Will Chicago Bears win the 2026 NFC North?](https://polymarket.com/market/will-chicago-bears-win-the-2026-nfc-north) | NO | 32% | 50% | +18 | +16.2 | $1.23 | الستيك أقل من أقل أوردر في السوق |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/market/will-carlos-alcaraz-win-the-2027-australian-open) | NO | 45% | 70% | +25 | +23.8 | $2.21 | الستيك أقل من أقل أوردر في السوق |
| [Will the price of Bitcoin be between $48,000 and $50,000 on January 2?](https://polymarket.com/market/will-the-price-of-bitcoin-be-between-48000-50000-on-january-2-2027) | NO | 46% | 55% | +9 | +8.8 | $0.81 | الميزة أرفع من إننا نحدد ستيك |

## Held back: recorded, not recommended

1 market cleared every other gate and stopped here: the bot's own estimate sat more than 25 points from the price, or its reason said the market has already resolved. Each one is in the measurement record and is scored when it settles. None of them is a suggestion.

| السوق | الجهة | سعر السوق | تقدير البوت | البعد | اتمسك لأن | السبب اللي قاله |
| --- | --- | --- | --- | --- | --- | --- |
| [Will the price of Bitcoin be above $48,000 on January 2?](https://polymarket.com/market/bitcoin-above-48k-on-january-2-2027) | NO | 20% | 48% | 28 points | بعيد عن السوق أكتر من إننا نرشحه | Source 3 reports Bitcoin trading at $49,218 shortly after midnight on January 1, just above the $48,000 threshold, supporting the lower probability of 0.52 give |

## النتيجة

مفيش حاجة تستاهل تاخدها النهارده.

## الشركات والقطاعات

(الملخصات اللي تحت مكتوبة بالعربي من الموديل اللي قرا الأخبار، ونفس السطر بالإنجليزي في التقرير الإنجليزي. عناوين الأخبار سايبينها زي ما الصحف نشرتها، مش مترجمة.)

اتفحصت 2027-01-01 06:00 UTC. الجديد من آخر فحص متعلم عليه NEW.

ده مراقب أخبار. بيقول اللي حصل ومعناه للشركة. مش بيتوقع سعر السهم ومش بينفذ أي أوردر.

### عربيات وطاقة

**TSLA** Tesla
- **NEW** [What Does Tesla \(TSLA\) Face From The 15 Year China Car Ban? \- Yahoo Finance](https://finance.yahoo.com/economy/policy/articles/does-tesla-tsla-face-15-050859706.html) - Yahoo Finance (2027\-01\-01); article read, partial
- **NEW** [Tesla \(NASDAQ: TSLA\) Optimus V3 Finally Surfaces Nine Months Late, With Deliveries Still A Year Away \- Foreign Policy Journal](https://news.google.com/rss/articles/CBMi3gFBVV95cUxPaWpkbDRKaVo1U0p1NlNsdnBUMTZ4clhPR3E3azcyYzhLN2doTzh0YTBoUEJYUXR1ajdVMU5iS041TFN0NXJhUEFRaUt1R3BLQ2JQT0NMQ1RTUy1zazlBRDhiWkFkMmhCT2N6dnQ0VUVrY2hsczJWb0V3REhkbmY5NGI4NzBVYnJrN011dWtpbTk2OGdzem5aWGVIeTFBcDBFeS0yTkUtRkZEcy1mZEhsWW85WUNiWTVYaGVoWkticVUxWHJmTnZRTlF4V2hDSy0xNERaUnpyeXhOWHpWVnc?oc=5) - Foreign Policy Journal (2027\-01\-01); headline only

### بنوك

**JPM** JPMorgan Chase
- **NEW** [JPM vs\. BAC: Which Banking Giant is Likely to Outperform in 2027? \- The Globe and Mail](https://news.google.com/rss/articles/CBMi4gFBVV95cUxQOUtDaGg0U05vNjgtR2V3X25nNWhoOS1QY2lCYVFWbHlnbnZGd2duSUlyNmc4REdtUlBOdEh2alNoZHRHbmtNRzZEZ3o4MEJfa2ZzWmtDMW9rQkFzcllxdzRfa2ZDVlY4U21qNEl3RUpyWlhuazFRTkNTajZacDVCWUNORzUzdk91dU84aVZLRko2ZGFZNE0tLU1yMWF2VDlYdEd4MWNndkNXaXlSdHR1UjMwNDRvb1loVkkzTl9Md19MM1paMElabEw2RTJhc0gzQU9fb2w3MW1TSzBxWmlLVWFB?oc=5) - The Globe and Mail (2027\-01\-01); headline only
- **NEW** [JP Morgan Chase & \(JPM\): Structured note tied to S&P 500 with 75% barrier, due 2032 \- Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOUWpmUzBsVlJ3VlY4Z2gyRno3QVptRVA5eGlJQmNDQW1lZWN2QXBSTWJoLXpuU2M2OHpJaEE0Mkp5bmNXdVNKZzdGa0QzTmY1ZWdyN2F2X003SHpETFN2SDQxS1E3alk4WndkbmhTbEVoWGxZWmpUN0psMXJqdVZ0TUgxNGNFMWhQMW5Z?oc=5) - Quantisnow (2026\-12\-31); headline only

### هاردوير استهلاكي

**AAPL** Apple
- **NEW** [Did Apple's stock split make shareholders richer for NASDAQ:AAPL by chanceuponatrade \- TradingView](https://www.tradingview.com/chart/AAPL/QpL4egP7-Did-Apple-s-stock-split-make-shareholders-richer/) - TradingView (2027\-01\-01); headline only
- [Apple \(AAPL\) Is Carrying A Record $14\.5 Billion Of Inventory \- Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxQQmxyTXZ6NWpGOF85NGdxUDRRUnJmd3I4dUk1NnRacHI1SnpRWHhOZWoyeTNrdElNMkVnY2s2RXRfTDF6YnFJaHhtbU1BbkhYTG8wNGx1U29LVjFxaU51ZjJiZ3Z4UHBQYXhhVE16dzE2LV9OdWtwb3hoSk9fM0gyb3RVOFNuajdvZkk0c1BURGYwckJmNjBEajRR?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### طاقة

**XOM** Exxon Mobil
- [Why the Market Dipped But Exxon Mobil Holdings \(XOM\) Gained Today \- Yahoo\! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOSTJZR3VGbHQ4ZDZlYXJsLUQyRVpPazZjSG41MEJ4RThIWGFMZ1p1bkxVZXozT0QyTUlNZDRPZXlyWkgwLURtWmtsZkMxeDkxVy1TM3V1VnlZMHY5SkI0bVk2SnNWX0EzMTJOU1JWSWhKRmVtZ0hjOUh3WVZUb2FFampiX0U?oc=5) - Yahoo\! Finance Canada (2026\-12\-31); headline only

### رعاية صحية

**LLY** Eli Lilly
- **NEW** [Does Eli Lilly \(LLY\) New Obesity Savings Push Change The Growth Story? \- Yahoo Finance](https://news.google.com/rss/articles/CBMikAFBVV95cUxPVjVma0dtM3ZyTHlRaV9zamF0Y29hOTliMklPVTVCVmg0bFZhY1pxdGpVZXVfSGxZbmJ4M2s0VlBRN2pEMURRcFozQlY1TUw0TDFCYTYwV0hsX2V4RXZLdnBCZ0o3SmcwcnZxOFhUQ1BSc1dBeUI1YmtQRE8wTFJaLWpSRGJ3RXJTek1qaVZmNWE?oc=5) - Yahoo Finance (2027\-01\-01); headline only
- [Healthcare Stocks Slip As Eli Lilly Offers Zepbound Discount \- Finimize](https://news.google.com/rss/articles/CBMikwFBVV95cUxPdWhvWmN5OXlhM29XWjJuc2NldC1YcGJRM2RwdEo0NmRPNlg5ZnNuX2x4bDF4ZUotRmVrbGNIQjB4NFVLcTlhNzlQeEFyNlp4RURZNnpkcFlpVXJIQkU0Wm5IdW8wNzhMTW5LWVp6MWVYOGJOZ0pIdDBuRmVTWmN6Si1tc0VTSUxxM0dvcUJYUmNVYUU?oc=5) - Finimize (2026\-12\-31); headline only

### إنترنت وإعلان

**GOOGL** Alphabet
- [An article says Amazon, Alphabet and Nvidia sha\.\.\. \- Pluang](https://news.google.com/rss/articles/CBMikwFBVV95cUxNM2l6WnRPcXIyLWp4NXVhbnRRZld4WlBNRGpmSWM0NUVXWVc0WkttS053aERFTFhWMHdrMnczeTdEOXJ3WTR2VjN4TVFxc2xzZ1hzOUZRVWpQdU5XbTNyMFNONzBaZXV2SGFZUkdiOWhEdjBZQ3E3TnVtcy1MQU5qWnFLV0tvMlNfZ25kcnA5WmlGNWs?oc=5) - Pluang (2026\-12\-31); headline only
- [Alphabet Director Frances Arnold Proposes Selling 82 Shares \| GOOG SEC Filing \- Form 144 \- StockTitan](https://news.google.com/rss/articles/CBMikwFBVV95cUxPb1RrYVJfWVI2RjAxSW5SbXVkNGd1WkdZUzhaMzM4ZFNpVjNqemlwU1dFYWZUeEVWdXY0T29pNElPX1FfMkIwWlVwMXcyb2ZERlB4RFNSUDFGWC1GTlpSN2JqSkpBQzZscEEzaC1qdGxxYTg0NURBN3MybWVDNVc1YkhhbHdDYkRqcHJmWVlDdWNHaWs?oc=5) - StockTitan (2026\-12\-31); headline only

**META** Meta
- **NEW** [Why Google, Meta and TikTok Couldn’t Block California’s Social Media Law for Kids \- Law Commentary](https://www.lawcommentary.com/articles/california-social-media-law-under-16-google-meta-tiktok) - Law Commentary (2027\-01\-01); article read
- **NEW** [Why Meta AI glasses are banned in the Netherlands \| Explained \- The Hindu](https://news.google.com/rss/articles/CBMiwgFBVV95cUxOcmpTRm9tYV9Cek51ZkZyUEdnekpsZ2h1eGVrcjYtVXBab2FDa3o1T0RCbmRrc0xqNWMxU3JVRXQ2ZjlWZFhtcE0ycWt2dElNV1N6VXVkZFU0WEZDUUp0Rk9qVEQ5QjJ2cVZiNDhlRjYySmFLV2dieHZ6OUtMbHJjckNSeWdLWmsxbEJUMW9HU2ljMDhIWWtzTjE3b2c1Rmo4cmRaZXdqeGtOUGxiOG5JbkRnVUZSdG52R2FNSzFrQV9jQdIByAFBVV95cUxPZEZnaTNnR0Z4VjI3ekN2dXl0ZjdBdUcxWGtMVXJTZHBnclVTa2prTFJLUFBmVTNyZUJ5WUZZdzdmR3pVb1JDbXZ1NHNuOWpvTlNieXNad1ZfUmhUME1MUldfMjZwSV96YXU0dVRvRkpyUmFIODdnTVVKU0NWNG5Td3dsZGd4SWRUMDFvcTBZV0E2TVdLaG52a0RoMFJTSm1yQzdxYnMxSnRHYWhjaFIyU0dZZG5aX0VNcnZZV3dNNFFBYWdib1dNYg?oc=5) - The Hindu (2027\-01\-01); headline only

### تجزئة وسحابة

**AMZN** Amazon
- [Amazon \(AMZN\) Added $394M of Debt a Day Through September \- FourWeekMBA](https://news.google.com/rss/articles/CBMif0FVX3lxTE43aEZzNlZqdHdkUUt1UGpVanB6aDMwMWdFZ1hfNFkxT1RzYkF0VmdsSnRYQ1Jzb2FET0FwZm1YaHdwWDhDYkkyT3BxVVRHYS1GVTRjcnF5Z2toVlBEd0RsTFlvUF9uNzZncTNoeDBTTFlSNWI0SG1SY25lNk0zQVE?oc=5) - FourWeekMBA (2027\-01\-01); headline only
- [Amazon\.com \(AMZN\) Starts Delivery Robot Trials In Austin \- Yahoo Finance](https://news.google.com/rss/articles/CBMimwFBVV95cUxOUWt2X2N5VGFpVDFiUkVPSXFhZmZXWE1GcEt6VGRma1ZmNlMxOVdXUUpqUlVFSS0teVpodVpWNTAxdGdrS183YkNaZkNHeGpDTDZYSFJPQlVCSk1BMzJ4RnpqT1pvTVJ5Tm5iMDJnaEZGTXRIekg0V1E3dzJWckV5Q3VBdVZoWTc2SVUzeEFUOVpMQ1YxYy1uMEVNOA?oc=5) - Yahoo Finance (2027\-01\-01); headline only

### أشباه الموصلات

**NVDA** Nvidia
- **NEW** [Memory Wins Despite Stock Halving, Nvidia Falls and Apple Smiles \- 조선일보](https://www.chosun.com/english/industry-en/2027/01/01/AO7FM44F7ZHNTPAEZAMKH5URDY/) - 조선일보 (2027\-01\-01); headline only
- [US markets today: Nvidia, Broadcom to Anthropic – Which AI stocks ended 2026 with biggest gains and losses? \- Livemint](https://news.google.com/rss/articles/CBMiggJBVV95cUxPUXJCNnlUM2FTNEtrTFExNjJiV1FDV016eFpOOGZ5b19aNnFiTDZiejR4X0NNazdQdVdZQjRZdFdZazdNVUJuTGtwVWVRMXN6NnNQNzI3RFNsYmVjRWFhYUlCM3NIaEVLQURKNkJXTUxuMHVZeEtiM1VnUzMydDh2TGFkRWNuMWJCRzlBcDc1YVkzUkhuQ01NbUhwSlY1S3EtYm1fajUtZzBIUlo0SW9ZZDdQVFdwWG40OWxxT3Y0bzA4T2t2WF9LM1JCakxlTnU2aXFkOTg1RnRTMjZ5cy1kNWo0d0JYY1dqVVdtTTBRVHFQOE1zS1NlVU9vdFFoYlhrckHSAYcCQVVfeXFMTzYzV2xxSFUyMG9xQ1U4T05DVnpXeXFaVkg0NkJ2VEU0ZjlFZGdhc1JZcldZS0hkQ1RoSXIzVkNCXzdIQWFEVTV0NVF6dXBKY0MtX0I2STlMak44ZG9qQVgyZGxQWWJxa0stZ2plNnkyX3lRalRNSHRWb05CdDNFdnNjWlVqVTQ3TVdpWWJJTWJrTWFTd0JvUUNSUWtsT0hIU1lQdUNGRkxCbDY4Z0hiMkhOV1VwNFRkdy1ncVd3eHVHbEgwQWhxTUl1dnFhby1rTnFpMlNEVnh5Mkw1R0pRMjJUQTZIb2laNHZqLTM0UlVuVE1MOVBUeWpxRDV0eDlQbk5ESXhubms?oc=5) - Livemint (2027\-01\-01); headline only

### Software

**MSFT** Microsoft
- **NEW** [Microsoft AI CEO Mustafa Suleyman Shares 15 Predictions For AI In 2027 \- NDTV](https://news.google.com/rss/articles/CBMisAFBVV95cUxQZ2ZGVzlyQ0tvMHpmYU1yZmNzZFNvSndJSF80OGpGS2wzdTBFVnVvcUdCenRJOVU0Xzc5ODB4VElMbDd2d1ZvZmJKOTFEeU1JcXFIb3NFTFphUEJyS0VmUlY2MkhocGtkQnFqNFlIOFRmLTdmVE5zelFKSFZCOUVjT3VlR290U3U1d1ZBMVRzLV9QdGZ5R19OQ0ROZWRiTkZ4bFByWFNDa0xjUktLZ2hJdtIBuAFBVV95cUxPX09NdHBCNEVVaW9kVXhweEFra1c5R0t6cXJfbVhJb2I1Rnk4MU1oVWY4SkpkT2J5VHllWWRma3Q0UFppamVGdHpoSk5rZDJVQTh0NlhOaVBsSm9RMGJmSG5STV9TTlpab2tMSHpoSUZGZEw3ek8zN2h6Qkhya1FyYWM4SGVlSUhjTkxFOGVCenB0dllleEhnQktwS19rYXNQeWNKMVZWbklDUm5QQ0dmODl5bThUR2JG?oc=5) - NDTV (2027\-01\-01); headline only

Company watch: 10 companies, 21 stories, 11 new since the last check, 1 model call.

## The week in the record

**Recap.** 3 suggestions this week, 3 still open, none settled yet, so there is nothing to score.

Period: 2026-12-25 to 2027-01-01
- Picks made this week: 3
- Settled this week: 0
- Still open: 3
- Could not be judged: 0

Nothing here is scored yet: 0 resolved suggestions in total, and 5 is the point where a first look is worth taking. This is not a good week or a bad week, it is a week with nothing to score yet.

Model calls this period: 1838 over 134 runs, 13.7 per run against a ceiling of 890.

Where candidates went over the last 48 runs: news the market has already priced 358, model had no view 135, edge too thin to size a stake 82.
Dropped candidates that have since resolved: 3, model Brier 0.0711 on them.

What this cannot tell you yet: whether the model's probabilities are calibrated. That needs 30 resolved suggestions and there are 0, so the numbers stay raw and this stays a tally rather than a verdict.

## التجارب

| النسخة | الافتراضات | صفقات | نسبة الإصابة | Brier | P&L الورق | الحالة |
| --- | --- | --- | --- | --- | --- | --- |
| امشي ورا السعر (خط الأساس) | المرشح المفضل بتاع السوق نفسه | 0 | مفيش صفقات | مش متقيّم | $0.00 | خط الأساس |
| النسخة v1-current: القواعد الحالية | الميزة >= 0.06 | 0 | مفيش صفقات | مش متقيّم | $0.00 | نشطة |

النسخة بتتقدم بس لو غلبت النشطة على نفس الأسواق المحلولة، بـ 0.01 نقطة Brier على الأقل، وبـ 20 صفقة على الأقل على الناحيتين. والنسخة اللي تخسر بتتقاعد وبتتسمى هنا؛ مفيش حاجة بتتشال في الهدوم.

تكلفة السجل لحد دلوقتي: 1843 نداء موديل و14038 ثانية على 135 تشغيل مقابل 3 اكتشاف - 614.3 نداء و4679.3 ثانية لكل اكتشاف.

## اللي اتشال

اتشالوا بعد احتمال من الموديل: 61. اتحلوا من ساعتها: 3.


- الفحص المضاد كسر الفكرة: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.
- الميزة صغيرة بعد الرسوم: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.
- مفيش سبب إن السوق غلط: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.

دي عينة صغيرة لحد ما تبقى مش صغيرة. موجودة هنا علشان البوابات تتحكم على النتايج مش على شكلها المرتب.

## سجل القياس

كل جهة خدتها المرحلة العميقة وعدّت حد الاختيار، متسجلة بـ $5 للسوق سواء رأس ماله يقدر يحددها أو لأ. كده الميزة بتتقاس قبل أي تنفيذ، ومفيش حاجة هنا اختيار: رسالته والصفحة بيقروا الاختيارات بس.

26 قيد: 25 مفتوح، 1 محلول. صح 1 من 1 (100%)، Brier 0.0225 مقابل سعر بـ 0.0992، ورق P&L $+2.35 على $5 للسوق.
- 2 سوق البوت غيّر جهتهم من ساعة ما اتسجلوا. كل واحد لسه قياس واحد: القيد بيتحسب على الجهة اللي هو عليها دلوقتي، والجهة والاحتمال اللي كان عليه محفوظين جنبها.
من القيود دي، 3 كانوا ينفعوا يتحطوا على رأس مال $20 (3 لسه مفتوحين)؛ الباقي قياس بس.

بالالترتيب: متوسطة 1/1 ($+2.35)

بالالمجال: جيوسياسة1/1 ($+2.35)

## البوابات اللي بتشتغل

الشيل على آخر 48 تشغيل:

- الخبر متسعّر خلاص: 358
- الموديل مالوش رأي: 135
- الميزة أرفع من إننا نحدد ستيك: 82
- البحث عن الأخبار فشل (حد استخدام أو شبكة): 58
- مفيش سبب إن السوق غلط: 33
- الستيك أقل من أقل أوردر في السوق: 33
- تقدير أعمى من غير سبب بتاريخ: 15
- الفحص المضاد كسر الفكرة: 12
- بعيد عن السوق أكتر من إننا نرشحه: 12
- دفتر الأوردرات مش قادر يملا الستيك: 10
- مفيش مقال اتقرأ: 9
- تاريخ السؤال بيخالف تاريخ الحل: 8
- الفرق بين الشراء والبيع واسع: 7
- الميزة صغيرة بعد الرسوم: 6
- مفيش أخبار: 1
- اختيارات اتعملت: 3

مش بوابات: مزوّد الموديل مردّش 22 مرة. دي تشغيلات معرفتش تسأل الموديل، فمفيش مرشح اتقيّم - ومسيبة برة الأرقام فوق بدل ما تتعد كفلتر.

بوابات لسه ماشتغلتش: إجابة موديل مش صالحة؛ دفتر الأوردرات مش مقروء؛ تقديرين اختلفوا؛ الصياغتين مش عدّوا الشرط على نفس الجهة؛ العينات التلاتة افرقتوا أكتر من 10 نقاط؛ ثقة الموديل واطية؛ و11 كمان.

بوابة ماشتغلتش مش معناها بوابة ميتة. ممكن تكون السبب إن اقتراح وحش ماتبعتش، والبوابة الهادية مش بتكلف حاجة. الرقم اللي يستاهل المراقبة مش كام مرة البوابة اشتغلت، لكن الاقتراحات اللي عدّت منها صح ولا لأ.

## المعايرة لحد دلوقتي

سجل بوت اقتراحات بوليماركت
اتولد: 2027-01-01 06:00 UTC

اختيارات اتعملت: 3
اتحلوا: 0
لسه مفتوحين: 3
مش قادرين نحكم عليهم: 0 (مفيش نتيجة اتنشرت في 14 يوم من تاريخ الحل؛ مش داخلين في أي درجة تحت)

No suggestion has resolved yet, so there is no score. The measurement record above has scored 1 market; suggestions are what this section scores.
That is not evidence either way. Come back after a few weeks.

### ستيك الورق: الحجم الأساسي

0 اقتراح محلول لحد دلوقتي، وده قليل إننا نحدد عليه ستيك الورق. بيفضل على الأساسي لحد ما 8 يحلوا.

### المعايرة

أرقام الموديل خام: مفيش تصحيح بيتطبق لحد ما 30 اقتراح يحلوا وفيه 0.

احتمالات الموديل خام. منحنى المعايرة محتاج 30 اقتراح محلول وفيه 0 لحد دلوقتي؛ تركيبه على أقل من كده هيخلي الأرقام تبان أحسن من حقيقتها.

### خط الأساس

السعر على نفس نوع السوق: 0.2157 Brier على 4 سوق محلول كان البوت هيحلله. ده الرقم اللي أي توقع لازم يغلبه.

اقتراحات ورق مفتوحة:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-29  YES Next Russia-Ukraine senior diplomatic meeting by December 31
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15,

سطور لسه بالإنجليزي في التقرير ده: 25. دي بتتصلّح في الدورة اللي بعدها، ومش بتتشال من غير ما تتقال.
