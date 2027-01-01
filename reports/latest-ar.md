# اقتراحات بوليماركت

آخر تحديث: 2027-01-01 17:52 UTC

ورق بس. مفيش أي أوردر اتنفذ.

**مفيش حاجة تستاهل تاخدها في التشغيل ده.** دي الحالة العادية، والأرقام تحت بتقول كل حاجة وقفت فين.
- تسعير حسابي غلط: مفيش، بعد فحص 68 زوج من ناحيتين و72 مجموعة متعددة النتائج.
- الأسواق: 2,089 سوق مفتوح في القايمة، 223 عدّوا الفلاتر الصعبة (118 حدث مختلف بعد ضم 105 سوق مكرر لنفس الحدث)، 68 وصلوا للتحليل الكامل.
- الشركات: 10 شركة متابعة، 17 خبر، من غير تغيير من آخر فحص.
- أقرب حالة: Will Chicago Bears win the 2026 NFC North? (وقفت لأن الفحص المضاد كسر الفكرة).

## تكلفة تأخير تشغيل واحد

البوت بيقرر على سعر ومش قادر ينفذ غير على سعر تاني: الوسيط في السجل 58.1 دقيقة على آخر 23 فترة، بس الحد الأدنى بينطّي أي تشغيل مجدول جوه 720 دقيقة من اللي قبله، والتشغيل لسه بيحصل جواه لما سوق يعدّي نافذة حل، فالتأخير متسعر على 60 دقيقة. على 12 سوق بص عليهم، و3,336 نافذة ساعة في مسارات سعرهم، سعر YES اتحرك وسيط 0.0 نقطة في ساعة، ووصل على الأقل لـ6 نقطة اللي محتاجها كحد أدنى للميزة في 0 من 3,336 (0.0%).

الانحراف ده مش خسارة - بيجي في الاتجاهين - بس ده الغلط اللي بيدفعه أي إعادة تشغيل لما تملا التشغيل متأخر بدل سعر القرار، وهو حجم الغلطة لما الميزة تبقى رفيعة. ولما المسار ما يوصلش لبعيد كده، التنفيذ بيبقى على سعر القرار والصفقة بتتحسب مش قابلة للقياس.

- مسارات أسعار متخزنة: 12 (متطلوبة بنطاق 1 يوم كل 300 ثانية، ومضموعة تشغيل ورا تشغيل فكل واحد بيرجع لأول جلب للسوق ده: من 24.0 لـ 74.7 ساعة هنا، 1 من 12 اتقلّوا لنقطة كل 600 ثانية، والباقي متساب على 300 ثانية زي ما اتجابوا)
- مسارات اتجابت التشغيل ده: 12
- مسارات سعر فيها خرم: 1 من 12 (أكبرهم 18.3 ساعة) - وقفة كان ممكن تحصل جواهم

الاختبار الرجعي مش بيخلي نسبة الإصابة تزيد. بيقدر يقول أي قاعدة كانت هتعمل أحسن على البيانات اللي في السجل، وممكن يتحاكى على البيانات دي نفسها.

## تسعير حسابي غلط

دي مش محتاجة رأي في المستقبل. لو مجموعة نتايج لازم تدفع $1 بالظبط اشتريت بأقل من $1 بعد الرسوم، المكسب حسابي. ولسه ورق بس: مفيش حاجة بتتشرى هنا.

مفيش ولا واحد في الدورة دي. اتفحص 68 زوج من الجهتين و72 مجموعة متعددة النتائج، واتسعّر 0 منهم على الأسعار الحقيقية.

