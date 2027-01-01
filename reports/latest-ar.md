# اقتراحات بوليماركت

آخر تحديث: 2027-01-01 15:51 UTC

ورق بس. مفيش أي أوردر اتنفذ.

**مفيش حاجة تستاهل تاخدها في التشغيل ده.** دي الحالة العادية، والأرقام تحت بتقول كل حاجة وقفت فين.
- تسعير حسابي غلط: مفيش، بعد فحص 23 زوج من ناحيتين و80 مجموعة متعددة النتائج.
- الأسواق: 2,069 سوق مفتوح في القايمة، 78 عدّوا الفلاتر الصعبة (30 حدث مختلف بعد ضم 48 سوق مكرر لنفس الحدث)، 23 وصلوا للتحليل الكامل.
- الشركات: 10 شركة متابعة، 15 خبر، من غير تغيير من آخر فحص.
- أقرب حالة: US x Cuba effective ceasefire continues through January 15, 2027? (وقفت لأن الميزة كانت صغيرة بعد الرسوم).

## تكلفة تأخير تشغيل واحد

البوت بيقرر على سعر ومش قادر ينفذ غير على سعر تاني: الوسيط في السجل 58.5 دقيقة على آخر 23 فترة، بس الحد الأدنى بينطّي أي تشغيل مجدول جوه 720 دقيقة من اللي قبله، والتشغيل لسه بيحصل جواه لما سوق يعدّي نافذة حل، فالتأخير متسعر على 60 دقيقة. على 12 سوق بص عليهم، و3,324 نافذة ساعة في مسارات سعرهم، سعر YES اتحرك وسيط 0.0 نقطة في ساعة، ووصل على الأقل لـ6 نقطة اللي محتاجها كحد أدنى للميزة في 33 من 3,324 (1.0%).

الانحراف ده مش خسارة - بيجي في الاتجاهين - بس ده الغلط اللي بيدفعه أي إعادة تشغيل لما تملا التشغيل متأخر بدل سعر القرار، وهو حجم الغلطة لما الميزة تبقى رفيعة. ولما المسار ما يوصلش لبعيد كده، التنفيذ بيبقى على سعر القرار والصفقة بتتحسب مش قابلة للقياس.

- مسارات أسعار متخزنة: 12 (متطلوبة بنطاق 1 يوم كل 300 ثانية، ومضموعة تشغيل ورا تشغيل فكل واحد بيرجع لأول جلب للسوق ده: من 23.9 لـ 72.9 ساعة هنا، ومتسابة على 300 ثانية زي ما اتجابت)
- مسارات اتجابت التشغيل ده: 12
- Price paths with a hole in them: 1 of 12 (largest 18.3h) - a stop could have fired inside one

الاختبار الرجعي مش بيخلي نسبة الإصابة تزيد. بيقدر يقول أي قاعدة كانت هتعمل أحسن على البيانات اللي في السجل، وممكن يتحاكى على البيانات دي نفسها.

## تسعير حسابي غلط

دي مش محتاجة رأي في المستقبل. لو مجموعة نتايج لازم تدفع $1 بالظبط اشتريت بأقل من $1 بعد الرسوم، المكسب حسابي. ولسه ورق بس: مفيش حاجة بتتشرى هنا.

مفيش ولا واحد في الدورة دي. اتفحص 23 زوج من الجهتين و80 مجموعة متعددة النتائج، واتسعّر 0 منهم على الأسعار الحقيقية.

