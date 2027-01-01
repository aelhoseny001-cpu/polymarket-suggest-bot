# اقتراحات بوليماركت

آخر تحديث: 2027-01-01 09:58 UTC

ورق بس. مفيش أي أوردر اتنفذ.

**مفيش حاجة تستاهل تاخدها في التشغيل ده.** دي الحالة العادية، والأرقام تحت بتقول كل حاجة وقفت فين.
- تسعير حسابي غلط: مفيش، بعد فحص 32 زوج من ناحيتين و75 مجموعة متعددة النتائج.
- الأسواق: 2,090 سوق مفتوح في القايمة، 77 عدّوا الفلاتر الصعبة (34 حدث مختلف بعد ضم 43 سوق مكرر لنفس الحدث)، 32 وصلوا للتحليل الكامل.
- الشركات: 10 شركة متابعة، 18 خبر، 11 خبر جديد من آخر فحص.
- أقرب حالة: Millwall FC vs. Wolverhampton Wanderers FC: Both Teams to Score (وقفت لأن الفحص المضاد كسر الفكرة).

## تكلفة تأخير تشغيل واحد

البوت بيقرر على سعر ومش قادر ينفذ غير على سعر تاني: الوسيط في السجل 60.5 دقيقة على آخر 23 فترة، بس الحد الأدنى بينطّي أي تشغيل جوه 720 دقيقة من اللي قبله، فالتأخير محسوب على 720 دقيقة. على 12 سوق بص لهم، و1,740 نافذة 720 دقيقة في مسارات أسعارهم، سعر YES اتحرك بوسيط 0.0 نقطة في 720 دقيقة، واتحرك 6 نقاط على الأقل - اللي هو الحد الأدنى للميزة - في 0 من 1,740 (0.0%).

الانحراف ده مش خسارة - بيجي في الاتجاهين - بس ده الغلط اللي بيدفعه أي إعادة تشغيل لما تملا التشغيل متأخر بدل سعر القرار، وهو حجم الغلطة لما الميزة تبقى رفيعة. ولما المسار ما يوصلش لبعيد كده، التنفيذ بيبقى على سعر القرار والصفقة بتتحسب مش قابلة للقياس.

- مسارات أسعار متخزنة: 12 (متطلوبة بنطاق 1 يوم كل 300 ثانية، ومضموعة تشغيل ورا تشغيل فكل واحد بيرجع لأول جلب للسوق ده: من 23.9 لـ 30.6 ساعة هنا، ومتسابة على 300 ثانية زي ما اتجابت)
- مسارات اتجابت التشغيل ده: 12

الاختبار الرجعي مش بيخلي نسبة الإصابة تزيد. بيقدر يقول أي قاعدة كانت هتعمل أحسن على البيانات اللي في السجل، وممكن يتحاكى على البيانات دي نفسها.

## تسعير حسابي غلط

دي مش محتاجة رأي في المستقبل. لو مجموعة نتايج لازم تدفع $1 بالظبط اشتريت بأقل من $1 بعد الرسوم، المكسب حسابي. ولسه ورق بس: مفيش حاجة بتتشرى هنا.

مفيش ولا واحد في الدورة دي. اتفحص 32 زوج من الجهتين و75 مجموعة متعددة النتائج، واتسعّر 0 منهم على الأسعار الحقيقية.