## التشغيل ده
- بدأ: 2027-01-01 17:32 UTC
- التشغيل اللي قبله خلص: 2027-01-01 17:02 UTC (قبل ده بـ 30 دقيقة)
- تليجرام: اتبعت.
- أسواق مفتوحة في القايمة: 2089
- أسواق عدّت الفلاتر الصعبة: 223
- صحة فيد الأسواق: تمام (2089 من 2089 سوق مظبوط)
- أسواق مكررة لنفس الحدث: 105
- أسواق اتاختارت للتحليل العميق: 131
- أسواق وصلت للتحليل العميق: 68
- نوافذ الحل: 27 سوق فاضل لهم أقل من 48 ساعة للحل؛ 11 منهم وصلوا التحليل العميق (21 اتضافوا للمخزون عشان يوصلوا)
- نداءات موديل اتصرفت: 176 (الحد 890)
- أسواق حللتها المرحلة العميقة: 65 (الحد 110)
- خبر بتاريخ مقابل سبب بتاريخ: 65 سطر في المرحلة العميقة كان ليهم خبر بتاريخ، و9 منهم ذكروا حدث بتاريخ؛ و0 مكانش ليهم خبر، و0 منهم ذكروا حدث بتاريخ برضه.
- اختيارات اتاخدت: 0
- مسار القياس: 27 جهة اتسعّرت، 27 جوه نطاق 15-85، 9 عند فرق 6 نقطة، 9 عند ميزة 6 نقطة، 5 اتسجلوا
- البعد عن السعر: مرحلة الدفعة 24.5 نقطة في المتوسط على 30 سوق، والمرحلة العميقة 7.1 على 30 من 65 وصلوا للتحليل العميق
- مكان التقدير الأعمى، بالمجل (مرحلة الدفعة، محفوظ على التشغيلات): رياضة 89 سوق، 13.7 نقطة في المتوسط؛ أخرى 45 سوق، 17.9 نقطة في المتوسط؛ جيوسياسة 28 سوق، 20.0 نقطة في المتوسط؛ كريبتو 15 سوق، 28.6 نقطة في المتوسط؛ شركات وأرباح 10 سوق، 17.6 نقطة في المتوسط؛ سياسة وانتخابات 9 سوق، 18.1 نقطة في المتوسط؛ اقتصاد والفيدرالي 3 سوق، 25.1 نقطة في المتوسط
- ثبات التقدير من آخر تشغيل: الدفعة 646 سوق، الوسيط 4.9 نقطة (الأسوأ 75.3)؛ العميق 13 سوق، الوسيط 2.5 نقطة (الأسوأ 14.0)
- بعد التحليل العميق عن السعر: الوسيط 7.1 نقطة على 30 سوق السعر كان في البرومبت بتاعهم؛ بعد تدقيق الأدلة 5.5 نقطة، و3% منهم أبعد من 25 نقطة. مقاس على fallback-5 مش الأساسي: الأساسي رفض الدورة دي، فالرقم ده مش قابل للمقارنة برقم مقاس عليه.
- انحياز التقدير، مرحلة الدفعة: 944 صف، متوسط البعد 20.4 نقطة قبل التصحيح و17.6 بعده، و80% عدّوا حد 6 نقطة قبل و83% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.137 + 0.550 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- انحياز التقدير، المرحلة العميقة: 251 صف، متوسط البعد 13.0 نقطة قبل التصحيح و12.1 بعده، و58% عدّوا حد 6 نقطة قبل و69% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.066 + 0.763 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- ملفات مرفقة: markets-en.csv, markets-ar.csv

## عينة المعايرة

- قاعدة العينة: كل سوق المرحلة العميقة جاوبت عليه وكان ليه سعر، وزوّد عليها لحد 100 سوق متسعّر في الدفعة الأقرب للحل، سطر واحد لكل سوق في كل دورة. العينة بطبيعتها متحيّزة لأسواق بتحل قريب، فالرقام دي بتوصف الأسواق القريبة أكتر من الفيد كله.
- متخزن دلوقتي: 948 صف على 179 سوق مستنيين الحل؛ 0 صف انتهت صلاحيتهم من غير تقييم من بداية السجل (أقدم من 7 يوم).
- اتقيّموا: 2 سوق، 3 صف.
- قليلين إننا نقرأهم: 2 سوق اتقيّم، ومحتاجين 30 قبل ما الرقم يقول أي حاجة.
- بصمة برومبت المرحلة العميقة: 57544d26db97
- مزوّد الموديل: fallback-5 (gemini-3.5-flash-lite)، لأن الأساسي رفض
- مفاتيح الموديل النهارده: fallback 342/450، fallback-2 341/450، fallback-3 343/450، fallback-4 340/450، fallback-5 336/450

الأسواق اللي عدّت الفلاتر، بالمجل: أخرى 35، جيوسياسة 28، رياضة 17، سياسة وانتخابات 17، شركات وأرباح 10، كريبتو 6، اقتصاد والفيدرالي 5 (أخرى 35 من 118، 30%)
كل السوق، بالمجل: أخرى 752، رياضة 579، جيوسياسة 228، سياسة وانتخابات 188، كريبتو 151، شركات وأرباح 136، اقتصاد والفيدرالي 55 (أخرى 752 من 2089، 36%)