## التشغيل ده
- بدأ: 2027-01-01 15:42 UTC
- التشغيل اللي قبله خلص: 2027-01-01 14:58 UTC (قبل ده بـ 44 دقيقة)
- تليجرام: اتبعت.
- أسواق مفتوحة في القايمة: 2069
- أسواق عدّت الفلاتر الصعبة: 78
- صحة فيد الأسواق: تمام (2069 من 2069 سوق مظبوط)
- أسواق مكررة لنفس الحدث: 48
- أسواق اتاختارت للتحليل العميق: 34
- أسواق وصلت للتحليل العميق: 23
- نوافذ الحل: 4 سوق فاضل لهم أقل من 48 ساعة للحل؛ 3 منهم وصلوا التحليل العميق (4 اتضافوا للمخزون عشان يوصلوا)
- نداءات موديل اتصرفت: 86 (الحد 890)
- أسواق حللتها المرحلة العميقة: 22 (الحد 110)
- خبر بتاريخ مقابل سبب بتاريخ: 17 سطر في المرحلة العميقة كان ليهم خبر بتاريخ، و2 منهم ذكروا حدث بتاريخ؛ و6 مكانش ليهم خبر، و0 منهم ذكروا حدث بتاريخ برضه.
- اختيارات اتاخدت: 0
- مسار القياس: 17 جهة اتسعّرت، 17 جوه نطاق 15-85، 8 عند فرق 6 نقطة، 8 عند ميزة 6 نقطة، 3 اتسجلوا
- البعد عن السعر: مرحلة الدفعة 17.8 نقطة في المتوسط على 17 سوق، والمرحلة العميقة 9.8 على 17 من 22 وصلوا للتحليل العميق
- مكان التقدير الأعمى، بالمجل (مرحلة الدفعة، محفوظ على التشغيلات): رياضة 71 سوق، 12.4 نقطة في المتوسط؛ جيوسياسة 19 سوق، 21.3 نقطة في المتوسط؛ أخرى 19 سوق، 16.3 نقطة في المتوسط؛ كريبتو 13 سوق، 24.3 نقطة في المتوسط؛ شركات وأرباح 3 سوق، 14.9 نقطة في المتوسط
- ثبات التقدير من آخر تشغيل: الدفعة 646 سوق، الوسيط 5.0 نقطة (الأسوأ 73.9)؛ العميق 8 سوق، الوسيط 1.0 نقطة (الأسوأ 58.8)
- بعد التحليل العميق عن السعر: الوسيط 10.7 نقطة على 17 سوق السعر كان في البرومبت بتاعهم؛ بعد تدقيق الأدلة 5.9 نقطة، و12% منهم أبعد من 25 نقطة. مقاس على fallback-4 مش الأساسي: الأساسي رفض الدورة دي، فالرقم ده مش قابل للمقارنة برقم مقاس عليه.
المراجعة قرّبت التقدير من السعر أوي أكتر من أول رقم طلعه الموديل نفسه: بالأدلة دي المرحلة العميقة بتصادق على السوق مش بتختلف معاه، ومرحلة بتصادق على السعر مش هتقدر تغلبه.
- انحياز التقدير، مرحلة الدفعة: 713 صف، متوسط البعد 20.7 نقطة قبل التصحيح و18.0 بعده، و81% عدّوا حد 6 نقطة قبل و84% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.139 + 0.564 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- انحياز التقدير، المرحلة العميقة: 201 صف، متوسط البعد 14.4 نقطة قبل التصحيح و13.1 بعده، و61% عدّوا حد 6 نقطة قبل و74% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.063 + 0.745 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- ملفات مرفقة: markets-en.csv, markets-ar.csv

## عينة المعايرة

- قاعدة العينة: كل سوق المرحلة العميقة جاوبت عليه وكان ليه سعر، وزوّد عليها لحد 100 سوق متسعّر في الدفعة الأقرب للحل، سطر واحد لكل سوق في كل دورة. العينة بطبيعتها متحيّزة لأسواق بتحل قريب، فالرقام دي بتوصف الأسواق القريبة أكتر من الفيد كله.
- متخزن دلوقتي: 716 صف على 79 سوق مستنيين الحل؛ 0 صف انتهت صلاحيتهم من غير تقييم من بداية السجل (أقدم من 7 يوم).
- اتقيّموا: 2 سوق، 3 صف.
- قليلين إننا نقرأهم: 2 سوق اتقيّم، ومحتاجين 30 قبل ما الرقم يقول أي حاجة.
- بصمة برومبت المرحلة العميقة: 25b3ee7b59fc
- مزوّد الموديل: fallback-4 (gemini-3.5-flash-lite)، لأن الأساسي رفض
- مفاتيح الموديل النهارده: fallback 270/450، fallback-2 269/450، fallback-3 270/450، fallback-4 268/450، fallback-5 263/450