## التشغيل ده
- بدأ: 2027-01-01 09:44 UTC
- التشغيل اللي قبله خلص: 2027-01-01 08:23 UTC (قبل ده بـ 81 دقيقة)
- تليجرام: اتبعت.
- أسواق مفتوحة في القايمة: 2090
- أسواق عدّت الفلاتر الصعبة: 77
- صحة فيد الأسواق: تمام (2090 من 2090 سوق مظبوط)
- أسواق مكررة لنفس الحدث: 43
- أسواق اتاختارت للتحليل العميق: 43
- أسواق وصلت للتحليل العميق: 32
- نوافذ الحل: 10 سوق فاضل لهم أقل من 48 ساعة للحل؛ 9 منهم وصلوا التحليل العميق (9 اتضافوا للمخزون عشان يوصلوا)
- نداءات موديل اتصرفت: 116 (الحد 890)
- أسواق حللتها المرحلة العميقة: 32 (الحد 110)
- اختيارات اتاخدت: 0
- مسار القياس: 17 جهة اتسعّرت، 17 جوه نطاق 15-85، 9 عند فرق 6 نقطة، 8 عند ميزة 6 نقطة، 4 اتسجلوا
- البعد عن السعر: مرحلة الدفعة 18.4 نقطة في المتوسط على 17 سوق، والمرحلة العميقة 9.1 على 17 من 32 وصلوا للتحليل العميق
- مكان التقدير الأعمى، بالمجل (مرحلة الدفعة، محفوظ على التشغيلات): رياضة 29 سوق، 15.2 نقطة في المتوسط؛ جيوسياسة 16 سوق، 23.0 نقطة في المتوسط؛ أخرى 11 سوق، 15.1 نقطة في المتوسط؛ كريبتو 8 سوق، 18.6 نقطة في المتوسط؛ شركات وأرباح 3 سوق، 18.0 نقطة في المتوسط
- Estimate stability since the last pass: batch 741 markets, median 5.0 points (worst 70.8)
- Deep stage distance from the price: 11.9 points median over 17 markets with the price in the prompt; after the evidence audit 8.3 points, and 0% of them more than 25 points away. Measured on fallback, not the primary: the primary refused this pass, so this number is not comparable with one measured on it.
المراجعة قرّبت التقدير من السعر أوي أكتر من أول رقم طلعه الموديل نفسه: بالأدلة دي المرحلة العميقة بتصادق على السوق مش بتختلف معاه، ومرحلة بتصادق على السعر مش هتقدر تغلبه.
- انحياز التقدير، مرحلة الدفعة: 498 صف، متوسط البعد 22.9 نقطة قبل التصحيح و19.0 بعده، و87% عدّوا حد 6 نقطة قبل و90% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.173 + 0.477 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- انحياز التقدير، المرحلة العميقة: 125 صف، متوسط البعد 17.8 نقطة قبل التصحيح و14.2 بعده، و76% عدّوا حد 6 نقطة قبل و76% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.028 + 0.745 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- ملفات مرفقة: markets-en.csv, markets-ar.csv

## عينة المعايرة

- قاعدة العينة: كل سوق جاوبت عليه المرحلة العميقة، زائد 100 سوق من الدفعة الأقرب للحل، صف لكل سوق في كل تشغيل. العينة بطبيعتها متقلّة ناحية الأسواق اللي بتحل قريب، فالأرقام دي بتوصف الأسواق القريبة أحسن من الفيد كله.
- متخزن دلوقتي: 498 صف على 57 سوق مستنيين الحل؛ 0 صف انتهت صلاحيتهم من غير تقييم من بداية السجل (أقدم من 7 يوم).
- اتقيّموا: 2 سوق، 3 صف.
- قليلين إننا نقرأهم: 2 سوق اتقيّم، ومحتاجين 30 قبل ما الرقم يقول أي حاجة.
- بصمة برومبت المرحلة العميقة: 69022de68bdd
- المزوّد: احتياطي (gemini-3.5-flash-lite)، لأن الأساسي رفض
- مفاتيح الموديل النهارده: fallback 122/450، fallback-2 121/450، fallback-3 121/450، fallback-4 119/450، fallback-5 113/450

الأسواق اللي عدّت الفلاتر، بالمجل: رياضة 13، جيوسياسة 10، أخرى 5، كريبتو 5، شركات وأرباح 1 (أخرى 5 من 34، 15%)
كل السوق، بالمجل: أخرى 792، رياضة 478، جيوسياسة 236، سياسة وانتخابات 196، كريبتو 160، شركات وأرباح 157، اقتصاد والفيدرالي 71 (أخرى 792 من 2090، 38%)

