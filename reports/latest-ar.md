# اقتراحات بوليماركت

آخر تحديث: 2027-01-01 22:31 UTC

ورق بس. مفيش أي أوردر اتنفذ.

**مفيش حاجة تستاهل تاخدها في التشغيل ده.** دي الحالة العادية، والأرقام تحت بتقول كل حاجة وقفت فين.
- تسعير حسابي غلط: مفيش، بعد فحص 5 زوج من ناحيتين و72 مجموعة متعددة النتائج.
- الأسواق: 2,095 سوق مفتوح في القايمة، 223 عدّوا الفلاتر الصعبة (111 حدث مختلف بعد ضم 112 سوق مكرر لنفس الحدث)، 5 وصلوا للتحليل الكامل.
- الشركات: 10 شركة متابعة، 21 خبر، من غير تغيير من آخر فحص.
- أقرب حالة: Will Fulham FC win on 2027-01-02? (وقفت لأن مزوّد الموديل مردّش).

## تكلفة تأخير تشغيل واحد

البوت بيقرر على سعر ومش قادر ينفذ غير على سعر تاني: الوسيط في السجل 58.9 دقيقة على آخر 23 فترة، بس الحد الأدنى بينطّي أي تشغيل مجدول جوه 720 دقيقة من اللي قبله، والتشغيل لسه بيحصل جواه لما سوق يعدّي نافذة حل، فالتأخير متسعر على 60 دقيقة. على 5 سوق بص عليهم، و1,308 نافذة ساعة في مسارات سعرهم، سعر YES اتحرك وسيط 0.0 نقطة في ساعة، ووصل على الأقل لـ6 نقطة اللي محتاجها كحد أدنى للميزة في 67 من 1,308 (5.1%).

الانحراف ده مش خسارة - بيجي في الاتجاهين - بس ده الغلط اللي بيدفعه أي إعادة تشغيل لما تملا التشغيل متأخر بدل سعر القرار، وهو حجم الغلطة لما الميزة تبقى رفيعة. ولما المسار ما يوصلش لبعيد كده، التنفيذ بيبقى على سعر القرار والصفقة بتتحسب مش قابلة للقياس.

- مسارات أسعار متخزنة: 12 (متطلوبة بنطاق 1 يوم كل 300 ثانية، ومضموعة تشغيل ورا تشغيل فكل واحد بيرجع لأول جلب للسوق ده: من 16.6 لـ 77.7 ساعة هنا، 1 من 12 اتقلّوا لنقطة كل 600 ثانية، والباقي متساب على 300 ثانية زي ما اتجابوا)
- مسارات اتجابت التشغيل ده: 5
- مسارات سعر فيها خرم: 1 من 12 (أكبرهم 18.3 ساعة) - وقفة كان ممكن تحصل جواهم

الاختبار الرجعي مش بيخلي نسبة الإصابة تزيد. بيقدر يقول أي قاعدة كانت هتعمل أحسن على البيانات اللي في السجل، وممكن يتحاكى على البيانات دي نفسها.

## تسعير حسابي غلط

دي مش محتاجة رأي في المستقبل. لو مجموعة نتايج لازم تدفع $1 بالظبط اشتريت بأقل من $1 بعد الرسوم، المكسب حسابي. ولسه ورق بس: مفيش حاجة بتتشرى هنا.

مفيش ولا واحد في الدورة دي. اتفحص 5 زوج من الجهتين و72 مجموعة متعددة النتائج، واتسعّر 0 منهم على الأسعار الحقيقية.