الأسواق اللي عدّت الفلاتر، بالمجل: جيوسياسة 9، رياضة 9، كريبتو 7، أخرى 5 (أخرى 5 من 30، 17%)
كل السوق، بالمجل: أخرى 705، رياضة 616، جيوسياسة 220، كريبتو 180، سياسة وانتخابات 173، شركات وأرباح 117، اقتصاد والفيدرالي 58 (أخرى 705 من 2069، 34%)

فين الباقي راح:
- القواعد مش بتحدد السؤال: 0
- مفيش أخبار تنفع: 2
- البحث عن الأخبار فشل: 0
- الخبر متسعّر خلاص: 9
- الفرق بين الشراء والبيع واسع: 0
- مفيش دفتر أوردرات: 0
- دفتر الأوردرات مش مقروء: 0
- مفيش مقال اتقرأ: 1
- الموديل مالوش رأي: 5
- إجابة الموديل مش صالحة: 0
- ثقة الموديل واطية: 0
- مزوّد الموديل مردّش: 0
- مفيش مفتاح موديل متظبط: 0
- سجل البوت نفسه وقفه: 0
- تقدير أعمى من غير سبب بتاريخ: 2
- بعيد عن السوق أكتر من إننا نرشحه: 0
- السبب بيقول السوق اتحل خلاص: 0
- التقدير اتحرك أكتر من 25 نقطة من آخر تشغيل: 0
- التقديرين اختلفوا: 0
- الصياغتين مش عدّوا الشرط على نفس الجهة: 6
- القواعد مش مقروءة بثقة: 0
- مفيش سبب إن السوق غلط: 0
- الفحص المضاد كسر الفكرة: 0
- الميزة صغيرة بعد الرسوم: 9
- دفتر الأوردرات مش قادر يملا الستيك: 0
- التنفيذ هيعدّي الحد: 0

49 من الأسواق دي عدّت الفلاتر ومش دخلت الترتيب الدورة دي: البولة هي أعلى الترتيب، فالسطور اللي فوق مش بتوصل لعدد الفلاتر.

الجدول بيعد كل سوق التشغيل حكم عليه. الملف سايب برّه 7 سوق تقديرهم كان جوه 6 نقط من السعر، فعدّ صفوفه مش هيطابق الجدول ده.

إجابات الموديل التشغيل ده جت من المزوّد البديل (gemini-3.5-flash-lite). الأساسي مكانش متاح، فده موديل مختلف عن اللي البرومبتات اتكتبت له.

ملاحظات التشغيل:
- سانتيمنت: محفوظ من 2027-01-01 13:51 UTC (عمره 2 ساعة)؛ مفيش نداء اتعمل في التشغيل ده.
- تقديرات الدفعة: 715 من 723 سوق رجعوا برقم في 29 دفعة (أكبر 25، 241 ثانية وقت موديل، 0 من غير إجابة، 0 معرفش نسأل عليه، 8 من غير رأي).
- الدورة دي جت بعد 44 دقيقة من اللي قبلها، جوّه أرضية الـ720 دقيقة، لأن 4 سوق في السوق كله عدّوا نافذة حل من ساعة الدورة اللي قبلها. الدورة دي سجّلتهم.
- 10 سوق أحدث خبر عندهم كان أقدم من نافذة التفاعل (6 ساعة): حركة السعر جت متأخرة عن إنها تكون رد فعل عليه، فالخبر اتقري كقديم مش متسعّر، والسوق راح للتحليل العميق.
- برومبت الدفعة مكانش فيه سعر التشغيل ده: كل سوق مرحلة الأهلية سعّرته اتسعّر أعمى، والسعر اتقارن بالإجابة في الكود بعدها.
- برومبت المرحلة العميقة كان فيه السعر التشغيل ده: المرحلة اللي بتقرر الاختيار شافت السوق شايف إيه، ورقمها اتقارن بالسعر ده في الكود بعدها.

