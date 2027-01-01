# اقتراحات بوليماركت

آخر تحديث: 2027-01-01 08:23 UTC

ورق بس. مفيش أي أوردر اتنفذ.

**مفيش حاجة تستاهل تاخدها في التشغيل ده.** دي الحالة العادية، والأرقام تحت بتقول كل حاجة وقفت فين.
- تسعير حسابي غلط: مفيش، بعد فحص 0 زوج من ناحيتين و80 مجموعة متعددة النتائج.
- الأسواق: 2,063 سوق مفتوح في القايمة، 66 عدّوا الفلاتر الصعبة (33 حدث مختلف بعد ضم 33 سوق مكرر لنفس الحدث)، 0 وصلوا للتحليل الكامل.
- الشركات: 10 شركة متابعة، 21 خبر، من غير تغيير من آخر فحص.
- أقرب حالة: Will Leeds United FC win on 2027-01-01? (وقفت لأن البحث عن الأخبار فشل).

## تكلفة تأخير تشغيل واحد

البوت بيقرر على سعر ومش قادر ينفذ غير على سعر تاني: الوسيط في السجل 60.5 دقيقة على آخر 23 فترة، بس الحد الأدنى بينطّي أي تشغيل جوه 720 دقيقة من اللي قبله، فالتأخير محسوب على 720 دقيقة. على 11 سوق بص لهم، و1,595 نافذة 720 دقيقة في مسارات أسعارهم، سعر YES اتحرك بوسيط 0.0 نقطة في 720 دقيقة، واتحرك 6 نقاط على الأقل - اللي هو الحد الأدنى للميزة - في 222 من 1,595 (13.9%).

الانحراف ده مش خسارة - بيجي في الاتجاهين - بس ده الغلط اللي بيدفعه أي إعادة تشغيل لما تملا التشغيل متأخر بدل سعر القرار، وهو حجم الغلطة لما الميزة تبقى رفيعة. ولما المسار ما يوصلش لبعيد كده، التنفيذ بيبقى على سعر القرار والصفقة بتتحسب مش قابلة للقياس.

- Price paths stored: 12 (asked as interval=1d at 300s, merged run over run so each reaches back to the first fetch of that market: 3.4 to 30.6 hours of it here, kept at the 300s resolution they were fetched at)
- مسارات اتجابت التشغيل ده: 12

الاختبار الرجعي مش بيخلي نسبة الإصابة تزيد. بيقدر يقول أي قاعدة كانت هتعمل أحسن على البيانات اللي في السجل، وممكن يتحاكى على البيانات دي نفسها.

## تسعير حسابي غلط

دي مش محتاجة رأي في المستقبل. لو مجموعة نتايج لازم تدفع $1 بالظبط اشتريت بأقل من $1 بعد الرسوم، المكسب حسابي. ولسه ورق بس: مفيش حاجة بتتشرى هنا.

مفيش ولا واحد في الدورة دي. اتفحص 0 زوج من الجهتين و80 مجموعة متعددة النتائج، واتسعّر 0 منهم على الأسعار الحقيقية.