## التشغيل ده
- بدأ: 2027-01-01 22:29 UTC
- التشغيل اللي قبله خلص: 2027-01-01 21:52 UTC (قبل ده بـ 37 دقيقة)
- تليجرام: اتبعت.
- أسواق مفتوحة في القايمة: 2095
- أسواق عدّت الفلاتر الصعبة: 223
- صحة فيد الأسواق: تمام (2095 من 2095 سوق مظبوط)
- أسواق مكررة لنفس الحدث: 112
- أسواق اتاختارت للتحليل العميق: 12
- أسواق وصلت للتحليل العميق: 5
- نوافذ الحل: 6 سوق فاضل لهم أقل من 48 ساعة للحل؛ 2 منهم وصلوا التحليل العميق (6 اتضافوا للمخزون عشان يوصلوا)
- نداءات موديل اتصرفت: 12 (الحد 890)
- أسواق حللتها المرحلة العميقة: 4 (الحد 110)
- خبر بتاريخ مقابل سبب بتاريخ: 4 سطر في المرحلة العميقة كان ليهم خبر بتاريخ، و0 منهم ذكروا حدث بتاريخ؛ و0 مكانش ليهم خبر، و0 منهم ذكروا حدث بتاريخ برضه.
- اختيارات اتاخدت: 0
- مكان التقدير الأعمى، بالمجل (مرحلة الدفعة، محفوظ على التشغيلات): رياضة 100 سوق، 13.8 نقطة في المتوسط؛ أخرى 66 سوق، 19.3 نقطة في المتوسط؛ جيوسياسة 29 سوق، 21.9 نقطة في المتوسط؛ كريبتو 20 سوق، 31.0 نقطة في المتوسط؛ سياسة وانتخابات 13 سوق، 18.2 نقطة في المتوسط؛ شركات وأرباح 11 سوق، 16.7 نقطة في المتوسط؛ اقتصاد والفيدرالي 5 سوق، 26.7 نقطة في المتوسط
- انحياز التقدير، مرحلة الدفعة: 1331 صف، متوسط البعد 21.1 نقطة قبل التصحيح و17.8 بعده، و79% عدّوا حد 6 نقطة قبل و83% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.155 + 0.481 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- انحياز التقدير، المرحلة العميقة: 321 صف، متوسط البعد 11.6 نقطة قبل التصحيح و11.0 بعده، و55% عدّوا حد 6 نقطة قبل و62% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.073 + 0.770 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- ملفات مرفقة: markets-en.csv, markets-ar.csv

## عينة المعايرة

- قاعدة العينة: كل سوق المرحلة العميقة جاوبت عليه وكان ليه سعر، وزوّد عليها لحد 100 سوق متسعّر في الدفعة الأقرب للحل، سطر واحد لكل سوق في كل دورة. العينة بطبيعتها متحيّزة لأسواق بتحل قريب، فالرقام دي بتوصف الأسواق القريبة أكتر من الفيد كله.
- متخزن دلوقتي: 1339 صف على 214 سوق مستنيين الحل؛ 0 صف انتهت صلاحيتهم من غير تقييم من بداية السجل (أقدم من 7 يوم).
- اتقيّموا: 3 سوق، 7 صف.
- قليلين إننا نقرأهم: 3 سوق اتقيّم، ومحتاجين 30 قبل ما الرقم يقول أي حاجة.
- Model provider: the primary and 5 fallback keys were unavailable (HTTP 503)
- مفاتيح الموديل النهارده: fallback 454/450، fallback-2 454/450، fallback-3 454/450، fallback-4 451/450، fallback-5 475/450

الأسواق اللي عدّت الفلاتر، بالمجل: أخرى 37، جيوسياسة 30، سياسة وانتخابات 15، رياضة 13، شركات وأرباح 7، كريبتو 6، اقتصاد والفيدرالي 3 (أخرى 37 من 111، 33%)
كل السوق، بالمجل: أخرى 739، رياضة 584، جيوسياسة 223، سياسة وانتخابات 204، كريبتو 170، شركات وأرباح 119، اقتصاد والفيدرالي 56 (أخرى 739 من 2095، 35%)