فين الباقي راح:
- القواعد مش بتحدد السؤال: 9
- مفيش أخبار تنفع: 6
- البحث عن الأخبار فشل: 0
- الخبر متسعّر خلاص: 35
- الفرق بين الشراء والبيع واسع: 13
- مفيش دفتر أوردرات: 0
- دفتر الأوردرات مش مقروء: 0
- مفيش مقال اتقرأ: 3
- الموديل مالوش رأي: 33
- إجابة الموديل مش صالحة: 0
- ثقة الموديل واطية: 0
- مفيش مفتاح موديل متظبط: 0
- سجل البوت نفسه وقفه: 0
- تقدير أعمى من غير سبب بتاريخ: 1
- مفيش خبر بتاريخ نحكم بيه: 0
- بعيد عن السوق أكتر من إننا نرشحه: 0
- السبب بيقول السوق اتحل خلاص: 0
- التقدير اتحرك أكتر من 25 نقطة من آخر تشغيل: 0
- التقديرين اختلفوا: 0
- الصياغتين اختلفوا على الجهة: 4
- الصياغة التانية اتفقت بس جت تحت الحد: 3
- القواعد مش مقروءة بثقة: 0
- مفيش سبب إن السوق غلط: 3
- الفحص المضاد كسر الفكرة: 1
- الميزة صغيرة بعد الرسوم: 18
- دفتر الأوردرات مش قادر يملا الستيك: 0
- التنفيذ هيعدّي الحد: 0

مش بوابات: مزوّد الموديل مردّش 2. الأسواق دي ماتحكمش عليها، فهي مش فلاتر.

106 من الأسواق دي عدّت الفلاتر ومش دخلت الترتيب الدورة دي: البولة هي أعلى الترتيب، فالسطور اللي فوق مش بتوصل لعدد الفلاتر.

الجدول بيعد كل سوق التشغيل حكم عليه. الملف سايب برّه 25 سوق تقديرهم كان جوه 6 نقط من السعر، فعدّ صفوفه مش هيطابق الجدول ده.

إجابات الموديل التشغيل ده جت من المزوّد البديل (gemini-3.5-flash-lite). الأساسي مكانش متاح، فده موديل مختلف عن اللي البرومبتات اتكتبت له.

ملاحظات التشغيل:
- سانتيمنت: محفوظ من 2027-01-01 13:51 UTC (عمره 4 ساعة)؛ مفيش نداء اتعمل في التشغيل ده.
- تقديرات الدفعة: 735 من 757 سوق رجعوا برقم في 31 دفعة (أكبر 25، 300 ثانية وقت موديل، 0 من غير إجابة، 0 معرفش نسأل عليه، 22 من غير رأي).
- الدورة دي جت بعد 30 دقيقة من اللي قبلها، جوّه أرضية الـ720 دقيقة، لأن 27 سوق في السوق كله عدّوا نافذة حل من ساعة الدورة اللي قبلها. الدورة دي سجّلتهم.
- 29 سوق أحدث خبر عندهم كان أقدم من نافذة التفاعل (6 ساعة): حركة السعر جت متأخرة عن إنها تكون رد فعل عليه، فالخبر اتقري كقديم مش متسعّر، والسوق راح للتحليل العميق.
- برومبت الدفعة مكانش فيه سعر التشغيل ده: كل سوق مرحلة الأهلية سعّرته اتسعّر أعمى، والسعر اتقارن بالإجابة في الكود بعدها.
- برومبت المرحلة العميقة كان فيه السعر التشغيل ده: المرحلة اللي بتقرر الاختيار شافت السوق شايف إيه، ورقمها اتقارن بالسعر ده في الكود بعدها.

## أقرب حالة التشغيل ده

Will Chicago Bears win the 2026 NFC North? (رياضة) وقفت هنا: الفحص المضاد كسر الفكرة.

## أسواق وصلت للترتيب العالي

9 سوق وصلوا له التشغيل ده. كلهم مكتوبين، حتى اللي مبقوش اختيار، مع البوابة اللي وقفتهم.