## التشغيل ده
- بدأ: 2027-01-01 08:10 UTC
- التشغيل اللي قبله خلص: 2027-01-01 07:07 UTC (قبل ده بـ 63 دقيقة)
- تليجرام: اتبعت.
- أسواق مفتوحة في القايمة: 2063
- أسواق عدّت الفلاتر الصعبة: 66
- صحة فيد الأسواق: تمام (2063 من 2063 سوق مظبوط)
- أسواق مكررة لنفس الحدث: 33
- أسواق اتاختارت للتحليل العميق: 41
- أسواق وصلت للتحليل العميق: 0
- Resolution windows: 8 markets within 48 hours of resolution; 0 of them reached the deep analysis (8 were added to the pool to get there)
- نداءات موديل اتصرفت: 52 (الحد 890)
- أسواق حللتها المرحلة العميقة: 0 (الحد 110)
- اختيارات اتاخدت: 0
- مكان التقدير الأعمى، بالمجل (مرحلة الدفعة، محفوظ على التشغيلات): رياضة 22 سوق، 18.0 نقطة في المتوسط؛ جيوسياسة 16 سوق، 27.2 نقطة في المتوسط؛ أخرى 7 سوق، 20.6 نقطة في المتوسط؛ كريبتو 6 سوق، 23.8 نقطة في المتوسط؛ شركات وأرباح 3 سوق، 18.0 نقطة في المتوسط
- انحياز التقدير، مرحلة الدفعة: 464 صف، متوسط البعد 23.7 نقطة قبل التصحيح و19.4 بعده، و89% عدّوا حد 6 نقطة قبل و91% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.185 + 0.448 × السعر.
- انحياز التقدير، المرحلة العميقة: 114 صف، متوسط البعد 18.8 نقطة قبل التصحيح و14.3 بعده، و81% عدّوا حد 6 نقطة قبل و76% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.022 + 0.737 × السعر.
- Arabic asked again on 20 markets: 20 came back with it, 0 did not
- ملفات مرفقة: markets-en.csv, markets-ar.csv

## عينة المعايرة

- قاعدة العينة: كل سوق جاوبت عليه المرحلة العميقة، زائد 100 سوق من الدفعة الأقرب للحل، صف لكل سوق في كل تشغيل. العينة بطبيعتها متقلّة ناحية الأسواق اللي بتحل قريب، فالأرقام دي بتوصف الأسواق القريبة أحسن من الفيد كله.
- متخزن دلوقتي: 464 صف على 55 سوق مستنيين الحل؛ 0 صف انتهت صلاحيتهم من غير تقييم من بداية السجل (أقدم من 7 يوم).
- اتقيّموا: 2 سوق، 3 صف.
- قليلين إننا نقرأهم: 2 سوق اتقيّم، ومحتاجين 30 قبل ما الرقم يقول أي حاجة.
- مزوّد الموديل: fallback-3 (gemini-3.5-flash-lite)، لأن الأساسي رفض
- مفاتيح الموديل النهارده: fallback 98/450، fallback-2 98/450، fallback-3 98/450، fallback-4 96/450، fallback-5 90/450

الأسواق اللي عدّت الفلاتر، بالمجل: رياضة 13، جيوسياسة 10، كريبتو 5، أخرى 4، شركات وأرباح 1 (أخرى 4 من 33، 12%)
كل السوق، بالمجل: أخرى 792، رياضة 475، جيوسياسة 242، سياسة وانتخابات 195، كريبتو 145، شركات وأرباح 143، اقتصاد والفيدرالي 71 (أخرى 792 من 2063، 38%)

فين الباقي راح:
- القواعد مش بتحدد السؤال: 0
- مفيش أخبار تنفع: 0
- البحث عن الأخبار فشل: 41
- الخبر متسعّر خلاص: 0
- الفرق بين الشراء والبيع واسع: 0
- مفيش دفتر أوردرات: 0
- دفتر الأوردرات مش مقروء: 0
- مفيش مقال اتقرأ: 0
- الموديل مالوش رأي: 0
- إجابة الموديل مش صالحة: 0
- ثقة الموديل واطية: 0
- مزوّد الموديل مردّش: 0
- مفيش مفتاح موديل متظبط: 0
- سجل البوت نفسه وقفه: 0
- تقدير أعمى من غير سبب بتاريخ: 0
- بعيد عن السوق أكتر من إننا نرشحه: 0
- السبب بيقول السوق اتحل خلاص: 0
- التقدير اتحرك أكتر من 25 نقطة من آخر تشغيل: 0
- التقديرين اختلفوا: 0
- الصياغتين مش عدّوا الشرط على نفس الجهة: 0
- القواعد مش مقروءة بثقة: 0
- مفيش سبب إن السوق غلط: 0
- الفحص المضاد كسر الفكرة: 0
- الميزة صغيرة بعد الرسوم: 0
- دفتر الأوردرات مش قادر يملا الستيك: 0
- التنفيذ هيعدّي الحد: 0