## أقرب حالة التشغيل ده

US x Cuba effective ceasefire continues through January 15, 2027? (جيوسياسة) وقفت هنا: الميزة صغيرة بعد الرسوم.

## أسواق وصلت للترتيب العالي

5 سوق وصلوا له التشغيل ده. كلهم مكتوبين، حتى اللي مبقوش اختيار، مع البوابة اللي وقفتهم.

| السوق | الجهة | سعر السوق | تقدير البوت | الفرق | الميزة بعد الرسوم | لو كسب | وقفت عند |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [US x Cuba effective ceasefire continues through January 15, 2027?](https://polymarket.com/market/us-x-cuba-effective-ceasefire-continues-through-january-15-2027) | YES | 74% | 77% | +3 | +2.7 | +35% | الميزة صغيرة بعد الرسوم |
| [Will AFC Bournemouth win on 2027-01-02?](https://polymarket.com/market/epl-bou-ast-2027-01-02-bou) | YES | 44% | 44% | +0 | -1.7 | +127% | الميزة صغيرة بعد الرسوم |
| [Will Brentford FC win on 2027-01-02?](https://polymarket.com/market/epl-bre-cry-2027-01-02-bre) | YES | 61% | 66% | +5 | +4.2 | +64% | الميزة صغيرة بعد الرسوم |
| [Will Chicago Bears win the 2026 NFC North?](https://polymarket.com/market/will-chicago-bears-win-the-2026-nfc-north) | NO | 30% | 37% | +7 | +6.4 | +233% | الصياغتين مش عدّوا الشرط على نفس الجهة |
| [Will San Francisco 49ers win the 2027 NFL NFC Championship?](https://polymarket.com/market/will-san-francisco-49ers-win-the-2027-nfl-nfc-championship-832) | YES | 45% | 46% | +1 | -1.1 | +122% | الميزة صغيرة بعد الرسوم |

## النتيجة

مفيش حاجة تستاهل تاخدها النهارده.

## الشركات والقطاعات

(الملخصات اللي تحت مكتوبة بالعربي من الموديل اللي قرا الأخبار، ونفس السطر بالإنجليزي في التقرير الإنجليزي. عناوين الأخبار سايبينها زي ما الصحف نشرتها، مش مترجمة.)

(من غير تغيير من 2027-01-01 13:00 UTC، 3 ساعة فاتوا؛ المتابعة بتتحدث كام مرة في اليوم، مش كل تشغيل. علامات NEW تحت من الفحص ده.)

اتفحصت 2027-01-01 13:00 UTC. الجديد من آخر فحص متعلم عليه NEW.

ده مراقب أخبار. بيقول اللي حصل ومعناه للشركة. مش بيتوقع سعر السهم ومش بينفذ أي أوردر.

### عربيات وطاقة

**TSLA** Tesla
- **NEW** [Tesla (TSLA) is reportedly canceling Cybertruck orders, pauses the production line, hikes Cyberbeast price by $5K - Tesla Oracle](https://news.google.com/rss/articles/CBMi4gFBVV95cUxOaXhSLS1iRHdaOGxiVHY4YzdpVzR0dGJGZTlGREpFa2dUbTZycVdHNzNKMEVmWmFoTXU3RjR1OG5XdW9YRVd2aDNGSkVWV2Rzdi1sOVRwWThubmVoeHdob000b0VVbmZWeEFRTVpTaUFtUHo5dzB5M3d0NUpsYjM4OVBZN21ESUVlQmxKSEFLQWR2WG8tMXpaMDEyMnl0UFFodzBvemlTTzEzdHlVT1pCcTU5OWdLYXE3Z2hDSUlzYUEzQnVMZU5kMzVZUVpHQWxENzRyTjdkaTllb20xQUpfTFln?oc=5) - Tesla Oracle (2027-01-01)؛ العنوان بس
- **NEW** [Is a $29,990 Cybercab a Better Investment Than $29,990 of Tesla Stock? - WEEX](https://news.google.com/rss/articles/CBMiwAFBVV95cUxNemJORTRwbHQ1MnR6ZFRPWVROczlWWUtUMVhmRy1DRWJmQ3E5YmFnWXJvQVVGa19FQ3hwYk9Sd2hXSWJKWXQ2S19JU2ZEUzBuV24xQWNVR2VlcV96a3lWTU1mbl8xREQ5ZnRpWWpJbWhZTVh0cjB0OVRnSG5CdjNfX2dLSl9HSktvOURxMWdBamhlc09xZWFrWERIT3ZXa2FHdF84MjlRbVJacUxCOE9EMnJjLUVrNFFFVnB5aXRVVl8?oc=5) - WEEX (2027-01-01)؛ العنوان بس

### بنوك

**JPM** JPMorgan Chase
- **NEW** [ETFs Are Net Sellers of JPMorgan Chase (JPM) on Dec. 30 - GuruFocus](https://news.google.com/rss/articles/CBMilgFBVV95cUxONE55QkxlWnBDaVVrSE5SYkhGcEZKdUhqaXhtTldTbTVrdHlNeFRRZDRJTEYwc0lFXzl1UTRreURidGxKNDY1Z09VcHFXYnNBYnFXUFVHcWVnUHRWTlBfZ003Ry12VGRNdWZRN2VhTFpFc3lpa3pYTmF2emFpVmFmVDZqY3loTEhONGxiVjYxVVh3dWpCb1E?oc=5) - GuruFocus (2027-01-01)؛ العنوان بس
- [JPM vs. BAC: Which Banking Giant is Likely to Outperform in 2027? - The Globe and Mail](https://news.google.com/rss/articles/CBMi4gFBVV95cUxQOUtDaGg0U05vNjgtR2V3X25nNWhoOS1QY2lCYVFWbHlnbnZGd2duSUlyNmc4REdtUlBOdEh2alNoZHRHbmtNRzZEZ3o4MEJfa2ZzWmtDMW9rQkFzcllxdzRfa2ZDVlY4U21qNEl3RUpyWlhuazFRTkNTajZacDVCWUNORzUzdk91dU84aVZLRko2ZGFZNE0tLU1yMWF2VDlYdEd4MWNndkNXaXlSdHR1UjMwNDRvb1loVkkzTl9Md19MM1paMElabEw2RTJhc0gzQU9fb2w3MW1TSzBxWmlLVWFB?oc=5) - The Globe and Mail (2027-01-01)؛ العنوان بس

### هاردوير استهلاكي

**AAPL** Apple
- **NEW** [Meet the Unstoppable Vanguard ETF With 44.8% of Its Portfolio Parked in Apple, Nvidia, and Microsoft - WEEX](https://www.weex.com/news/detail/meet-the-unstoppable-vanguard-etf-with-448-of-its-portfolio-parked-in-apple-nvidia-and-microsoft-gjrikk5m2wio1gjn7tgac3ym) - WEEX (2027-01-01)؛ المقال اتقرا

### طاقة

**XOM** Exxon Mobil
- **NEW** [ETFs Are Net Sellers of Exxon Mobil (XOM) on Dec. 30 - GuruFocus](https://news.google.com/rss/articles/CBMikgFBVV95cUxOcmJLeXJJZ3ZLSVB4Mk9FamdubzlDUUs5d1FWc09yRktuUnAxdkpTU0hsLVdCdkdUYkhEQUtfZEJWOW54RkNkUlpsV2NFUUJicUcxaG5xYU5jdUVXQUozajdfWUl3T3ROTFJubGVJenppUFktM1RLLWw1SV8tanBjd1ctRGtGQ1p6ejY4RjNKS2llUQ?oc=5) - GuruFocus (2027-01-01)؛ العنوان بس
- [Why the Market Dipped But Exxon Mobil Holdings (XOM) Gained Today - Yahoo! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOSTJZR3VGbHQ4ZDZlYXJsLUQyRVpPazZjSG41MEJ4RThIWGFMZ1p1bkxVZXozT0QyTUlNZDRPZXlyWkgwLURtWmtsZkMxeDkxVy1TM3V1VnlZMHY5SkI0bVk2SnNWX0EzMTJOU1JWSWhKRmVtZ0hjOUh3WVZUb2FFampiX0U?oc=5) - Yahoo! Finance Canada (2026-12-31)؛ العنوان بس

### رعاية صحية

**LLY** Eli Lilly
- **NEW** [Eli Lilly shares fell 3.65% in a month, while M... - Pluang](https://pluang.com/en/news-feed/analis-prediksi-kenaikan-saham-eli-lilly-33-persen) - Pluang (2027-01-01)؛ العنوان بس
- **NEW** [Eli Lilly Dropped by 5% Over a Month: This Analyst Says 33% Gains Are Coming Despite Broader Patient and Payer Access - 24/7 Wall St.](https://news.google.com/rss/articles/CBMi7wFBVV95cUxNR1J0d3A1TmNCemQxY1Q4S1FsU3lNS2xmM3N1UFhZZnpJRTkwdnlPeXhmZFpOb29ZNHQ0QWx2Y0R2angxcVRxa3J3OFZyTGlJci1PaVJURjBKYi01UFZURFRDYXRTMXA1eU5rZXVvSndLWjFjTEJwLVpNU0E2SS1RdnpnVk5pOVZ2eHYwemFhQ3pTVWliRGRkQTFIZVhndXdZMGs2cnprVjV0OXZzUUFGVWphNGUwc1hnbXp0d2ZOd0gwZzJBcDBMWEZMNEhnSTNwbDdqdVcwX2FJZDI0aGZDM1AtYjBpc2RmRTlsZ0RGTQ?oc=5) - 24/7 Wall St. (2027-01-01)؛ العنوان بس

### إنترنت وإعلان

**GOOGL** Alphabet
- **NEW** [Alphabet Could Make as Many AI Chips as Nvidia Next Year. Here's What That Could Mean for Nvidia Stock in 2027. - The Globe and Mail](https://www.theglobeandmail.com/investing/markets/stocks/GOOGL/pressreleases/9504313/alphabet-could-make-as-many-ai-chips-as-nvidia-next-year-heres-what-that-could-mean-for-nvidia-stock-in-2027/) - The Globe and Mail (2027-01-01)؛ العنوان بس

**META** Meta
- **NEW** [Meta agrees to pay Texas $150 million over Cambridge Analytica scandal - Israel National News](https://news.google.com/rss/articles/CBMiWkFVX3lxTE5pbktXYWc1QmJpUTdQbUhRZEtOa1BPRFhtMExvOVdZYVhJRDJianNscHdmWE40T2dHT05yREh2WTc3OEhNamZBek9hT2gwX1JmU250MGRpUlo3Zw?oc=5) - Israel National News (2027-01-01)؛ العنوان بس
- **NEW** [Walmart embraced Meta’s Muse. Amazon blocked it but let in Instinct, an AI agent that recommends products - Fortune](https://news.google.com/rss/articles/CBMie0FVX3lxTFB3Y28wVTJFVzV0SlNVOHlyMFdhSDFXMDdUQnNsTGJ2cjlGN01saG52YVBUVjZ1SUwwNmtpdlA1dDhWWENuemlJYVR2Tm1DeDM1UTctTDhGZm5SLUxJTHptVlRUeXRJd29ZNktFUi1NQ3JRUDhVbVFKaTY5QQ?oc=5) - Fortune (2027-01-01)؛ العنوان بس

### تجزئة وسحابة

**AMZN** Amazon
- **NEW** [Amazon, Meta and Google Keep Ohio’s Full Tax Break Into the 2050s - AOL.com](https://www.aol.com/articles/amazon-meta-google-keep-ohio-124742000.html) - AOL.com (2027-01-01)؛ المقال اتقرا

### أشباه الموصلات

**NVDA** Nvidia
- **NEW** [NVIDIA Has Lost Nearly 26% This Year. Anyone Investing in the Stock Should Circle Jan. 15 - AOL.com](https://news.google.com/rss/articles/CBMifEFVX3lxTE84c2U5TUdEcTQ4SlBaMXY4SlRXYXdJZG55WldLVWFVN2FtT0hXbVlvNVFILUJBaF9BaXRNZC1BZ2luWVlEb3BoMHVxWVdwLXFQX3d5YkxwX1d1MEJhczdEMFBfaUlvSS00aExKSGRPNXBRTHB0QVlTMzhobVQ?oc=5) - AOL.com (2027-01-01)؛ العنوان بس
- **NEW** [Nvidia Stock (NVDA): 2024’s Price, 3.7 Times Profit a Share - FourWeekMBA](https://news.google.com/rss/articles/CBMifkFVX3lxTFBVS0J3dnNCS2hWZHhGOG1OZWlUWDJLRWFRZDVrYVdqX2swNWVnbm83WlZZaGI0VU5lZXJqNjNlcVlIZHMwQk1SMUlQaWlQN3JwcnpBT0hySlBXR0tRVnlwX2otT0ZtdjlmYjZrWHVzUjRUUjFpeTcwb3RHaVdrZw?oc=5) - FourWeekMBA (2027-01-01)؛ العنوان بس

متابعة الشركات: 10 شركة، 15 خبر، متخزنة من آخر فحص، 0 نداء موديل.

## التجارب

| النسخة | الافتراضات | صفقات | نسبة الإصابة | Brier | متوسط العائد | «Status» |
| --- | --- | --- | --- | --- | --- | «---» |
| امشي ورا السعر (خط الأساس) | المرشح المفضل بتاع السوق نفسه | 5 | 40.0% | 0.2919 | -35.0% | «baseline» |
| النسخة v1-current: القواعد الحالية | الميزة >= 0.06 | 0 | مفيش صفقات | مش متقيّم | مش متقيّم | «active» |

النسخة بتتقدم بس لو غلبت النشطة على نفس الأسواق المحلولة، بـ 0.01 نقطة Brier على الأقل، وبـ 20 صفقة على الأقل على الناحيتين. والنسخة اللي تخسر بتتقاعد وبتتسمى هنا؛ مفيش حاجة بتتشال في الهدوم.

تكلفة السجل لحد دلوقتي: 2830 نداء موديل و20532 ثانية على 144 تشغيل مقابل 3 اكتشاف - 943.3 نداء و6844.0 ثانية لكل اكتشاف.

## اللي اتشال

اتشالوا بعد احتمال من الموديل: 120. اتحلوا من ساعتها: 8.

Over 5 resolved drops that had a market price to compare against: model Brier 0.3415, market Brier 0.2919. The model was closer than the price in 0 of them.

3 other resolved drops had no market price recorded, so they are counted as a drop but not as a comparison.

The dropped candidates were not better than the market price, so on this evidence the gates were not throwing away an edge.

- Edge too small after fees: 5 resolved drops, model closer than the price in 0 of 4.
- Adversary defeated the thesis: 2 resolved drops, model closer than the price in 0 of 1.
- مفيش سبب إن السوق غلط: 1 اختيار اتشال واتحل، مفيش سعر سوق متسجل، فمفيش مقارنة.

دي عينة صغيرة لحد ما تبقى مش صغيرة. موجودة هنا علشان البوابات تتحكم على النتايج مش على شكلها المرتب.

## سجل القياس

كل جهة خدتها المرحلة العميقة وعدّت حد الاختيار، متسجلة مهما كان التشغيل قرر عنها. كده الميزة بتتقاس، ومفيش حاجة هنا اختيار: رسالته والصفحة بيقروا الاختيارات بس. كل قيد محتفظ بالسعر اللي اتاخد عليه وبالربح اللي السعر ده دفع، بنسبة من اللي الجهة كلفته.

49 قيد: 48 مفتوح، 1 محلول. صح 1 من 1 (100%)، Brier 0.0225 مقابل سعر بـ 0.0992، ومفيش ربح متسجل على المحلولين.
- 10 سوق البوت غيّر جهتهم من ساعة ما اتسجلوا. كل واحد لسه قياس واحد: القيد بيتحسب على الجهة اللي هو عليها دلوقتي، والجهة والاحتمال اللي كان عليه محفوظين جنبها.
كل قيد جهة واحدة اتاخدت وبتتحسب لما تحل. مفيش حاجة هنا مركز ومفيش حاجة بتتحط.

بالترتيب: متوسطة 1/1 = 100%

بالمجال: جيوسياسة 1/1 = 100%

## البوابات اللي بتشتغل

الشيل على آخر 48 تشغيل:

- الخبر متسعّر خلاص: 455
- الموديل مالوش رأي: 239
- البحث عن الأخبار فشل (حد استخدام أو شبكة): 99
- الميزة صغيرة بعد الرسوم: 67
- مفيش سبب إن السوق غلط: 39
- تقدير أعمى من غير سبب بتاريخ: 33
- الصياغتين مش عدّوا الشرط على نفس الجهة: 29
- التلات عينات افرقتوا أكتر من 10 نقطة: 22
- الفحص المضاد كسر الفكرة: 18
- مفيش مقال اتقرأ: 15
- مفيش أخبار: 14
- بعيد عن السوق أكتر من إننا نرشحه: 14
- دفتر الأوردرات مش قادر يملا الستيك: 10
- تاريخ السؤال بيخالف تاريخ الحل: 8
- الفرق بين الشراء والبيع واسع: 8
- 115 استبعاد ببوابات النسخة دي ماعندهاش خلاص مش موجودين في الجدول ده: دول تاريخ، مش فلاتر.

اختيارات اتعملت في نفس ال48 تشغيل: 3.

مش بوابات: مزوّد الموديل مردّش 29 مرة. دي تشغيلات معرفتش تسأل الموديل، فمفيش مرشح اتقيّم - ومسيبة برة الأرقام فوق بدل ما تتعد كفلتر.

بوابات لسه ماشتغلتش: إجابة الموديل مش صالحة؛ دفتر الأوردرات مش مقروء؛ التقديرين اختلفوا؛ ثقة الموديل واطية؛ السبب بيقول السوق اتحل خلاص؛ مفيش دفتر أوردرات؛ و7 غيرها

بوابة ماشتغلتش مش معناها بوابة ميتة. ممكن تكون السبب إن اقتراح وحش ماتبعتش، والبوابة الهادية مش بتكلف حاجة. الرقم اللي يستاهل المراقبة مش كام مرة البوابة اشتغلت، لكن الاقتراحات اللي عدّت منها صح ولا لأ.

## المعايرة لحد دلوقتي

سجل بوت اقتراحات بوليماركت
اتولد: 2027-01-01 15:51 UTC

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

سطور لسه بالإنجليزي في التقرير ده: 6. دي متسابة زي ما هي ومتعدّة، ومش بتتشال من غير ما تتقال.