فين الباقي راح:
- القواعد مش بتحدد السؤال: 0
- مفيش أخبار تنفع: 1
- البحث عن الأخبار فشل: 0
- الخبر متسعّر خلاص: 9
- الفرق بين الشراء والبيع واسع: 1
- مفيش دفتر أوردرات: 0
- دفتر الأوردرات مش مقروء: 0
- مفيش مقال اتقرأ: 0
- الموديل مالوش رأي: 14
- إجابة الموديل مش صالحة: 0
- ثقة الموديل واطية: 0
- مزوّد الموديل مردّش: 1
- مفيش مفتاح موديل متظبط: 0
- سجل البوت نفسه وقفه: 0
- تقدير أعمى من غير سبب بتاريخ: 4
- بعيد عن السوق أكتر من إننا نرشحه: 0
- السبب بيقول السوق اتحل خلاص: 0
- التقدير اتحرك أكتر من 25 نقطة من آخر تشغيل: 0
- العينات التلاتة افرقتوا أكتر من الحد، فالاختيار اتشال: 2
- التقديرين اختلفوا: 0
- الصياغتين مش عدّوا الشرط على نفس الجهة: 2
- القواعد مش مقروءة بثقة: 0
- مفيش سبب إن السوق غلط: 0
- الفحص المضاد كسر الفكرة: 1
- الميزة صغيرة بعد الرسوم: 9
- دفتر الأوردرات مش قادر يملا الستيك: 0
- التنفيذ هيعدّي الحد: 0

الجدول بيعد كل سوق التشغيل حكم عليه. الملف سايب برّه 11 سوق تقديرهم كان جوه 6 نقط من السعر، فعدّ صفوفه مش هيطابق الجدول ده.

إجابات الموديل التشغيل ده جت من المزوّد البديل (gemini-3.5-flash-lite). الأساسي مكانش متاح، فده موديل مختلف عن اللي البرومبتات اتكتبت له.

ملاحظات التشغيل:
- Santiment: متخزن من 2026-12-31 12:45 UTC (21 ساعة قديم)؛ مفيش نداء اتعمل التشغيل ده.
- تقديرات الدفعة: 832 من 837 سوق رجعوا برقم في 34 دفعة (أكبر 25، 364 ثانية وقت موديل، 0 من غير إجابة، 0 معرفش نسأل عليه، 5 من غير رأي).
- الدورة دي جت بعد 82 دقيقة من اللي قبلها، جوّه أرضية الـ720 دقيقة، لأن 10 سوق في السوق كله عدّوا نافذة حل من ساعة الدورة اللي قبلها. الدورة دي سجّلتهم.
- 8 markets had a newest story older than the 6-hour reaction window: the price move came too late to be a reaction to it, so the story was read as old rather than priced and the market went to the deep stage.
- برومبت الدفعة مكانش فيه سعر التشغيل ده: كل سوق مرحلة الأهلية سعّرته اتسعّر أعمى، والسعر اتقارن بالإجابة في الكود بعدها.
- برومبت المرحلة العميقة كان فيه السعر التشغيل ده: المرحلة اللي بتقرر الاختيار شافت السوق شايف إيه، ورقمها اتقارن بالسعر ده في الكود بعدها.

## أقرب حالة التشغيل ده

Millwall FC vs. Wolverhampton Wanderers FC: Both Teams to Score (رياضة) وقفت هنا: الفحص المضاد كسر الفكرة.

## أسواق وصلت للترتيب العالي

9 سوق وصلوا له التشغيل ده. كلهم مكتوبين، حتى اللي مبقوش اختيار، مع البوابة اللي وقفتهم.