| السوق | الجهة | سعر السوق | تقدير البوت | الفرق | الميزة بعد الرسوم | لو كسب | وقفت عند |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Leeds United FC win on 2027-01-01?](https://polymarket.com/market/epl-lee-eve-2027-01-01-lee) | YES | 53% | 58% | +5 | +4.1 | +89% | الميزة صغيرة بعد الرسوم |
| [US x Cuba effective ceasefire continues through January 15, 2027?](https://polymarket.com/market/us-x-cuba-effective-ceasefire-continues-through-january-15-2027) | YES | 77% | 79% | +2 | +1.6 | +30% | الميزة صغيرة بعد الرسوم |
| [Leeds United FC vs. Everton FC: Both Teams to Score](https://polymarket.com/market/epl-lee-eve-2027-01-01-btts) | YES | 49% | 50% | +1 | -0.4 | +104% | الميزة صغيرة بعد الرسوم |
| [Will Leeds United FC vs. Everton FC end in a draw?](https://polymarket.com/market/epl-lee-eve-2027-01-01-draw) | NO | 73% | 73% | +0 | -1.1 | +37% | الميزة صغيرة بعد الرسوم |
| [Will Georgia Bulldogs win the 2027 CFP National Championship?](https://polymarket.com/market/will-georgia-bulldogs-win-the-2027-cfp-national-championship) | YES | 50% | 53% | +3 | +1.4 | +100% | الميزة صغيرة بعد الرسوم |
| [Will the Fed hike-hike-hike in the next three decisions (Dec-Jan-Mar)?](https://polymarket.com/market/will-the-fed-hikehikehike-in-the-next-three-decisions-decjanmar-2027) | YES | 65% | 67% | +2 | +2.0 | +54% | الميزة صغيرة بعد الرسوم |
| [Houthis capture Taiz city by January 31, 2027?](https://polymarket.com/market/houthis-capture-taiz-city-by-january-31-2027) | YES | 55% | 54% | -1 | -0.8 | +82% | الميزة صغيرة بعد الرسوم |
| [Will Bitcoin reach $50,000 December 28-January 3?](https://polymarket.com/market/will-bitcoin-reach-50k-december-28-january-3-2027-from-december-31) | YES | 65% | 97% | +32 | +30.9 | +54% | تقدير أعمى من غير سبب بتاريخ |
| [Miguel Díaz-Canel out as leader of Cuba by March 31, 2027?](https://polymarket.com/market/miguel-diaz-canel-out-as-leader-of-cuba-by-march-31-2027) | YES | 18% | 20% | +2 | +1.5 | +456% | الميزة صغيرة بعد الرسوم |

## النتيجة

مفيش حاجة تستاهل تاخدها النهارده.

## الشركات والقطاعات

(الملخصات اللي تحت مكتوبة بالعربي من الموديل اللي قرا الأخبار، ونفس السطر بالإنجليزي في التقرير الإنجليزي. عناوين الأخبار سايبينها زي ما الصحف نشرتها، مش مترجمة.)

(unchanged since 2027-01-01 17:01 UTC, 51 minutes ago; the watch refreshes a few times a day, not every run. The NEW marks below are from that check.)

اتفحصت 2027-01-01 17:01 UTC. الجديد من آخر فحص متعلم عليه NEW.

ده مراقب أخبار. بيقول اللي حصل ومعناه للشركة. مش بيتوقع سعر السهم ومش بينفذ أي أوردر.

### عربيات وطاقة

**TSLA** Tesla
- يعني إيه: تجاوز أسطول سيارات الأجرة ذاتية القيادة التابع لتسلا في تكساس 3000 مركبة، بينما تتطلع الشركة لتعزيزات محتملة في أوروبا. (من خبر 1، 3)
- **NEW** [How Many Tesla Robotaxis Are in Texas? The Fleet Just Passed 3,000 - Tesla North](https://news.google.com/rss/articles/CBMiggFBVV95cUxOWGZKTU9EeVZiejBVeVprTEFkbWFRUjZhcnY1SDlqWFc0WnFLRFJ3VHJ6dzF5eUxFZTA0SUVUMVZpT1kxRnRhVGVOVjB4YS00T1k0UHpQUG03NV9QTnY5RTByZWg5c2NDVzR1WW53YkE0aDlISzh4bEJQeENCekdtY1Nn?oc=5) - Tesla North (2027-01-01)؛ العنوان بس
- **NEW** [Tesla Optimus Gen 3: No-Teleop Claim vs 182x Earnings - shattered.io](https://news.google.com/rss/articles/CBMilgFBVV95cUxPaWExYWNGUUtUamhhQVFYYmEteVdPalhuVV84VVEtUUFHYU9JeHZJU1FuMVNFVWU5c2RWNGdzWFpWaWpFSDU0endaYzhjcUZDUjktMU1DVTJOWkN2cHozVGNLcE1aUWtHdEc2Sl9KMmhaV0tQVXdzR2NwbjBaeG5raUxxSk5fOXlwNDdBN1dJVnAxNlZjV1E?oc=5) - shattered.io (2027-01-01)؛ العنوان بس

### بنوك

**JPM** JPMorgan Chase
- يعني إيه: لا يوجد شيء مهم (مفيش خبر مذكور)
- [ETFs Are Net Sellers of JPMorgan Chase (JPM) on Dec. 30 - GuruFocus](https://news.google.com/rss/articles/CBMilgFBVV95cUxONE55QkxlWnBDaVVrSE5SYkhGcEZKdUhqaXhtTldTbTVrdHlNeFRRZDRJTEYwc0lFXzl1UTRreURidGxKNDY1Z09VcHFXYnNBYnFXUFVHcWVnUHRWTlBfZ003Ry12VGRNdWZRN2VhTFpFc3lpa3pYTmF2emFpVmFmVDZqY3loTEhONGxiVjYxVVh3dWpCb1E?oc=5) - GuruFocus (2027-01-01)؛ العنوان بس
- **NEW** [JPMorgan Chase & Co. (JPM.NE) Seasonal returns chart - Yahoo Finance Australia](https://news.google.com/rss/articles/CBMiZEFVX3lxTE92cW9EcFRlR2lmTHlXZU9aeU44ek0talhJM0dMN0JEZ2tfUGNSaXRpMk5qeGVQRWs2emJnWDRMQVU2cF93clRTaDZCblAzY3FIQmZoVlpJdHNzanJnYXl2MlpMbm0?oc=5) - Yahoo Finance Australia (2027-01-01)؛ العنوان بس

### هاردوير استهلاكي

**AAPL** Apple
- يعني إيه: لا يوجد شيء مهم (مفيش خبر مذكور)
- **NEW** [Apple Stock Is Beating the S&P 500 by 12 Points Since Tim Cook Stepped Down - 24/7 Wall St.](https://news.google.com/rss/articles/CBMiugFBVV95cUxOR01mRmx3bnBnWU9BNlQ2TGpsTmZnMVZiUmxxOGo1dzF2cXFpeUZPUGprLXA5OVJkaTNSSTZIb1VaVHc1azJ2Wnd3YTVrMVJoSjk3Vjd2eGgwaDZkdG5VWmZCeHI3MjVEX05TaEN0SE5GWFJqdU90a0VMZWZuaC1QVzRSd1RGWHRrSXJjUmd0cmhBaUR1QUZmMjk5SEM0UHhpaUJlOFJyR0dKb2NMY1o5RHFFd1Z4V0N5MGc?oc=5) - 24/7 Wall St. (2027-01-01)؛ العنوان بس

### رعاية صحية

**LLY** Eli Lilly
- يعني إيه: لا يوجد شيء مهم (مفيش خبر مذكور)
- [Eli Lilly shares fell 3.65% in a month, while M... - Pluang](https://news.google.com/rss/articles/CBMiigFBVV95cUxPb1l0SlhsTkg5Rkg1MHVMUjM2X1NoV0Z0QVhxMGJTSlhTVjRiWEtaMmZaUW5KVENhaXo3dHFOaW5Sc2syZ29TSUxKZmpWLWhVbS0yS2ZWSkdDWmM4cElPZnBRVUtkSnVWNHozM3VQSDUxUjVVVzZSRDBkeTJPUTh3dnhoZHJBcUV2V3c?oc=5) - Pluang (2027-01-01)؛ العنوان بس
- [Eli Lilly Dropped by 5% Over a Month: This Analyst Says 33% Gains Are Coming Despite Broader Patient and Payer Access - 24/7 Wall St.](https://news.google.com/rss/articles/CBMi7wFBVV95cUxNR1J0d3A1TmNCemQxY1Q4S1FsU3lNS2xmM3N1UFhZZnpJRTkwdnlPeXhmZFpOb29ZNHQ0QWx2Y0R2angxcVRxa3J3OFZyTGlJci1PaVJURjBKYi01UFZURFRDYXRTMXA1eU5rZXVvSndLWjFjTEJwLVpNU0E2SS1RdnpnVk5pOVZ2eHYwemFhQ3pTVWliRGRkQTFIZVhndXdZMGs2cnprVjV0OXZzUUFGVWphNGUwc1hnbXp0d2ZOd0gwZzJBcDBMWEZMNEhnSTNwbDdqdVcwX2FJZDI0aGZDM1AtYjBpc2RmRTlsZ0RGTQ?oc=5) - 24/7 Wall St. (2027-01-01)؛ العنوان بس

### إنترنت وإعلان

**GOOGL** Alphabet
- يعني إيه: لا يوجد شيء مهم (مفيش خبر مذكور)
- **NEW** [Daniel Foelber calls Alphabet a top 2027 buy, c... - Pluang](https://pluang.com/en/news-feed/pilihan-saham-alphabet-terbaik-sektor-komunikasi-2027) - Pluang (2027-01-01)؛ العنوان بس

**META** Meta
- يعني إيه: يفرض قانون الأمان الاصطناعي في نيويورك متطلبات إبلاغ جديدة، ووافقت ميتا على تسوية بقيمة 150 مليون دولار في تكساس. (من خبر 1، 2)
- **NEW** [OpenAI, Google And Meta Are Now On A 72-Hour Clock. New York's AI Safety Law Has Just Taken Effect. - Yahoo](https://www.yahoo.com/news/politics/articles/openai-google-meta-now-72-164647800.html) - Yahoo (2027-01-01)؛ المقال اتقرا
- **NEW** [Meta to pay Texas $150M over Cambridge Analytica, spread over 8 years - The Next Web](https://thenextweb.com/news/meta-cambridge-analytica-texas-150m-settlement) - The Next Web (2027-01-01)؛ المقال اتقرا

### تجزئة وسحابة

**AMZN** Amazon
- يعني إيه: لا يوجد شيء مهم (مفيش خبر مذكور)
- **NEW** [Amazon Was the Only Hyperscaler Stock to Beat the Nasdaq-100 in 2026 - Yahoo Finance](https://news.google.com/rss/articles/CBMioAFBVV95cUxQZWF0R2FXYlB3Vno3dFhSQl9hcXNHVF9vR1pOMlFGNjlIc0lwZl9GR2V1bUNCVUtZdWUzQm9LRVJ6dHFZZjRjYUh0Y203bXplYTZrSkMxckRENnkzQ1kybjZDc0dMeVFVdDEyRl9wR0lwWXgtcXlBYjJUX2lONmk3YzhNZkUwcVpnYm9iSlNBUUVLeHY2SkduUHNtTloycHVN?oc=5) - Yahoo Finance (2027-01-01)؛ العنوان بس

### أشباه الموصلات

**NVDA** Nvidia
- يعني إيه: لا يوجد شيء مهم (مفيش خبر مذكور)
- **NEW** [Elon Musk Just Delivered Fantastic News for Nvidia Stock Investors - Nasdaq](https://news.google.com/rss/articles/CBMimgFBVV95cUxQWW5MOThpRmFxaFJNQzdvYjZaMk9kWUlOZTRwc0NFU1pYaktCZGdYc1JzY2IwUFQ3MTlkdEF0aXVOTHZibXNmaXJ5QWdIb18waGlGb3U0SjN0UkZSZHg1aVVzWG1wbHVVMDh2VXVSRmZadGpZcnd5REdyN000QWlfeU43d0xrT3RWbmZrVXp3ajZzVFJFdkxkRDhR?oc=5) - Nasdaq (2027-01-01)؛ العنوان بس
- **NEW** [This 1 Power Stock Has Beaten Nvidia Since 2021 and Just Had Its 8th Straight Up Year - 24/7 Wall St.](https://news.google.com/rss/articles/CBMiyAFBVV95cUxPMTBTallJZjhIRTRHcDdLUFkxN2tvMDVQbC1KVWVSeXBqQzNqMTFBdTJNRVJnZ2dCYTVCaEhQckVJUUh1SHZlZFJoUTBQbzVoSl9KVTV5dFNpQ3lON2JTSDJCbXozQ1VJVnlXT28zSlRkWElscl9PRVREUnV2RldxMU1JQVdkMThkTHMzUFc4TjBLcThONHhtMXpCZmdtUDlCUUxRbENETlcyMFo3WkdsVVZRZVZrejBMakE1MnB4WXFodnl1cm9Qbg?oc=5) - 24/7 Wall St. (2027-01-01)؛ العنوان بس

### Software

**MSFT** Microsoft
- يعني إيه: تواجه ميكروصوفت مخلفات نفقات رأسمالية ضخمة وسط منافسة شديدة في نمو البيانات. (من خبر 2)
- **NEW** [How often does Microsoft beat the S&P 500 in a month for NASDAQ:MSFT by chanceuponatrade - TradingView](https://news.google.com/rss/articles/CBMiowFBVV95cUxNZFkyUjNjNnNpNnVEZ3dXNWRrSWtzRWJJQkF1dWVQN3cxWUV2a25sTVNzUjBSN013cnRmR21rQ3JPenhySGRaVWYyRkFBbmJOTHdNNVRNcGY1STlBR1FGTlhtMUk3SVA0WjRWM0lzdkkzSVBBSTZPVXJMZFJxcndqN3RDckJBS3hQVGlkTm9zdFMwTkVjQkxMY1dHdmFiNEFkRHlv?oc=5) - TradingView (2027-01-01)؛ العنوان بس
- **NEW** [Snowflake vs. Microsoft: 45% Data Growth vs. a $457B CapEx Hangover—The “Safe” Giant Might Crack First - The Globe and Mail](https://news.google.com/rss/articles/CBMiiwJBVV95cUxOemphV0QwQldTaUwyS0NoNV81Zmg4bldRTmRGb3ZrUVpxRHN5d0lMMGJNSnJBeC1MekR5YU9helFLczNuNTlxdDRtejM0Vm41anoyS0RQcUZna1VUSzEzREFDeHNhczlweWg3VElLNHh3MnBuUm9OZWdsTV9lbkQ3YTFMYktTRDBsN0F2NGVYSV82Z04yQ0ExVVh6MEh3Y3B0SGxrTEZmUGlJcVNKMVN6d3g4Qm9oTzZBWlZBRUdtSllrbWw5ZVMtWmNmY082dFFNZ3N5TTgwam5NZzVTaTA2OW1FalVVNDVramR5N2pOMjM4bDRrNEp5djhQZWZxTlBvQnJrd0dMZm1HZmM?oc=5) - The Globe and Mail (2027-01-01)؛ العنوان بس

متابعة الشركات: 10 شركة، 17 خبر، متخزنة من آخر فحص، 0 نداء موديل.

## التجارب

| النسخة | الافتراضات | صفقات | نسبة الإصابة | Brier | متوسط العائد | «Status» |
| --- | --- | --- | --- | --- | --- | «---» |
| امشي ورا السعر (خط الأساس) | المرشح المفضل بتاع السوق نفسه | 16 | 68.8% | 0.2200 | +5.7% | «baseline» |
| النسخة v1-current: القواعد الحالية | الميزة >= 0.06 | 1 | 0.0% | 0.4276 | -100.0% | «active» |

النسخة بتتقدم بس لو غلبت النشطة على نفس الأسواق المحلولة، بـ 0.01 نقطة Brier على الأقل، وبـ 20 صفقة على الأقل على الناحيتين. والنسخة اللي تخسر بتتقاعد وبتتسمى هنا؛ مفيش حاجة بتتشال في الهدوم.

تكلفة السجل لحد دلوقتي: 3192 نداء موديل و23014 ثانية على 146 تشغيل مقابل 3 اكتشاف - 1064.0 نداء و7671.3 ثانية لكل اكتشاف.

## اللي اتشال

اتشالوا بعد احتمال من الموديل: 120. اتحلوا من ساعتها: 17.

على 17 صفوف محلولة كان ليها سعر سوق نقارن بيه: Brier البوت 0.2286، Brier السوق 0.2090. البوت كان أقرب من السعر في 5 منهم.

الصفوف اللي اتشالت مكانتش أحسن من سعر السوق، فالحجّة دي البوابات مكانتش بترمي ميزة.

- الميزة صغيرة بعد الرسوم: 16 صفوف محلولة، البوت أقرب من السعر في 5 من 16.
- الفحص المضاد كسر الفكرة: 1 صفوف محلولة، البوت أقرب من السعر في 0 من 1.

دي عينة صغيرة لحد ما تبقى مش صغيرة. موجودة هنا علشان البوابات تتحكم على النتايج مش على شكلها المرتب.

## سجل القياس

كل جهة خدتها المرحلة العميقة وعدّت حد الاختيار، متسجلة مهما كان التشغيل قرر عنها. كده الميزة بتتقاس، ومفيش حاجة هنا اختيار: رسالته والصفحة بيقروا الاختيارات بس. كل قيد محتفظ بالسعر اللي اتاخد عليه وبالربح اللي السعر ده دفع، بنسبة من اللي الجهة كلفته.

59 entries: 56 open, 3 settled. Right 1 of 3 (33%), Brier 0.5397 against the price's 0.4209, average return -100.0% a side.
- 11 سوق البوت غيّر جهتهم من ساعة ما اتسجلوا. كل واحد لسه قياس واحد: القيد بيتحسب على الجهة اللي هو عليها دلوقتي، والجهة والاحتمال اللي كان عليه محفوظين جنبها.
كل قيد جهة واحدة اتاخدت وبتتحسب لما تحل. مفيش حاجة هنا مركز ومفيش حاجة بتتحط.

بالترتيب: متوسطة 1/2 = 50% (-100.0% للجهة)، عالية 0/1 = 0% (-100.0% للجهة)

بالمجال: كريبتو 0/2 = 0% (-100.0% للجهة)، جيوسياسة 1/1 = 100%

## البوابات اللي بتشتغل

الشيل على آخر 48 تشغيل:

- الخبر متسعّر خلاص: 528
- الموديل مالوش رأي: 309
- الميزة صغيرة بعد الرسوم: 101
- البحث عن الأخبار فشل (حد استخدام أو شبكة): 99
- مفيش سبب إن السوق غلط: 42
- تقدير أعمى من غير سبب بتاريخ: 36
- الصياغتين اختلفوا على الجهة: 36
- الفرق بين الشراء والبيع واسع: 31
- مفيش أخبار: 27
- مفيش مقال اتقرأ: 22
- التلات عينات افرقتوا أكتر من 10 نقطة: 22
- الفحص المضاد كسر الفكرة: 21
- بعيد عن السوق أكتر من إننا نرشحه: 14
- القواعد غامضة أوي على إنها تحسم السؤال: 13
- تاريخ السؤال بيخالف تاريخ الحل: 10
- دفتر الأوردرات مش قادر يملا الستيك: 10
- الصياغة التانية اتفقت بس جت تحت الحد: 6
- 115 استبعاد ببوابات النسخة دي ماعندهاش خلاص مش موجودين في الجدول ده: دول تاريخ، مش فلاتر.

اختيارات اتعملت في نفس ال48 تشغيل: 3.

مش بوابات: مزوّد الموديل مردّش 36 مرة. دي تشغيلات معرفتش تسأل الموديل، فمفيش مرشح اتقيّم - ومسيبة برة الأرقام فوق بدل ما تتعد كفلتر.

بوابات لسه ماشتغلتش: إجابة الموديل مش صالحة؛ دفتر الأوردرات مش مقروء؛ التقديرين اختلفوا؛ ثقة الموديل واطية؛ السبب بيقول السوق اتحل خلاص؛ مفيش دفتر أوردرات؛ و7 غيرها

بوابة ماشتغلتش مش معناها بوابة ميتة. ممكن تكون السبب إن اقتراح وحش ماتبعتش، والبوابة الهادية مش بتكلف حاجة. الرقم اللي يستاهل المراقبة مش كام مرة البوابة اشتغلت، لكن الاقتراحات اللي عدّت منها صح ولا لأ.

## المعايرة لحد دلوقتي

سجل بوت اقتراحات بوليماركت
اتولد: 2027-01-01 17:52 UTC

اختيارات اتعملت: 2
اتحلوا: 0
لسه مفتوحين: 2
مش قادرين نحكم عليهم: 0 (مفيش نتيجة اتنشرت في 14 يوم من تاريخ الحل؛ مش داخلين في أي درجة تحت)

No suggestion has resolved yet, so there is no score. The measurement record above has scored 3 markets; suggestions are what this section scores.
ده مش دليل في أي اتجاه. ارجع بعد كام أسبوع.

### سجل البوت نفسه: شغال

0 اقتراح محلول لحد دلوقتي، وده قليل إننا نحكم على السجل بيه. بيتقري من 8.

### المعايرة

أرقام الموديل خام: مفيش تصحيح بيتطبق لحد ما 30 اقتراح يحلوا وفيه 0.

احتمالات الموديل خام. منحنى المعايرة محتاج 30 اقتراح محلول وفيه 0 لحد دلوقتي؛ تركيبه على أقل من كده هيخلي الأرقام تبان أحسن من حقيقتها.

### خط الأساس

السعر على نفس نوع السوق: 0.1376 Brier على 8 سوق محلول كان البوت هيحلله. ده الرقم اللي أي توقع لازم يغلبه.

اقتراحات ورق مفتوحة:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...

سطور لسه بالإنجليزي في التقرير ده: 2. دي متسابة زي ما هي ومتعدّة، ومش بتتشال من غير ما تتقال.