فين الباقي راح:
- القواعد مش بتحدد السؤال: 0
- مفيش أخبار تنفع: 1
- البحث عن الأخبار فشل: 0
- الخبر متسعّر خلاص: 5
- الفرق بين الشراء والبيع واسع: 1
- مفيش دفتر أوردرات: 0
- دفتر الأوردرات مش مقروء: 0
- مفيش مقال اتقرأ: 1
- الموديل مالوش رأي: 0
- إجابة الموديل مش صالحة: 0
- ثقة الموديل واطية: 0
- مفيش مفتاح موديل متظبط: 0
- سجل البوت نفسه وقفه: 0
- تقدير أعمى من غير سبب بتاريخ: 0
- مفيش خبر بتاريخ نحكم بيه: 0
- بعيد عن السوق أكتر من إننا نرشحه: 0
- السبب بيقول السوق اتحل خلاص: 0
- التقدير اتحرك أكتر من 25 نقطة من آخر تشغيل: 0
- التقديرين اختلفوا: 0
- الصياغتين اختلفوا على الجهة: 0
- الصياغة التانية اتفقت بس جت تحت الحد: 0
- القواعد مش مقروءة بثقة: 0
- مفيش سبب إن السوق غلط: 0
- الفحص المضاد كسر الفكرة: 0
- الميزة صغيرة بعد الرسوم: 0
- دفتر الأوردرات مش قادر يملا الستيك: 0
- التنفيذ هيعدّي الحد: 0

مش بوابات: مزوّد الموديل مردّش 4. الأسواق دي ماتحكمش عليها، فهي مش فلاتر.

112 من الأسواق دي عدّت الفلاتر ومش دخلت الترتيب الدورة دي: البولة هي أعلى الترتيب، فالسطور اللي فوق مش بتوصل لعدد الفلاتر.

No model provider could answer this run. The primary said: 贾维斯维护中，下个月初重新上线，余额和进度全部保留。通知见 t.me/jarvisai_do_group. No forecast could be made, so this is a broken provider, not a quiet day.

ملاحظات التشغيل:
- سانتيمنت: محفوظ من 2027-01-01 13:51 UTC (عمره 9 ساعة)؛ مفيش نداء اتعمل في التشغيل ده.
- تقديرات الدفعة: 48 من 100 سوق رجعوا برقم في 4 دفعة (أكبر 25، 22 ثانية وقت موديل، 47 من غير إجابة، 0 معرفش نسأل عليه، 5 من غير رأي). وفشلت دفعات: 3 («the answer was cut off before the array closed»).
- الدورة دي جت بعد 37 دقيقة من اللي قبلها، جوّه أرضية الـ720 دقيقة، لأن 6 سوق في السوق كله عدّوا نافذة حل من ساعة الدورة اللي قبلها. الدورة دي سجّلتهم.
- 2 سوق أحدث خبر عندهم كان أقدم من نافذة التفاعل (6 ساعة): حركة السعر جت متأخرة عن إنها تكون رد فعل عليه، فالخبر اتقري كقديم مش متسعّر، والسوق راح للتحليل العميق.
- برومبت الدفعة مكانش فيه سعر التشغيل ده: كل سوق مرحلة الأهلية سعّرته اتسعّر أعمى، والسعر اتقارن بالإجابة في الكود بعدها.
- برومبت المرحلة العميقة كان فيه السعر التشغيل ده: المرحلة اللي بتقرر الاختيار شافت السوق شايف إيه، ورقمها اتقارن بالسعر ده في الكود بعدها.

## أقرب حالة التشغيل ده

Will Fulham FC win on 2027-01-02? (رياضة) وقفت هنا: مزوّد الموديل مردّش.

## النتيجة

مفيش حاجة تستاهل تاخدها النهارده.

## الشركات والقطاعات

(الملخصات اللي تحت مكتوبة بالعربي من الموديل اللي قرا الأخبار، ونفس السطر بالإنجليزي في التقرير الإنجليزي. عناوين الأخبار سايبينها زي ما الصحف نشرتها، مش مترجمة.)