| السوق | الجهة | سعر السوق | تقدير البوت | الفرق | الميزة بعد الرسوم | لو كسب | وقفت عند |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Wolverhampton Wanderers FC win on 2027-01-01?](https://polymarket.com/market/elc-mil-wol-2027-01-01-wol) | YES | 47% | 50% | +3 | +1.8 | +113% | الميزة صغيرة بعد الرسوم |
| [Will Liverpool FC win on 2027-01-02?](https://polymarket.com/market/epl-liv-cov-2027-01-02-liv) | YES | 80% | 97% | +17 | +16.2 | +25% | تقدير أعمى من غير سبب بتاريخ |
| [Will Abha Saudi Club win on 2027-01-01?](https://polymarket.com/market/spl-abh-fat-2027-01-01-abh) | NO | 57% | 61% | +4 | +2.5 | +75% | الميزة صغيرة بعد الرسوم |
| [Will Tottenham Hotspur FC win on 2027-01-03?](https://polymarket.com/market/epl-mac-tot-2027-01-03-tot) | YES | 20% | 23% | +3 | +2.1 | +400% | الميزة صغيرة بعد الرسوم |
| [Will Chicago Bears win the 2026 NFC North?](https://polymarket.com/market/will-chicago-bears-win-the-2026-nfc-north) | NO | 30% | 34% | +4 | +2.6 | +233% | الميزة صغيرة بعد الرسوم |
| [Will SS Lazio win on 2027-01-02?](https://polymarket.com/market/sea-fio-laz-2027-01-02-laz) | YES | 50% | 63% | +13 | +11.6 | +100% | تقدير أعمى من غير سبب بتاريخ |
| [Will Carlos Alcaraz win the 2027 Australian Open?](https://polymarket.com/market/will-carlos-alcaraz-win-the-2027-australian-open) | YES | 56% | 66% | +10 | +8.7 | +79% | تقدير أعمى من غير سبب بتاريخ |
| [Millwall FC vs. Wolverhampton Wanderers FC: Both Teams to Score](https://polymarket.com/market/elc-mil-wol-2027-01-01-btts) | YES | 56% | 65% | +9 | +8.2 | +79% | الفحص المضاد كسر الفكرة |
| [Will the price of Bitcoin be between $48,000 and $50,000 on January 2?](https://polymarket.com/market/will-the-price-of-bitcoin-be-between-48000-50000-on-january-2-2027) | YES | 55% | 63% | +8 | +8.0 | +82% | تقدير أعمى من غير سبب بتاريخ |

## النتيجة

مفيش حاجة تستاهل تاخدها النهارده.

## الشركات والقطاعات

(الملخصات اللي تحت مكتوبة بالعربي من الموديل اللي قرا الأخبار، ونفس السطر بالإنجليزي في التقرير الإنجليزي. عناوين الأخبار سايبينها زي ما الصحف نشرتها، مش مترجمة.)

اتفحصت 2027-01-01 09:57 UTC. الجديد من آخر فحص متعلم عليه NEW.

ده مراقب أخبار. بيقول اللي حصل ومعناه للشركة. مش بيتوقع سعر السهم ومش بينفذ أي أوردر.

### عربيات وطاقة

**TSLA** Tesla
- **NEW** [Tesla Cybercabs, Robotaxis Block Streets in Three Cities on New Year’s Eve - eletric-vehicles.com](https://news.google.com/rss/articles/CBMirAFBVV95cUxQSEtaTDF4VDBHZ0ZpRHgyLWRVMTFTQXR1WDBhZGZ0b0E0VDRrNkFwVFdaM0U1NWZsdDdjT29RU0NQMVU4SmtCLTR1R2pQNjdsX1o1dW5faHNpRVh1NGE5OEpzWE1rSTFKUk0tSHVoNU9TbUxLbDY3dE45SmdLZ2k3aE5hbWw4S29PS3BIZUhTVWFVanR2czFZcDk2azNUNnRDRDJTYmQteGhsZnFZ?oc=5) - eletric-vehicles.com (2027-01-01)؛ العنوان بس
- [What Does Tesla (TSLA) Face From The 15 Year China Car Ban? - Yahoo Finance](https://news.google.com/rss/articles/CBMikgFBVV95cUxQUVBCcVhaSlRuNnVPeDVXYnltVGJwZ3I5MENmWVcwWHhpR2twT2FVTUNleW5hZFRzZTJjeDdrWm5RNzRiLUUtdTNWTVZ4Y3dsUlFhT2ROYmlyYlBXSF9KQWd5SGhOYUUtdzQ5bXdxZ1dIS0dpelJLcE1XWDhHWG1BcmFzUXNhRWM0Y3dicXBiRk01UQ?oc=5) - Yahoo Finance (2027-01-01)؛ العنوان بس

### بنوك

**JPM** JPMorgan Chase
- [JPM vs. BAC: Which Banking Giant is Likely to Outperform in 2027? - The Globe and Mail](https://news.google.com/rss/articles/CBMi4gFBVV95cUxQOUtDaGg0U05vNjgtR2V3X25nNWhoOS1QY2lCYVFWbHlnbnZGd2duSUlyNmc4REdtUlBOdEh2alNoZHRHbmtNRzZEZ3o4MEJfa2ZzWmtDMW9rQkFzcllxdzRfa2ZDVlY4U21qNEl3RUpyWlhuazFRTkNTajZacDVCWUNORzUzdk91dU84aVZLRko2ZGFZNE0tLU1yMWF2VDlYdEd4MWNndkNXaXlSdHR1UjMwNDRvb1loVkkzTl9Md19MM1paMElabEw2RTJhc0gzQU9fb2w3MW1TSzBxWmlLVWFB?oc=5) - The Globe and Mail (2027-01-01)؛ العنوان بس
- [JP Morgan Chase & (JPM): JPMorgan notes tied to S&P 500 and Russell 2000, 5-year term - Quantisnow](https://news.google.com/rss/articles/CBMiiwFBVV95cUxNSXFWNzRuX3FwbGxUTXFnRzR1Z280Z1BkU1M1QmlUT1pzUnNxczhpamxjLWJfd1JmZE9LSkZETG1OVzRlR1MzbTZLR3Q3czU4d0dmOGJGVVVNYVRVZGVzNG1yck1xUkIzVXU4LUlxbkhKZW1LZTR6dnZJaEk1SXlRc1R3OFY2V2VmMHBZ?oc=5) - Quantisnow (2026-12-31)؛ العنوان بس

### هاردوير استهلاكي

**AAPL** Apple
- **NEW** [Apple's (NASDAQ: AAPL) Record Memory Stockpile Echoes A 2018 Warning That Wiped Out Half Of Micron's (NASDAQ: MU) Value - Foreign Policy Journal](https://news.google.com/rss/articles/CBMi8gFBVV95cUxOQnRodTV2SHhFQ2lOV0tzTk5PeHlxcXVzajFNOVp4SWlVVWlrbGVJMEVaRlRlYjUwNG9FT1hFeDNSYTBEbkNQOThiX2Z6REh5UmxsYTFkWkNET0p2UHJDZ2RoMFhfVWs0WF9ZY19XMGZ0YldOY1ExNHEyR0pTczB5N1daeGxYbGVJZjRwdWQzb2JiVXNKRl9LaE5CdGoxenUxenFyRkpLWjkyb0NOSUtmRXdwaEcxRE9SQkVOVHJHUXhTcmN6c2ZyekF0R25kWWxNcWRQUkJCOGE4aWwycVNseUFoV2VVUzFaNXJPR1NzXzRrZw?oc=5) - Foreign Policy Journal (2027-01-01)؛ العنوان بس
- **NEW** [Key facts: Apple raised prices for its latest iPhone Pro models by $100. - TradingView](https://news.google.com/rss/articles/CBMiywFBVV95cUxQdVVOMkgzdVhPZ05TemJDMDdIeWcwU19Td3Q5eldtQTNmRlhlZkc1XzdvUkg0S2NMbHQ2MkhYUHlGdktoazJxZHlKY0JaN3NmdW5pTmgxeDNieFBGRDFKX2Nmb1Y2cXFKVDZNaXdrQ2NQeUNqY1Z1MnJhZXRFb05WSEJyOGNPRFp4WF9veks1OV9zQkxQVEdSVmJ1aGhYdmkzY19tQ2RHbktSOUtEdHdpMm45U3BvQ19IclNuVlYzS09PYmhQMmtkX2RRbw?oc=5) - TradingView (2027-01-01)؛ العنوان بس

### طاقة

**XOM** Exxon Mobil
- [Why the Market Dipped But Exxon Mobil Holdings (XOM) Gained Today - Yahoo! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOSTJZR3VGbHQ4ZDZlYXJsLUQyRVpPazZjSG41MEJ4RThIWGFMZ1p1bkxVZXozT0QyTUlNZDRPZXlyWkgwLURtWmtsZkMxeDkxVy1TM3V1VnlZMHY5SkI0bVk2SnNWX0EzMTJOU1JWSWhKRmVtZ0hjOUh3WVZUb2FFampiX0U?oc=5) - Yahoo! Finance Canada (2026-12-31)؛ العنوان بس

### رعاية صحية

**LLY** Eli Lilly
- **NEW** [Eli Lilly Stock Dividend Rises 15%; Abbott’s Rises 6% - JournalArta](https://news.google.com/rss/articles/CBMirwFBVV95cUxPcFVkYUtTcUFzd1ZFam1UY015VGFCbU1XaDRfM1lzNlFDMHF0M2FvMGMtUTBTSHZfX1RTdm4yWUF5WS1URnhiVE5LcVd0VjllRFlFdzNqZTJPMFplV0JBVGNyLVFXY0FtREU2Q0FHWkxWUllrQ3RpY1dUblg1Y09rR0ZXbHRtZlRrUVZiVzJsZ3FzX1psdGQ3R3c3cWg4TmpCMlRHY2lMTDcyeHpHUElR?oc=5) - JournalArta (2027-01-01)؛ العنوان بس
- [Does Eli Lilly (LLY) New Obesity Savings Push Change The Growth Story? - Yahoo Finance](https://news.google.com/rss/articles/CBMikAFBVV95cUxPVjVma0dtM3ZyTHlRaV9zamF0Y29hOTliMklPVTVCVmg0bFZhY1pxdGpVZXVfSGxZbmJ4M2s0VlBRN2pEMURRcFozQlY1TUw0TDFCYTYwV0hsX2V4RXZLdnBCZ0o3SmcwcnZxOFhUQ1BSc1dBeUI1YmtQRE8wTFJaLWpSRGJ3RXJTek1qaVZmNWE?oc=5) - Yahoo Finance (2027-01-01)؛ العنوان بس

### إنترنت وإعلان

**META** Meta
- **NEW** [Judge denies 25 former Meta workers reinstatement in AI layoff discrimination case - Superpower Daily](https://superpowerdaily.com/posts/judge-denies-25-former-meta-workers-reinstatement-in-ai-layoff-discrimination-case) - Superpower Daily (2027-01-01)؛ المقال اتقرا
- **NEW** [Meta to Pay Texas $150M to Close Cambridge Analytica Case - AI Weekly](https://aiweekly.co/alerts/meta-to-pay-texas-150m-to-close-cambridge-analytica-case) - AI Weekly (2027-01-01)؛ المقال اتقرا

### تجزئة وسحابة

**AMZN** Amazon
- **NEW** [Key facts: Amazon gets Dan Niles's 2027 nod; Sethi favors Amazon; Woods sees no breakout - TradingView](https://news.google.com/rss/articles/CBMi4AFBVV95cUxNSDZkcVpaMkh0WmhfQTg0RlhEU1dyV2NsYmZWMmltM3dSTGJVRmRoQm9vS3FOd29jbXhZLTNLNWpDdk5pb2c0b01nSGFNYTJuS3VzY3ctemw3MnRoZGxSZEp5emZpYlkzUWV2LXZGdDZqX1djMXdhMkJQOGpoTHF3ZHhlQVlvTkZwQk1ia0RYbVY4dzhITWczX09TSnE0TjVGNEdTelpyS1VmWVZLRk9MOVFxNkRaVEN2NUVYeE8tbVZ5VllQWXRvcmNkc1dSNVF2Qm1UZVRCcERhSk9Ud1BFVg?oc=5) - TradingView (2027-01-01)؛ العنوان بس
- **NEW** [(AMZN) Amazon Leo Satellite Rollout Falls Behind Schedule - GuruFocus](https://news.google.com/rss/articles/CBMimgFBVV95cUxNdUphS0hMWU5tNlRXRlZtbExqazZIZHZoNV9HcURHM1JiUmFhczZRS2dOLVVidWZoeFN0UGZlQmRnQUFXR0tXQzhUemVHZ3U1bURiQTFaU3ZDckx4YXRkYWRxcUFhTHF6bkZ4LVJmM0ZfMFd0ckNlam9NWUR0U3MzQWFReTc1eEZZRUxRNFRzU2MxY01NOUV5Wm9R?oc=5) - GuruFocus (2027-01-01)؛ العنوان بس

### أشباه الموصلات

**NVDA** Nvidia
- **NEW** [Thursday, December 31, 2026: Nvidia Stock Falls 27% in 2026 as Megaspeed Probe Lingers - Buttondown](https://buttondown.com/pomegra/archive/daily-briefing-2026-12-31/) - Buttondown (2027-01-01)؛ العنوان بس
- **NEW** [How one trader tried to ride out the Nvidia storm - The Business Times](https://news.google.com/rss/articles/CBMimAFBVV95cUxPWnQ1MzFsNEFSZy1iQXMtV3VtMnltY3RkRk9KMEdZd240SG1EOEVLcjBEcDJIdkNvdW9XakFaYUdjdTBHNWVuTGxuR1djUlNNQ0JqdUI3NDRXTW9DMUFUMWk5UDEtYUd2Q2JvbnNpVHJZZXBFb3ZIR3ZEVmN3QzEzMzZTOHFtQUVLWExQclB2cTQ2WmtqaUxiaw?oc=5) - The Business Times (2027-01-01)؛ العنوان بس

### Software

**MSFT** Microsoft
- [Microsoft AI CEO Mustafa Suleyman Shares 15 Predictions For AI In 2027 - NDTV](https://news.google.com/rss/articles/CBMisAFBVV95cUxQZ2ZGVzlyQ0tvMHpmYU1yZmNzZFNvSndJSF80OGpGS2wzdTBFVnVvcUdCenRJOVU0Xzc5ODB4VElMbDd2d1ZvZmJKOTFEeU1JcXFIb3NFTFphUEJyS0VmUlY2MkhocGtkQnFqNFlIOFRmLTdmVE5zelFKSFZCOUVjT3VlR290U3U1d1ZBMVRzLV9QdGZ5R19OQ0ROZWRiTkZ4bFByWFNDa0xjUktLZ2hJdtIBuAFBVV95cUxPX09NdHBCNEVVaW9kVXhweEFra1c5R0t6cXJfbVhJb2I1Rnk4MU1oVWY4SkpkT2J5VHllWWRma3Q0UFppamVGdHpoSk5rZDJVQTh0NlhOaVBsSm9RMGJmSG5STV9TTlpab2tMSHpoSUZGZEw3ek8zN2h6Qkhya1FyYWM4SGVlSUhjTkxFOGVCenB0dllleEhnQktwS19rYXNQeWNKMVZWbklDUm5QQ0dmODl5bThUR2JG?oc=5) - NDTV (2027-01-01)؛ العنوان بس

Company watch: 10 companies, 18 stories, 11 new since the last check, 1 model call.

## التجارب

| النسخة | الافتراضات | صفقات | نسبة الإصابة | Brier | متوسط العائد | «Status» |
| --- | --- | --- | --- | --- | --- | «---» |
| امشي ورا السعر (خط الأساس) | المرشح المفضل بتاع السوق نفسه | 0 | مفيش صفقات | مش متقيّم | مش متقيّم | «baseline» |
| النسخة v1-current: القواعد الحالية | الميزة >= 0.06 | 0 | مفيش صفقات | مش متقيّم | مش متقيّم | «active» |

النسخة بتتقدم بس لو غلبت النشطة على نفس الأسواق المحلولة، بـ 0.01 نقطة Brier على الأقل، وبـ 20 صفقة على الأقل على الناحيتين. والنسخة اللي تخسر بتتقاعد وبتتسمى هنا؛ مفيش حاجة بتتشال في الهدوم.

تكلفة السجل لحد دلوقتي: 2085 نداء موديل و16062 ثانية على 138 تشغيل مقابل 3 اكتشاف - 695.0 نداء و5353.7 ثانية لكل اكتشاف.

## اللي اتشال

اتشالوا بعد احتمال من الموديل: 74. اتحلوا من ساعتها: 4.


- دفتر الأوردرات مش قادر يملا الستيك: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.
- الفحص المضاد كسر الفكرة: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.
- الميزة صغيرة بعد الرسوم: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.
- مفيش سبب إن السوق غلط: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.

دي عينة صغيرة لحد ما تبقى مش صغيرة. موجودة هنا علشان البوابات تتحكم على النتايج مش على شكلها المرتب.

## سجل القياس

كل جهة خدتها المرحلة العميقة وعدّت حد الاختيار، متسجلة مهما كان التشغيل قرر عنها. كده الميزة بتتقاس، ومفيش حاجة هنا اختيار: رسالته والصفحة بيقروا الاختيارات بس. كل قيد محتفظ بالسعر اللي اتاخد عليه وبالربح اللي السعر ده دفع، بنسبة من اللي الجهة كلفته.

31 قيد: 30 مفتوح، 1 محلول. صح 1 من 1 (100%)، Brier 0.0225 مقابل سعر بـ 0.0992، ومفيش ربح متسجل على المحلولين.
- 5 سوق البوت غيّر جهتهم من ساعة ما اتسجلوا. كل واحد لسه قياس واحد: القيد بيتحسب على الجهة اللي هو عليها دلوقتي، والجهة والاحتمال اللي كان عليه محفوظين جنبها.
كل قيد جهة واحدة اتاخدت وبتتحسب لما تحل. مفيش حاجة هنا مركز ومفيش حاجة بتتحط.

بالترتيب: متوسطة 1/1 = 100%

بالمجال: جيوسياسة 1/1 = 100%

## البوابات اللي بتشتغل

الشيل على آخر 48 تشغيل:

- الخبر متسعّر خلاص: 383
- الموديل مالوش رأي: 157
- البحث عن الأخبار فشل (حد استخدام أو شبكة): 99
- مفيش سبب إن السوق غلط: 33
- تقدير أعمى من غير سبب بتاريخ: 22
- الميزة صغيرة بعد الرسوم: 18
- الفحص المضاد كسر الفكرة: 13
- بعيد عن السوق أكتر من إننا نرشحه: 13
- دفتر الأوردرات مش قادر يملا الستيك: 10
- مفيش مقال اتقرأ: 9
- تاريخ السؤال بيخالف تاريخ الحل: 8
- الفرق بين الشراء والبيع واسع: 8
- التلات عينات افرقتوا أكتر من 10 نقطة: 4
- الصياغتين مش عدّوا الشرط على نفس الجهة: 3
- مفيش أخبار: 2
- 115 استبعاد ببوابات النسخة دي ماعندهاش خلاص مش موجودين في الجدول ده: دول تاريخ، مش فلاتر.

اختيارات اتعملت في نفس ال48 تشغيل: 3.

مش بوابات: مزوّد الموديل مردّش 23 مرة. دي تشغيلات معرفتش تسأل الموديل، فمفيش مرشح اتقيّم - ومسيبة برة الأرقام فوق بدل ما تتعد كفلتر.

بوابات لسه ماشتغلتش: إجابة الموديل مش صالحة؛ دفتر الأوردرات مش مقروء؛ التقديرين اختلفوا؛ ثقة الموديل واطية؛ السبب بيقول السوق اتحل خلاص؛ مفيش دفتر أوردرات؛ و7 غيرها

بوابة ماشتغلتش مش معناها بوابة ميتة. ممكن تكون السبب إن اقتراح وحش ماتبعتش، والبوابة الهادية مش بتكلف حاجة. الرقم اللي يستاهل المراقبة مش كام مرة البوابة اشتغلت، لكن الاقتراحات اللي عدّت منها صح ولا لأ.

## المعايرة لحد دلوقتي

سجل بوت اقتراحات بوليماركت
اتولد: 2027-01-01 09:58 UTC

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

سطور لسه بالإنجليزي في التقرير ده: 3. دي متسابة زي ما هي ومتعدّة، ومش بتتشال من غير ما تتقال.