الجدول بيعد كل سوق التشغيل حكم عليه. الملف سايب برّه 1 سوق تقديرهم كان جوه 6 نقط من السعر، فعدّ صفوفه مش هيطابق الجدول ده.

إجابات الموديل التشغيل ده جت من المزوّد البديل (gemini-3.5-flash-lite). الأساسي مكانش متاح، فده موديل مختلف عن اللي البرومبتات اتكتبت له.

ملاحظات التشغيل:
- Santiment: متخزن من 2026-12-31 12:45 UTC (19 ساعة قديم)؛ مفيش نداء اتعمل التشغيل ده.
- تقديرات الدفعة: 788 من 791 سوق رجعوا برقم في 32 دفعة (أكبر 25، 243 ثانية وقت موديل، 0 من غير إجابة، 0 معرفش نسأل عليه، 3 من غير رأي).
- الدورة دي جت بعد 63 دقيقة من اللي قبلها، جوّه أرضية الـ720 دقيقة، لأن 8 سوق في السوق كله عدّوا نافذة حل من ساعة الدورة اللي قبلها. الدورة دي سجّلتهم.
- The batch prompt carried no price this run: every market the eligibility stage priced was priced blind, and the price was compared to the answer in code afterwards.
- The deep prompt carried the price this run: the stage that decides a pick was shown what the market thinks, and its number was compared to that price in code afterwards.

## أقرب حالة التشغيل ده

Will Leeds United FC win on 2027-01-01? (رياضة) وقفت هنا: the news search failed (rate limit or network).

## النتيجة

Nothing to report: the news search failed for every market this run, so nothing was read and nothing was judged. That is not a quiet market.

## الشركات والقطاعات

(الملخصات اللي تحت مكتوبة بالعربي من الموديل اللي قرا الأخبار، ونفس السطر بالإنجليزي في التقرير الإنجليزي. عناوين الأخبار سايبينها زي ما الصحف نشرتها، مش مترجمة.)

(من غير تغيير من 2027-01-01 06:00 UTC، 2 ساعة فاتوا؛ المتابعة بتتحدث كام مرة في اليوم، مش كل تشغيل. علامات NEW تحت من الفحص ده.)

اتفحصت 2027-01-01 06:00 UTC. الجديد من آخر فحص متعلم عليه NEW.

ده مراقب أخبار. بيقول اللي حصل ومعناه للشركة. مش بيتوقع سعر السهم ومش بينفذ أي أوردر.

### عربيات وطاقة