(من غير تغيير من 2027-01-01 20:50 UTC، 2 ساعة فاتوا؛ المتابعة بتتحدث كام مرة في اليوم، مش كل تشغيل. علامات NEW تحت من الفحص ده.)

اتفحصت 2027-01-01 20:50 UTC. الجديد من آخر فحص متعلم عليه NEW.

ده مراقب أخبار. بيقول اللي حصل ومعناه للشركة. مش بيتوقع سعر السهم ومش بينفذ أي أوردر.

### عربيات وطاقة

**TSLA** Tesla
- **NEW** [Tesla Shares Edge Higher as Investors Assess Sector Outlook for 2027 - 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTE5qakJscDQwWFBqM1R6T2dtak05NjdsOHlWbjZsQVN2cDZaTDkzMno1bHZQYkU2bV9XWEZLNXZsd1Bnckc1a05zYzlBZE1IYWVPUnZ3SV93SEpwU3RwTjVqRjdR?oc=5) - 재경일보 (2027-01-01)؛ العنوان بس
- **NEW** [Tesla may post first annual delivery growth since 2023, estimates show - PrimeXBT](https://news.google.com/rss/articles/CBMimwFBVV95cUxPSmo0WFdtYkxoSHpraUNQMk5weF9KazdKOEJpVHQxcXB3NmJYTzFOVWY1a2ZSRFlMZUZUWUNGZXFEMGdsRzBhY085bmVQQWF6MGMyRG1wbFZKcWx5X1VrOVNDdVBOSnFJTmRpV3ZMaDZoMjNoLVo4ak41cm41LWdQcVdIVmY5VDhBS25UZXNNMW5wVllUY2p0WUV6dw?oc=5) - PrimeXBT (2027-01-01)؛ العنوان بس

### بنوك

**JPM** JPMorgan Chase
- **NEW** [Siltronic AG (WAF) JPMorgan Reports 5.05% Total Position - TradingView](https://news.google.com/rss/articles/CBMitgFBVV95cUxQRUVVbUdyWWRRUmxVN21zUTk5VFdER2xrVnQ4TXVGRWZ4czIyYnc5ZWQzTVotOS1xUlR2cEl3X0VwWjA0MnZuS0l2LXVaekNKMnY0cWR3T29QN0FLSi1zY0VoclpPcEFveDNvcXJ2bF80MmVJQUw3cVpfR1ZPUzdocktUMlBjWk1CUld3LUR0UmJCNlVyN1kzWmhfYXNKV05yRHpuT19id1RJby1BY0hWQ1ZzQW1uZw?oc=5) - TradingView (2027-01-01)؛ العنوان بس
- [ETFs Are Net Sellers of JPMorgan Chase (JPM) on Dec. 30 - GuruFocus](https://news.google.com/rss/articles/CBMilgFBVV95cUxONE55QkxlWnBDaVVrSE5SYkhGcEZKdUhqaXhtTldTbTVrdHlNeFRRZDRJTEYwc0lFXzl1UTRreURidGxKNDY1Z09VcHFXYnNBYnFXUFVHcWVnUHRWTlBfZ003Ry12VGRNdWZRN2VhTFpFc3lpa3pYTmF2emFpVmFmVDZqY3loTEhONGxiVjYxVVh3dWpCb1E?oc=5) - GuruFocus (2027-01-01)؛ العنوان بس

### هاردوير استهلاكي

**AAPL** Apple
- **NEW** [Apple Shares Close Lower Following Market Activity in New York - 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTE42dXB6TDJPY2c0RjVfdmU4QWJEN2N0UksxVjRwQmg4VDhLYzBsTThxbHZrV0ZRb0JTMHRlUE5OZ2ZyaUpBWmxWa3NZTDhzVXBmZVJLZDItV3YxZm1seFNoNklR?oc=5) - 재경일보 (2027-01-01)؛ العنوان بس
- **NEW** [Everyone Is Chasing Flashy AI While Apple Collects a Toll on Two Billion Devices—I’m Still Buying - The Globe and Mail](https://news.google.com/rss/articles/CBMijAJBVV95cUxQMnlickd0cnRWTWZ3SDU3VGZtZEtqVUxZY1dxN0VKWUhfZlpUYnlrbTc2dDhZTDBZeFlyeTI3QTM2c01OVWlnVVVULWQ4ZmlxaWFDY1FSTk02QkZueER2TkJkYkhmd1lmZjVBc0pYaEVlb0czWVdzMlBabHR2RTZZVUN0RzItX1JfSGdsa0JEQjFCem5qQld5d1N6Tkt6dzN6RVJjX04xOF85MjZJdjVVN1pXMXU4SWdTT003bENNVGdvYVhqMUtwekFDUlVwRE0ySTc0djBKYmZwQ2JVNGxUaEF4TjRYM2lINnppZFNyVEN6Uk1mTFAxamlSMGotUHNZRHZhaU4tTDI5WTIx?oc=5) - The Globe and Mail (2027-01-01)؛ العنوان بس

### طاقة

**XOM** Exxon Mobil
- **NEW** [The Dow Kicked Out Exxon in 2020 and Verizon in 2026. Both Beat Their Replacements - AOL.com](https://www.aol.com/articles/dow-kicked-exxon-2020-verizon-203213000.html) - AOL.com (2027-01-01)؛ المقال اتقرا

### رعاية صحية

**LLY** Eli Lilly
- **NEW** [Eli Lilly offers new self-paying Zepbound patie... - Pluang](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOWW1odThvWDBtWTF3YVNFR3NJYUtOWUtvY19MZWpaR3ZudHFFVjhXblVVa1locERoazNuR0hUcFotSUk4M1lsaFVVb0RNd2FUdF8tQTZ0OWpEbnpPMFFNRHlWM3JqYkdXbUlBTzVvaERxVVdoNDdQUU1HcEdHRzk3LXdkMmF0dm5HdS1Z?oc=5) - Pluang (2027-01-01)؛ العنوان بس
- **NEW** [Eli Lilly Closes Lower on Wall Street amid Mild Pullback - 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTFAxNFBSOUFDbXZHWEI4NXRHS0ZBVHRoNDV1YzRjZ2d6NDFHODhVdGl2WVl1R0RlOFlLdWtseXNxanh0SndwTjRTSDJpb2YtTmZFT2phQ1Z4RWRuYWV1SV9OM2xB?oc=5) - 재경일보 (2027-01-01)؛ العنوان بس

### إنترنت وإعلان

**GOOGL** Alphabet
- **NEW** [Oracle vs. Alphabet: Which Is the Better AI Cloud Stock to Own for the Next 3 Years? - The Globe and Mail](https://news.google.com/rss/articles/CBMi-wFBVV95cUxOeXdhcHJrS0tIUDBsTEZkVGh3MjhHN09rcGxkLWNoZ1g5a0paTkl3Z0FEdklxNEZOZFNRWEJBVDB4R09pYWtDRE1uNU91V2t0SzFERF9ka1pJdU9KUlVFU2h2QUF5cTdoSUtzNHM3WC02YnptRTc5VzJvSjR1RjRQWUEwTTk2ZWw3aXlkTmFsc0pkdHdMbXJZck1qWXgyWmxzeGdqQUF1YjduamVoRVlPaVpveGt6NFVsSEh1RHp1QVRJdlNTeUhyZHB6blQzOXhoTXpuNGJFaDJIQTk2czY4ZkxmbGVpeU9zYnNfZEpvcUd0bjN5NWdleGJIQQ?oc=5) - The Globe and Mail (2027-01-01)؛ العنوان بس

**META** Meta
- **NEW** [What Could Meta Platforms (META) Discovery In California Scam Ad Lawsuit Reveal? - Yahoo Finance](https://news.google.com/rss/articles/CBMiogFBVV95cUxPS3c0QzRGMUlFMFpPbnBtbHA1TmRxQThwMkdtLU9mUGRFTGlJelI2ZGw3UV9JMmk2alJJQVc1anV1SGl3R2FQZVBrck5SZ1cwQTZrN2JtR01FVkppV0FpU1JQbVg5LUJNOEpXQjZrV2RZZGgxV05VcG1MQjhnTnRGYzQtU1JpUjI2WUY0S29sSlZvaW1tam9sSENvdzUzZ0dySEE?oc=5) - Yahoo Finance (2027-01-01)؛ العنوان بس
- **NEW** [Alexandr Wang apologises to Meta staff over his leaked AI remarks - The Next Web](https://news.google.com/rss/articles/CBMifEFVX3lxTE1UbXliWnF6Y2lEbFl5NjBsMFpPTXNJXzlPMFZtc0I0c0piRmx6WG5MYzRXbUZrRkJMY0JnN21kVzdNS01HR0lIOWtJMzh3LTA0bUxHWlRqbUlBRWRjSmhBRGJobVc0aFdXTmVjNVhjMllaY0tDLWtkRWVUdms?oc=5) - The Next Web (2027-01-01)؛ العنوان بس

### تجزئة وسحابة

**AMZN** Amazon
- **NEW** [Amazon says its shopping AI reached over 400 mi... - Pluang](https://pluang.com/en/news-feed/saham-amazon-agen-ai-pendorong-pertumbuhan-belanja) - Pluang (2027-01-01)؛ العنوان بس
- **NEW** [Amazon’s $180M Junglee Deal: The Shares Would Be $51 Billion - FourWeekMBA](https://fourweekmba.com/amazon-amzn-paid-4-7-million-shares-for-junglee-1998-now/) - FourWeekMBA (2027-01-01)؛ المقال اتقرا، جزء منه

### أشباه الموصلات

**NVDA** Nvidia
- **NEW** [Nvidia (NVDA) vs AMD: $10,000 of 2021 Is $45,850 vs $32,409 - FourWeekMBA](https://fourweekmba.com/nvidia-vs-amd-10000-dollars-2021-vs-now/) - FourWeekMBA (2027-01-01)؛ المقال اتقرا، جزء منه
- **NEW** [Where did Jensen Huang's $126 million Nvidia stock donation go? His foundation and a donor-advised fund - Nacionale](https://news.google.com/rss/articles/CBMixgFBVV95cUxPVkFCdk5NbGhvSlZSVWJZVkhyZmJEdm9yTTVlUHFNNE1kcVNVS3M3SkNPTUt3cm55VWN5X0t5em5YSkFOQ09ISlA1TVJoZ01yY1dEMUxQa01FR242R0M2UlozR1loQWh3bEgtR3VPVGR2VW5iQk9DMWRqMXQ3cjlJU2Jtc2pzU0J2QmlYZUdPRGE4QmZpWlRxTVpFZ0pJeThVb2QxM2ZYYzFhX0VRdUJoVHNmYmt1RVFJQ0pVLTVUVmhSN0NPalE?oc=5) - Nacionale (2027-01-01)؛ العنوان بس

### Software

**MSFT** Microsoft
- **NEW** [Microsoft Launches MAI Cyber 2 Flash for Security - JournalArta](https://news.google.com/rss/articles/CBMilgFBVV95cUxOREFpWFFNT0hCcklXUlJOVTN4blNBVXBZM0FwYjJhRUVuVE12dlp2SmVHTHFKcVNRWGdSai1zTzllUUoxdVlFSHFWZVctZFEyc20zb2c5OEJoU2FsalJ0eUR6cGVYUk1RZ2UtY3JfSUliNHBoM2h2M0xMT2k3T2JMQnE3bFhxTnJwTmVaVm9PMTRXczJMR1E?oc=5) - JournalArta (2027-01-01)؛ العنوان بس
- **NEW** [Microsoft Shares Decline Amid Sector Caution and Capital Expenditure Concerns - 재경일보](https://news.google.com/rss/articles/CBMiYkFVX3lxTE5hSWZacGstQW8wX1ZhXzVoVFhfeXlQWTVKZHB4VDY3RGFnSjNTZjFzZDFXSFNxc04yclp6V0ZoMGdHN1E1Y2FKMm9BRW1vUXpCZ2MxMlBEY2lGWXh4RXp6OU1n?oc=5) - 재경일보 (2027-01-01)؛ العنوان بس

متابعة الشركات: 10 شركة، 21 خبر، متخزنة من آخر فحص، 0 نداء موديل.

## التجارب

| النسخة | الافتراضات | صفقات | نسبة الإصابة | Brier | متوسط العائد | «Status» |
| --- | --- | --- | --- | --- | --- | «---» |
| امشي ورا السعر (خط الأساس) | المرشح المفضل بتاع السوق نفسه | 8 | 62.5% | 0.2548 | -6.4% | «baseline» |
| النسخة v1-current: القواعد الحالية | الميزة >= 0.06 | 0 | مفيش صفقات | مش متقيّم | مش متقيّم | «active» |

النسخة بتتقدم بس لو غلبت النشطة على نفس الأسواق المحلولة، بـ 0.01 نقطة Brier على الأقل، وبـ 20 صفقة على الأقل على الناحيتين. والنسخة اللي تخسر بتتقاعد وبتتسمى هنا؛ مفيش حاجة بتتشال في الهدوم.

تكلفة السجل لحد دلوقتي: 3804 نداء موديل و28063 ثانية على 151 تشغيل مقابل 3 اكتشاف - 1268.0 نداء و9354.3 ثانية لكل اكتشاف.

## اللي اتشال

اتشالوا بعد احتمال من الموديل: 120. اتحلوا من ساعتها: 8.

على 8 صفوف محلولة كان ليها سعر سوق نقارن بيه: Brier البوت 0.2529، Brier السوق 0.2548. البوت كان أقرب من السعر في 5 منهم.

الصفوف اللي اتشالت مكانتش أحسن من سعر السوق، فالحجّة دي البوابات مكانتش بترمي ميزة.

- الميزة صغيرة بعد الرسوم: 6 صفوف محلولة، البوت أقرب من السعر في 4 من 6.
- مفيش سبب إن السوق غلط: 2 صفوف محلولة، البوت أقرب من السعر في 1 من 2.

دي عينة صغيرة لحد ما تبقى مش صغيرة. موجودة هنا علشان البوابات تتحكم على النتايج مش على شكلها المرتب.

## سجل القياس

كل جهة خدتها المرحلة العميقة وعدّت حد الاختيار، متسجلة مهما كان التشغيل قرر عنها. كده الميزة بتتقاس، ومفيش حاجة هنا اختيار: رسالته والصفحة بيقروا الاختيارات بس. كل قيد محتفظ بالسعر اللي اتاخد عليه وبالربح اللي السعر ده دفع، بنسبة من اللي الجهة كلفته.

75 صف: 72 مفتوح، 3 اتحسم. صح 1 من 3 (33%)، Brier 0.5397 مقابل 0.4209 للسعر، متوسط العائد -100.0% للجهة.
- 11 سوق البوت غيّر جهتهم من ساعة ما اتسجلوا. كل واحد لسه قياس واحد: القيد بيتحسب على الجهة اللي هو عليها دلوقتي، والجهة والاحتمال اللي كان عليه محفوظين جنبها.
كل قيد جهة واحدة اتاخدت وبتتحسب لما تحل. مفيش حاجة هنا مركز ومفيش حاجة بتتحط.

بالترتيب: متوسطة 1/2 = 50% (-100.0% للجهة)، عالية 0/1 = 0% (-100.0% للجهة)

بالمجال: كريبتو 0/2 = 0% (-100.0% للجهة)، جيوسياسة 1/1 = 100%

## البوابات اللي بتشتغل

الشيل على آخر 48 تشغيل:

- الخبر متسعّر خلاص: 636
- الموديل مالوش رأي: 412
- الميزة صغيرة بعد الرسوم: 151
- البحث عن الأخبار فشل (حد استخدام أو شبكة): 99
- الفرق بين الشراء والبيع واسع: 86
- الصياغتين اختلفوا على الجهة: 49
- مفيش سبب إن السوق غلط: 45
- مفيش أخبار: 44
- تقدير أعمى من غير سبب بتاريخ: 43
- القواعد غامضة أوي على إنها تحسم السؤال: 37
- مفيش مقال اتقرأ: 32
- التلات عينات افرقتوا أكتر من 10 نقطة: 24
- الفحص المضاد كسر الفكرة: 22
- بعيد عن السوق أكتر من إننا نرشحه: 15
- تاريخ السؤال بيخالف تاريخ الحل: 11
- دفتر الأوردرات مش قادر يملا الستيك: 10
- الصياغة التانية اتفقت بس جت تحت الحد: 10
- 115 استبعاد ببوابات النسخة دي ماعندهاش خلاص مش موجودين في الجدول ده: دول تاريخ، مش فلاتر.

اختيارات اتعملت في نفس ال48 تشغيل: 3.

مش بوابات: مزوّد الموديل مردّش 50 مرة. دي تشغيلات معرفتش تسأل الموديل، فمفيش مرشح اتقيّم - ومسيبة برة الأرقام فوق بدل ما تتعد كفلتر.

بوابات لسه ماشتغلتش: إجابة الموديل مش صالحة؛ دفتر الأوردرات مش مقروء؛ التقديرين اختلفوا؛ ثقة الموديل واطية؛ السبب بيقول السوق اتحل خلاص؛ مفيش دفتر أوردرات؛ و7 غيرها

بوابة ماشتغلتش مش معناها بوابة ميتة. ممكن تكون السبب إن اقتراح وحش ماتبعتش، والبوابة الهادية مش بتكلف حاجة. الرقم اللي يستاهل المراقبة مش كام مرة البوابة اشتغلت، لكن الاقتراحات اللي عدّت منها صح ولا لأ.

## المعايرة لحد دلوقتي

سجل بوت اقتراحات بوليماركت
اتولد: 2027-01-01 22:31 UTC

اختيارات اتعملت: 2
اتحلوا: 0
لسه مفتوحين: 2
مش قادرين نحكم عليهم: 0 (مفيش نتيجة اتنشرت في 14 يوم من تاريخ الحل؛ مش داخلين في أي درجة تحت)

مفيش اختيار اتحسم لحد دلوقتي، فمفيش نتيجة. سجل القياس اللي فوق اتقيّم على 3 أسواق؛ القسم ده بيقيّم الاختيارات.
ده مش دليل في أي اتجاه. ارجع بعد كام أسبوع.

### سجل البوت نفسه: شغال

0 اقتراح محلول لحد دلوقتي، وده قليل إننا نحكم على السجل بيه. بيتقري من 8.

### المعايرة

أرقام الموديل خام: مفيش تصحيح بيتطبق لحد ما 30 اقتراح يحلوا وفيه 0.

احتمالات الموديل خام. منحنى المعايرة محتاج 30 اقتراح محلول وفيه 0 لحد دلوقتي؛ تركيبه على أقل من كده هيخلي الأرقام تبان أحسن من حقيقتها.

### خط الأساس

السعر على نفس نوع السوق: 0.1238 Brier على 11 سوق محلول كان البوت هيحلله. ده الرقم اللي أي توقع لازم يغلبه.

اقتراحات ورق مفتوحة:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...

سطور لسه بالإنجليزي في التقرير ده: 2. دي متسابة زي ما هي ومتعدّة، ومش بتتشال من غير ما تتقال.