**TSLA** Tesla
- **NEW** [What Does Tesla (TSLA) Face From The 15 Year China Car Ban? - Yahoo Finance](https://finance.yahoo.com/economy/policy/articles/does-tesla-tsla-face-15-050859706.html) - Yahoo Finance (2027-01-01)؛ المقال اتقرا، جزء منه
- **NEW** [Tesla (NASDAQ: TSLA) Optimus V3 Finally Surfaces Nine Months Late, With Deliveries Still A Year Away - Foreign Policy Journal](https://news.google.com/rss/articles/CBMi3gFBVV95cUxPaWpkbDRKaVo1U0p1NlNsdnBUMTZ4clhPR3E3azcyYzhLN2doTzh0YTBoUEJYUXR1ajdVMU5iS041TFN0NXJhUEFRaUt1R3BLQ2JQT0NMQ1RTUy1zazlBRDhiWkFkMmhCT2N6dnQ0VUVrY2hsczJWb0V3REhkbmY5NGI4NzBVYnJrN011dWtpbTk2OGdzem5aWGVIeTFBcDBFeS0yTkUtRkZEcy1mZEhsWW85WUNiWTVYaGVoWkticVUxWHJmTnZRTlF4V2hDSy0xNERaUnpyeXhOWHpWVnc?oc=5) - Foreign Policy Journal (2027-01-01)؛ العنوان بس

### بنوك

**JPM** JPMorgan Chase
- **NEW** [JPM vs. BAC: Which Banking Giant is Likely to Outperform in 2027? - The Globe and Mail](https://news.google.com/rss/articles/CBMi4gFBVV95cUxQOUtDaGg0U05vNjgtR2V3X25nNWhoOS1QY2lCYVFWbHlnbnZGd2duSUlyNmc4REdtUlBOdEh2alNoZHRHbmtNRzZEZ3o4MEJfa2ZzWmtDMW9rQkFzcllxdzRfa2ZDVlY4U21qNEl3RUpyWlhuazFRTkNTajZacDVCWUNORzUzdk91dU84aVZLRko2ZGFZNE0tLU1yMWF2VDlYdEd4MWNndkNXaXlSdHR1UjMwNDRvb1loVkkzTl9Md19MM1paMElabEw2RTJhc0gzQU9fb2w3MW1TSzBxWmlLVWFB?oc=5) - The Globe and Mail (2027-01-01)؛ العنوان بس
- **NEW** [JP Morgan Chase & (JPM): Structured note tied to S&P 500 with 75% barrier, due 2032 - Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOUWpmUzBsVlJ3VlY4Z2gyRno3QVptRVA5eGlJQmNDQW1lZWN2QXBSTWJoLXpuU2M2OHpJaEE0Mkp5bmNXdVNKZzdGa0QzTmY1ZWdyN2F2X003SHpETFN2SDQxS1E3alk4WndkbmhTbEVoWGxZWmpUN0psMXJqdVZ0TUgxNGNFMWhQMW5Z?oc=5) - Quantisnow (2026-12-31)؛ العنوان بس

### هاردوير استهلاكي

**AAPL** Apple
- **NEW** [Did Apple's stock split make shareholders richer for NASDAQ:AAPL by chanceuponatrade - TradingView](https://www.tradingview.com/chart/AAPL/QpL4egP7-Did-Apple-s-stock-split-make-shareholders-richer/) - TradingView (2027-01-01)؛ العنوان بس
- [Apple (AAPL) Is Carrying A Record $14.5 Billion Of Inventory - Yahoo Finance](https://news.google.com/rss/articles/CBMimgFBVV95cUxQQmxyTXZ6NWpGOF85NGdxUDRRUnJmd3I4dUk1NnRacHI1SnpRWHhOZWoyeTNrdElNMkVnY2s2RXRfTDF6YnFJaHhtbU1BbkhYTG8wNGx1U29LVjFxaU51ZjJiZ3Z4UHBQYXhhVE16dzE2LV9OdWtwb3hoSk9fM0gyb3RVOFNuajdvZkk0c1BURGYwckJmNjBEajRR?oc=5) - Yahoo Finance (2027-01-01)؛ العنوان بس

### طاقة

**XOM** Exxon Mobil
- [Why the Market Dipped But Exxon Mobil Holdings (XOM) Gained Today - Yahoo! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOSTJZR3VGbHQ4ZDZlYXJsLUQyRVpPazZjSG41MEJ4RThIWGFMZ1p1bkxVZXozT0QyTUlNZDRPZXlyWkgwLURtWmtsZkMxeDkxVy1TM3V1VnlZMHY5SkI0bVk2SnNWX0EzMTJOU1JWSWhKRmVtZ0hjOUh3WVZUb2FFampiX0U?oc=5) - Yahoo! Finance Canada (2026-12-31)؛ العنوان بس

### رعاية صحية

**LLY** Eli Lilly
- **NEW** [Does Eli Lilly (LLY) New Obesity Savings Push Change The Growth Story? - Yahoo Finance](https://news.google.com/rss/articles/CBMikAFBVV95cUxPVjVma0dtM3ZyTHlRaV9zamF0Y29hOTliMklPVTVCVmg0bFZhY1pxdGpVZXVfSGxZbmJ4M2s0VlBRN2pEMURRcFozQlY1TUw0TDFCYTYwV0hsX2V4RXZLdnBCZ0o3SmcwcnZxOFhUQ1BSc1dBeUI1YmtQRE8wTFJaLWpSRGJ3RXJTek1qaVZmNWE?oc=5) - Yahoo Finance (2027-01-01)؛ العنوان بس
- [Healthcare Stocks Slip As Eli Lilly Offers Zepbound Discount - Finimize](https://news.google.com/rss/articles/CBMikwFBVV95cUxPdWhvWmN5OXlhM29XWjJuc2NldC1YcGJRM2RwdEo0NmRPNlg5ZnNuX2x4bDF4ZUotRmVrbGNIQjB4NFVLcTlhNzlQeEFyNlp4RURZNnpkcFlpVXJIQkU0Wm5IdW8wNzhMTW5LWVp6MWVYOGJOZ0pIdDBuRmVTWmN6Si1tc0VTSUxxM0dvcUJYUmNVYUU?oc=5) - Finimize (2026-12-31)؛ العنوان بس

### إنترنت وإعلان

**GOOGL** Alphabet
- [An article says Amazon, Alphabet and Nvidia sha... - Pluang](https://news.google.com/rss/articles/CBMikwFBVV95cUxNM2l6WnRPcXIyLWp4NXVhbnRRZld4WlBNRGpmSWM0NUVXWVc0WkttS053aERFTFhWMHdrMnczeTdEOXJ3WTR2VjN4TVFxc2xzZ1hzOUZRVWpQdU5XbTNyMFNONzBaZXV2SGFZUkdiOWhEdjBZQ3E3TnVtcy1MQU5qWnFLV0tvMlNfZ25kcnA5WmlGNWs?oc=5) - Pluang (2026-12-31)؛ العنوان بس
- [Alphabet Director Frances Arnold Proposes Selling 82 Shares \| GOOG SEC Filing - Form 144 - StockTitan](https://news.google.com/rss/articles/CBMikwFBVV95cUxPb1RrYVJfWVI2RjAxSW5SbXVkNGd1WkdZUzhaMzM4ZFNpVjNqemlwU1dFYWZUeEVWdXY0T29pNElPX1FfMkIwWlVwMXcyb2ZERlB4RFNSUDFGWC1GTlpSN2JqSkpBQzZscEEzaC1qdGxxYTg0NURBN3MybWVDNVc1YkhhbHdDYkRqcHJmWVlDdWNHaWs?oc=5) - StockTitan (2026-12-31)؛ العنوان بس

**META** Meta
- **NEW** [Why Google, Meta and TikTok Couldn’t Block California’s Social Media Law for Kids - Law Commentary](https://www.lawcommentary.com/articles/california-social-media-law-under-16-google-meta-tiktok) - Law Commentary (2027-01-01)؛ المقال اتقرا
- **NEW** [Why Meta AI glasses are banned in the Netherlands \| Explained - The Hindu](https://news.google.com/rss/articles/CBMiwgFBVV95cUxOcmpTRm9tYV9Cek51ZkZyUEdnekpsZ2h1eGVrcjYtVXBab2FDa3o1T0RCbmRrc0xqNWMxU3JVRXQ2ZjlWZFhtcE0ycWt2dElNV1N6VXVkZFU0WEZDUUp0Rk9qVEQ5QjJ2cVZiNDhlRjYySmFLV2dieHZ6OUtMbHJjckNSeWdLWmsxbEJUMW9HU2ljMDhIWWtzTjE3b2c1Rmo4cmRaZXdqeGtOUGxiOG5JbkRnVUZSdG52R2FNSzFrQV9jQdIByAFBVV95cUxPZEZnaTNnR0Z4VjI3ekN2dXl0ZjdBdUcxWGtMVXJTZHBnclVTa2prTFJLUFBmVTNyZUJ5WUZZdzdmR3pVb1JDbXZ1NHNuOWpvTlNieXNad1ZfUmhUME1MUldfMjZwSV96YXU0dVRvRkpyUmFIODdnTVVKU0NWNG5Td3dsZGd4SWRUMDFvcTBZV0E2TVdLaG52a0RoMFJTSm1yQzdxYnMxSnRHYWhjaFIyU0dZZG5aX0VNcnZZV3dNNFFBYWdib1dNYg?oc=5) - The Hindu (2027-01-01)؛ العنوان بس

### تجزئة وسحابة

**AMZN** Amazon
- [Amazon (AMZN) Added $394M of Debt a Day Through September - FourWeekMBA](https://news.google.com/rss/articles/CBMif0FVX3lxTE43aEZzNlZqdHdkUUt1UGpVanB6aDMwMWdFZ1hfNFkxT1RzYkF0VmdsSnRYQ1Jzb2FET0FwZm1YaHdwWDhDYkkyT3BxVVRHYS1GVTRjcnF5Z2toVlBEd0RsTFlvUF9uNzZncTNoeDBTTFlSNWI0SG1SY25lNk0zQVE?oc=5) - FourWeekMBA (2027-01-01)؛ العنوان بس
- [Amazon.com (AMZN) Starts Delivery Robot Trials In Austin - Yahoo Finance](https://news.google.com/rss/articles/CBMimwFBVV95cUxOUWt2X2N5VGFpVDFiUkVPSXFhZmZXWE1GcEt6VGRma1ZmNlMxOVdXUUpqUlVFSS0teVpodVpWNTAxdGdrS183YkNaZkNHeGpDTDZYSFJPQlVCSk1BMzJ4RnpqT1pvTVJ5Tm5iMDJnaEZGTXRIekg0V1E3dzJWckV5Q3VBdVZoWTc2SVUzeEFUOVpMQ1YxYy1uMEVNOA?oc=5) - Yahoo Finance (2027-01-01)؛ العنوان بس

### أشباه الموصلات

**NVDA** Nvidia
- **NEW** [Memory Wins Despite Stock Halving, Nvidia Falls and Apple Smiles - 조선일보](https://www.chosun.com/english/industry-en/2027/01/01/AO7FM44F7ZHNTPAEZAMKH5URDY/) - 조선일보 (2027-01-01)؛ العنوان بس
- [US markets today: Nvidia, Broadcom to Anthropic – Which AI stocks ended 2026 with biggest gains and losses? - Livemint](https://news.google.com/rss/articles/CBMiggJBVV95cUxPUXJCNnlUM2FTNEtrTFExNjJiV1FDV016eFpOOGZ5b19aNnFiTDZiejR4X0NNazdQdVdZQjRZdFdZazdNVUJuTGtwVWVRMXN6NnNQNzI3RFNsYmVjRWFhYUlCM3NIaEVLQURKNkJXTUxuMHVZeEtiM1VnUzMydDh2TGFkRWNuMWJCRzlBcDc1YVkzUkhuQ01NbUhwSlY1S3EtYm1fajUtZzBIUlo0SW9ZZDdQVFdwWG40OWxxT3Y0bzA4T2t2WF9LM1JCakxlTnU2aXFkOTg1RnRTMjZ5cy1kNWo0d0JYY1dqVVdtTTBRVHFQOE1zS1NlVU9vdFFoYlhrckHSAYcCQVVfeXFMTzYzV2xxSFUyMG9xQ1U4T05DVnpXeXFaVkg0NkJ2VEU0ZjlFZGdhc1JZcldZS0hkQ1RoSXIzVkNCXzdIQWFEVTV0NVF6dXBKY0MtX0I2STlMak44ZG9qQVgyZGxQWWJxa0stZ2plNnkyX3lRalRNSHRWb05CdDNFdnNjWlVqVTQ3TVdpWWJJTWJrTWFTd0JvUUNSUWtsT0hIU1lQdUNGRkxCbDY4Z0hiMkhOV1VwNFRkdy1ncVd3eHVHbEgwQWhxTUl1dnFhby1rTnFpMlNEVnh5Mkw1R0pRMjJUQTZIb2laNHZqLTM0UlVuVE1MOVBUeWpxRDV0eDlQbk5ESXhubms?oc=5) - Livemint (2027-01-01)؛ العنوان بس

### Software

**MSFT** Microsoft
- **NEW** [Microsoft AI CEO Mustafa Suleyman Shares 15 Predictions For AI In 2027 - NDTV](https://news.google.com/rss/articles/CBMisAFBVV95cUxQZ2ZGVzlyQ0tvMHpmYU1yZmNzZFNvSndJSF80OGpGS2wzdTBFVnVvcUdCenRJOVU0Xzc5ODB4VElMbDd2d1ZvZmJKOTFEeU1JcXFIb3NFTFphUEJyS0VmUlY2MkhocGtkQnFqNFlIOFRmLTdmVE5zelFKSFZCOUVjT3VlR290U3U1d1ZBMVRzLV9QdGZ5R19OQ0ROZWRiTkZ4bFByWFNDa0xjUktLZ2hJdtIBuAFBVV95cUxPX09NdHBCNEVVaW9kVXhweEFra1c5R0t6cXJfbVhJb2I1Rnk4MU1oVWY4SkpkT2J5VHllWWRma3Q0UFppamVGdHpoSk5rZDJVQTh0NlhOaVBsSm9RMGJmSG5STV9TTlpab2tMSHpoSUZGZEw3ek8zN2h6Qkhya1FyYWM4SGVlSUhjTkxFOGVCenB0dllleEhnQktwS19rYXNQeWNKMVZWbklDUm5QQ0dmODl5bThUR2JG?oc=5) - NDTV (2027-01-01)؛ العنوان بس

متابعة الشركات: 10 شركة، 21 خبر، متخزنة من آخر فحص، 0 نداء موديل.

## التجارب

| النسخة | الافتراضات | صفقات | نسبة الإصابة | Brier | متوسط العائد | «Status» |
| --- | --- | --- | --- | --- | --- | «---» |
| امشي ورا السعر (خط الأساس) | المرشح المفضل بتاع السوق نفسه | 0 | مفيش صفقات | مش متقيّم | مش متقيّم | «baseline» |
| النسخة v1-current: القواعد الحالية | الميزة >= 0.06 | 0 | مفيش صفقات | مش متقيّم | مش متقيّم | «active» |

النسخة بتتقدم بس لو غلبت النشطة على نفس الأسواق المحلولة، بـ 0.01 نقطة Brier على الأقل، وبـ 20 صفقة على الأقل على الناحيتين. والنسخة اللي تخسر بتتقاعد وبتتسمى هنا؛ مفيش حاجة بتتشال في الهدوم.

تكلفة السجل لحد دلوقتي: 1969 نداء موديل و15259 ثانية على 137 تشغيل مقابل 3 اكتشاف - 656.3 نداء و5086.3 ثانية لكل اكتشاف.

## اللي اتشال

اتشالوا بعد احتمال من الموديل: 64. اتحلوا من ساعتها: 3.


- الفحص المضاد كسر الفكرة: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.
- الميزة صغيرة بعد الرسوم: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.
- مفيش سبب إن السوق غلط: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.

دي عينة صغيرة لحد ما تبقى مش صغيرة. موجودة هنا علشان البوابات تتحكم على النتايج مش على شكلها المرتب.

## سجل القياس

كل جهة خدتها المرحلة العميقة وعدّت حد الاختيار، متسجلة مهما كان التشغيل قرر عنها. كده الميزة بتتقاس، ومفيش حاجة هنا اختيار: رسالته والصفحة بيقروا الاختيارات بس. كل قيد محتفظ بالسعر اللي اتاخد عليه وبالربح اللي السعر ده دفع، بنسبة من اللي الجهة كلفته.

27 قيد: 26 مفتوح، 1 محلول. صح 1 من 1 (100%)، Brier 0.0225 مقابل سعر بـ 0.0992، ومفيش ربح متسجل على المحلولين.
- 2 سوق البوت غيّر جهتهم من ساعة ما اتسجلوا. كل واحد لسه قياس واحد: القيد بيتحسب على الجهة اللي هو عليها دلوقتي، والجهة والاحتمال اللي كان عليه محفوظين جنبها.
كل قيد جهة واحدة اتاخدت وبتتحسب لما تحل. مفيش حاجة هنا مركز ومفيش حاجة بتتحط.

بالترتيب: متوسطة 1/1

بالمجال: جيوسياسة 1/1

## البوابات اللي بتشتغل

الشيل على آخر 48 تشغيل:

- الخبر متسعّر خلاص: 374
- الموديل مالوش رأي: 143
- البحث عن الأخبار فشل (حد استخدام أو شبكة): 99
- مفيش سبب إن السوق غلط: 33
- تقدير أعمى من غير سبب بتاريخ: 18
- بعيد عن السوق أكتر من إننا نرشحه: 13
- الفحص المضاد كسر الفكرة: 12
- دفتر الأوردرات مش قادر يملا الستيك: 10
- الميزة صغيرة بعد الرسوم: 9
- مفيش مقال اتقرأ: 9
- تاريخ السؤال بيخالف تاريخ الحل: 8
- الفرق بين الشراء والبيع واسع: 7
- التلات عينات افرقتوا أكتر من 10 نقطة: 2
- مفيش أخبار: 1
- الصياغتين مش عدّوا الشرط على نفس الجهة: 1
- اختيارات اتعملت: 3
- 115 استبعاد ببوابات النسخة دي ماعندهاش خلاص مش موجودين في الجدول ده: دول تاريخ، مش فلاتر.

مش بوابات: مزوّد الموديل مردّش 22 مرة. دي تشغيلات معرفتش تسأل الموديل، فمفيش مرشح اتقيّم - ومسيبة برة الأرقام فوق بدل ما تتعد كفلتر.

بوابات لسه ماشتغلتش: إجابة الموديل مش صالحة؛ دفتر الأوردرات مش مقروء؛ التقديرين اختلفوا؛ ثقة الموديل واطية؛ السبب بيقول السوق اتحل خلاص؛ مفيش دفتر أوردرات؛ و7 غيرها

بوابة ماشتغلتش مش معناها بوابة ميتة. ممكن تكون السبب إن اقتراح وحش ماتبعتش، والبوابة الهادية مش بتكلف حاجة. الرقم اللي يستاهل المراقبة مش كام مرة البوابة اشتغلت، لكن الاقتراحات اللي عدّت منها صح ولا لأ.

## المعايرة لحد دلوقتي

سجل بوت اقتراحات بوليماركت
اتولد: 2027-01-01 08:23 UTC

اختيارات اتعملت: 2
اتحلوا: 0
لسه مفتوحين: 2
مش قادرين نحكم عليهم: 0 (مفيش نتيجة اتنشرت في 14 يوم من تاريخ الحل؛ مش داخلين في أي درجة تحت)

مفيش اقتراح اتحل لسه، فمفيش نتيجة. سجل القياس اللي فوق اتقيّم فيه 1 سوق؛ الاقتراحات هي اللي القسم ده بيقيّمها.
ده مش دليل في أي اتجاه. ارجع بعد كام أسبوع.

### سجل البوت نفسه: شغال

0 اقتراح محلول لحد دلوقتي، وده قليل إننا نحكم على السجل بيه. بيتقري من 8.

### المعايرة

أرقام الموديل خام: مفيش تصحيح بيتطبق لحد ما 30 اقتراح يحلوا وفيه 0.

احتمالات الموديل خام. منحنى المعايرة محتاج 30 اقتراح محلول وفيه 0 لحد دلوقتي؛ تركيبه على أقل من كده هيخلي الأرقام تبان أحسن من حقيقتها.

### خط الأساس

السعر على نفس نوع السوق: 0.1326 Brier على 7 سوق محلول كان البوت هيحلله. ده الرقم اللي أي توقع لازم يغلبه.

اقتراحات ورق مفتوحة:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...

سطور لسه بالإنجليزي في التقرير ده: 6. دي بتتصلّح في الدورة اللي بعدها، ومش بتتشال من غير ما تتقال.
