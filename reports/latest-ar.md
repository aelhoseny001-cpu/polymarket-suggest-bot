# اقتراحات بوليماركت

آخر تحديث: 2027-01-02 10:48 UTC

ورق بس. مفيش أي أوردر اتنفذ.

**مفيش حاجة تستاهل تاخدها في التشغيل ده.** دي الحالة العادية، والأرقام تحت بتقول كل حاجة وقفت فين.
- تسعير حسابي غلط: مفيش، بعد فحص 28 زوج من ناحيتين و85 مجموعة متعددة النتائج.
- الأسواق: 2,100 سوق مفتوح في القايمة، 223 عدّوا الفلاتر الصعبة (114 حدث مختلف بعد ضم 109 سوق مكرر لنفس الحدث)، 28 وصلوا للتحليل الكامل.
- الشركات: 10 شركة متابعة، 14 خبر، من غير تغيير من آخر فحص.
- أقرب حالة: Will Brighton & Hove Albion FC win on 2027-01-02? (وقفت لأن الميزة كانت صغيرة بعد الرسوم).

## تكلفة تأخير تشغيل واحد

البوت بيقرر على سعر ومش قادر ينفذ غير على سعر تاني: الوسيط في السجل 60.5 دقيقة على آخر 23 فترة، بس الحد الأدنى بينطّي أي تشغيل مجدول جوه 720 دقيقة من اللي قبله، فالتأخير محسوب على 120 دقيقة. على 12 سوق بص لهم، و3,180 نافذة 120 دقيقة في مسارات أسعارهم، سعر YES اتحرك بوسيط 0.0 نقطة في 120 دقيقة، واتحرك 6 نقاط على الأقل - اللي هو الحد الأدنى للميزة - في 15 من 3,180 (0.5%).

الانحراف ده مش خسارة - بيجي في الاتجاهين - بس ده الغلط اللي بيدفعه أي إعادة تشغيل لما تملا التشغيل متأخر بدل سعر القرار، وهو حجم الغلطة لما الميزة تبقى رفيعة. ولما المسار ما يوصلش لبعيد كده، التنفيذ بيبقى على سعر القرار والصفقة بتتحسب مش قابلة للقياس.

- مسارات أسعار متخزنة: 12 (متطلوبة بنطاق 1 يوم كل 300 ثانية، ومضموعة تشغيل ورا تشغيل فكل واحد بيرجع لأول جلب للسوق ده: من 23.9 لـ 109.7 ساعة هنا، 1 من 12 اتقلّوا لنقطة كل 600 ثانية، والباقي متساب على 300 ثانية زي ما اتجابوا)
- مسارات اتجابت التشغيل ده: 12
- مسارات سعر فيها خرم: 2 من 12 (أكبرهم 60.8 ساعة) - وقفة كان ممكن تحصل جواهم

الاختبار الرجعي مش بيخلي نسبة الإصابة تزيد. بيقدر يقول أي قاعدة كانت هتعمل أحسن على البيانات اللي في السجل، وممكن يتحاكى على البيانات دي نفسها.

## تسعير حسابي غلط

دي مش محتاجة رأي في المستقبل. لو مجموعة نتايج لازم تدفع $1 بالظبط اشتريت بأقل من $1 بعد الرسوم، المكسب حسابي. ولسه ورق بس: مفيش حاجة بتتشرى هنا.

مفيش ولا واحد في الدورة دي. اتفحص 28 زوج من الجهتين و85 مجموعة متعددة النتائج، واتسعّر 0 منهم على الأسعار الحقيقية.

## التشغيل ده
- بدأ: 2027-01-02 10:35 UTC
- التشغيل اللي قبله خلص: 2027-01-02 08:53 UTC (قبل ده بـ 102 دقيقة)
- تليجرام: اتبعت.
- أسواق مفتوحة في القايمة: 2100
- أسواق عدّت الفلاتر الصعبة: 223
- صحة فيد الأسواق: تمام (2100 من 2100 سوق مظبوط)
- أسواق مكررة لنفس الحدث: 109
- أسواق اتاختارت للتحليل العميق: 47
- أسواق وصلت للتحليل العميق: 28
- نوافذ الحل: 26 سوق فاضل لهم أقل من 48 ساعة للحل؛ 15 منهم وصلوا التحليل العميق (22 اتضافوا للمخزون عشان يوصلوا)
- نداءات موديل اتصرفت: 70 (الحد 890)
- أسواق حللتها المرحلة العميقة: 24 (الحد 110)
- خبر بتاريخ مقابل سبب بتاريخ: 24 سطر في المرحلة العميقة كان ليهم خبر بتاريخ، و2 منهم ذكروا حدث بتاريخ؛ و0 مكانش ليهم خبر، و0 منهم ذكروا حدث بتاريخ برضه.
- اختيارات اتاخدت: 0
- مسار القياس: 10 جهة اتسعّرت، 10 جوه نطاق 15-85، 5 عند فرق 6 نقطة، 3 عند ميزة 6 نقطة، 3 اتسجلوا
- البعد عن السعر: مرحلة الدفعة 11.1 نقطة في المتوسط على 11 سوق، والمرحلة العميقة 6.7 على 11 من 24 وصلوا للتحليل العميق
- مكان التقدير الأعمى، بالمجل (مرحلة الدفعة، محفوظ على التشغيلات): رياضة 134 سوق، 12.2 نقطة في المتوسط؛ أخرى 89 سوق، 18.7 نقطة في المتوسط؛ جيوسياسة 33 سوق، 20.0 نقطة في المتوسط؛ كريبتو 31 سوق، 26.5 نقطة في المتوسط؛ سياسة وانتخابات 14 سوق، 15.8 نقطة في المتوسط؛ شركات وأرباح 12 سوق، 16.7 نقطة في المتوسط؛ اقتصاد والفيدرالي 5 سوق، 26.7 نقطة في المتوسط
- ثبات التقدير من آخر تشغيل: الدفعة 321 سوق، الوسيط 5.0 نقطة (الأسوأ 57.1)؛ العميق 3 سوق، الوسيط 1.1 نقطة (الأسوأ 2.1)
- بعد التحليل العميق عن السعر: الوسيط 8.4 نقطة على 11 سوق السعر كان في البرومبت بتاعهم؛ بعد تدقيق الأدلة 7.0 نقطة، و0% منهم أبعد من 25 نقطة. مقاس على fallback-5 مش الأساسي: الأساسي رفض الدورة دي، فالرقم ده مش قابل للمقارنة برقم مقاس عليه.
- انحياز التقدير، مرحلة الدفعة: 1454 صف، متوسط البعد 21.3 نقطة قبل التصحيح و17.3 بعده، و80% عدّوا حد 6 نقطة قبل و81% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.161 + 0.444 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- انحياز التقدير، المرحلة العميقة: 345 صف، متوسط البعد 11.2 نقطة قبل التصحيح و10.6 بعده، و54% عدّوا حد 6 نقطة قبل و61% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.060 + 0.795 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- ملفات مرفقة: markets-en.csv, markets-ar.csv

## عينة المعايرة

- قاعدة العينة: كل سوق المرحلة العميقة جاوبت عليه وكان ليه سعر، وزوّد عليها لحد 100 سوق متسعّر في الدفعة الأقرب للحل، سطر واحد لكل سوق في كل دورة. العينة بطبيعتها متحيّزة لأسواق بتحل قريب، فالرقام دي بتوصف الأسواق القريبة أكتر من الفيد كله.
- متخزن دلوقتي: 1467 صف على 253 سوق مستنيين الحل؛ 0 صف انتهت صلاحيتهم من غير تقييم من بداية السجل (أقدم من 7 يوم).
- اتقيّموا: 6 سوق، 40 صف.
- قليلين إننا نقرأهم: 6 سوق اتقيّم، ومحتاجين 30 قبل ما الرقم يقول أي حاجة.
- بصمة برومبت المرحلة العميقة: 4b739c199bab
- مزوّد الموديل: fallback-5 (gemini-3.5-flash-lite)، لأن الأساسي رفض
- مزوّد المرحلة العميقة: «fallback (gemini-3.5-flash-lite)» 10 نداء، «fallback-4 (gemini-3.5-flash-lite)» 9 نداء، «fallback-5 (gemini-3.5-flash-lite)» 9 نداء، «fallback-2 (gemini-3.5-flash-lite)» 8 نداء، «fallback-3 (gemini-3.5-flash-lite)» 8 نداء، «groq (openai/gpt-oss-120b)» 6 نداء، «groq-2 (qwen/qwen3.8-27b)» 4 نداء
- المفاتيح المجانية اتحدّت 1 مرة في المرحلة العميقة؛ وكل مرة المفتاح برد دقيقة ورجع.
- انتظار المرحلة العميقة: 23 ثانية انتظار لمفتاح مجاني بيبرد.
- حد الطبقة المجانية: openrouter قال «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c»، openrouter-2 قال «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c»، groq قال «Rate limit reached for model `openai/gpt-oss-120b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on tokens per minute (TPM): Limit 8»، groq-2 قال «Rate limit reached for model `qwen/qwen3.8-27b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on input tokens per minute (ITPM): Lim»
- مفاتيح الموديل النهارده: fallback 75/450، fallback-2 74/450، fallback-3 74/450، fallback-4 73/450، fallback-5 59/450

الأسواق اللي عدّت الفلاتر، بالمجل: أخرى 42، جيوسياسة 26، سياسة وانتخابات 16، شركات وأرباح 10، رياضة 9، كريبتو 7، اقتصاد والفيدرالي 4 (أخرى 42 من 114، 37%)
كل السوق، بالمجل: أخرى 740، رياضة 524، سياسة وانتخابات 234، جيوسياسة 224، كريبتو 184، شركات وأرباح 121، اقتصاد والفيدرالي 73 (أخرى 740 من 2100، 35%)

فين الباقي راح:
- القواعد مش بتحدد السؤال: 1
- مفيش أخبار تنفع: 3
- البحث عن الأخبار فشل: 0
- الخبر متسعّر خلاص: 13
- الفرق بين الشراء والبيع واسع: 2
- مفيش دفتر أوردرات: 0
- دفتر الأوردرات مش مقروء: 0
- مفيش مقال اتقرأ: 4
- الموديل مالوش رأي: 11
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
- الصياغتين اختلفوا على الجهة: 3
- الصياغة التانية اتفقت بس جت تحت الحد: 0
- القواعد مش مقروءة بثقة: 0
- مفيش سبب إن السوق غلط: 1
- الفحص المضاد كسر الفكرة: 0
- الميزة صغيرة بعد الرسوم: 7
- دفتر الأوردرات مش قادر يملا الستيك: 0
- التنفيذ هيعدّي الحد: 0

مش بوابات: مزوّد الموديل مردّش 2. الأسواق دي ماتحكمش عليها، فهي مش فلاتر.

110 من الأسواق دي عدّت الفلاتر ومش دخلت الترتيب الدورة دي: البولة هي أعلى الترتيب، فالسطور اللي فوق مش بتوصل لعدد الفلاتر.

الجدول بيعد كل سوق التشغيل حكم عليه. الملف سايب برّه 11 سوق تقديرهم كان جوه 6 نقط من السعر، فعدّ صفوفه مش هيطابق الجدول ده.

إجابات الموديل التشغيل ده جت من المزوّد البديل (gemini-3.5-flash-lite). الأساسي معرفناش نوصل له، فده موديل مختلف عن اللي البرومبتات اتكتبت له.

ملاحظات التشغيل:
- سانتيمنت: محفوظ من 2027-01-01 13:51 UTC (عمره 21 ساعة)؛ مفيش نداء اتعمل في التشغيل ده.
- مرحلة الدفعة سعّرت 400 من 907 سوق ظاهر: اللي بيحسم أقرب الأول، وبعدهم أكتر الكتب حركة.
- تقديرات الدفعة: 390 من 400 سوق رجعوا برقم في 16 دفعة (أكبر 25، 259 ثانية وقت موديل، 7 من غير إجابة، 0 معرفش نسأل عليه، 3 من غير رأي). وفشلت دفعات: 2 («the answer was cut off before the array closed»).
- الدورة دي جت بعد 102 دقيقة من اللي قبلها، جوّه أرضية الـ720 دقيقة، لأن 26 سوق في السوق كله عدّوا نافذة حل من ساعة الدورة اللي قبلها. الدورة دي سجّلتهم.
- 8 سوق أحدث خبر عندهم كان أقدم من نافذة التفاعل (6 ساعة): حركة السعر جت متأخرة عن إنها تكون رد فعل عليه، فالخبر اتقري كقديم مش متسعّر، والسوق راح للتحليل العميق.
- برومبت الدفعة مكانش فيه سعر التشغيل ده: كل سوق مرحلة الأهلية سعّرته اتسعّر أعمى، والسعر اتقارن بالإجابة في الكود بعدها.
- برومبت المرحلة العميقة كان فيه السعر التشغيل ده: المرحلة اللي بتقرر الاختيار شافت السوق شايف إيه، ورقمها اتقارن بالسعر ده في الكود بعدها.

## أقرب حالة التشغيل ده

Will Brighton & Hove Albion FC win on 2027-01-02? (رياضة) وقفت هنا: الميزة صغيرة بعد الرسوم.

## أسواق وصلت للترتيب العالي

2 سوق وصلوا المرحلة دي في التشغيل ده. كلهم متسجلين، حتى اللي مبقوش اختيار، مع البوابة اللي وقفتهم.

| السوق | الجهة | سعر السوق | تقدير البوت | الفرق | الميزة بعد الرسوم | لو كسب | وقفت عند |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Brighton & Hove Albion FC win on 2027-01-02?](https://polymarket.com/market/epl-bri-mun-2027-01-02-bri) | YES | 55% | 62% | +7 | +5.4 | +82% | الميزة صغيرة بعد الرسوم |
| [Brighton & Hove Albion FC vs. Manchester United FC: Both Teams to Score](https://polymarket.com/market/epl-bri-mun-2027-01-02-btts) | YES | 65% | 67% | +2 | +1.1 | +54% | الميزة صغيرة بعد الرسوم |

## النتيجة

مفيش حاجة تستاهل تاخدها النهارده.

## الشركات والقطاعات

(الملخصات اللي تحت مكتوبة بالعربي من الموديل اللي قرا الأخبار، ونفس السطر بالإنجليزي في التقرير الإنجليزي. عناوين الأخبار سايبينها زي ما الصحف نشرتها، مش مترجمة.)

(من غير تغيير من 2027-01-02 08:53 UTC، 2 ساعة فاتوا؛ المتابعة بتتحدث كام مرة في اليوم، مش كل تشغيل. علامات NEW تحت من الفحص ده.)

اتفحصت 2027-01-02 08:53 UTC. الجديد من آخر فحص متعلم عليه NEW.

ده مراقب أخبار. بيقول اللي حصل ومعناه للشركة. مش بيتوقع سعر السهم ومش بينفذ أي أوردر.

### عربيات وطاقة

**TSLA** Tesla
- [Tesla Charging Network Logged 68 Million Sessions in Q4, Up 27% - Tesla North](https://news.google.com/rss/articles/CBMigwFBVV95cUxOd2tHYzFwSXpLOUJFQ0l1SlF2d3RTX2JQRUZMWS1Mdmg4RXFjSWpJTnJHV1V3RmxpdnEydmhIWUtNZm1OODcwQ2ZWZThBeDdHSkhfRTZSWXl2Mld6RENRX0V2T2tBUHJoOUJJWXNqVDM3dTFtcUhXeUpGY2NlckY3c0VhSQ?oc=5) - Tesla North (2027-01-02)؛ العنوان بس

### بنوك

**JPM** JPMorgan Chase
- [JPMorgan Chase TCPA Class Action Settlement Checks Mailed - Top Class Actions](https://news.google.com/rss/articles/CBMiuwFBVV95cUxOanp1QXY2QkJHNWdSc1h5M3gwbjR0LWRVaGFZUkxUZDhIZHNXRUpCZVo1UjRVTEZLNkhmRFRGUVpkai1tWE8taWhYZm5UU1pNRnhMUFFCeWg3Ukw3OG9iRXlKbFFMc05wLUVaWHZjT2phZURCREYwd0l1eXNsRzJQSTMzaXExVm1ydVN5bUlEOWtMVzhrcGlfbHJUbHo1dlNsTUZkZzNidkVqZkt2NTEzck1UbVpaLXBPUWZj?oc=5) - Top Class Actions (2027-01-01)؛ العنوان بس

### هاردوير استهلاكي

**AAPL** Apple
- **NEW** [Can Apple stock drift higher without a clear trend for NASDAQ:AAPL by chanceuponatrade - TradingView](https://news.google.com/rss/articles/CBMioAFBVV95cUxQZ1Y3d1FBZTVmaERKcE5pWTQ0YVpvSVNiTGh2clhqNGdURDV0SDdmbHR4UEhhTi1GZ3ZNaHNURUNLaDVXNDBXOFZyYVJ1UU9QQWZNdncxZUk2SmVjZTBNUGEtUktNUWZEay1WYjVsV2N0THQ2OGsxOXp0YjdldnMyMkRNWEF2Vm9HUWg1NXFtdkVhZTVtbnA2NnNIcUFZa1RY?oc=5) - TradingView (2027-01-02)؛ العنوان بس

### طاقة

**XOM** Exxon Mobil
- [The Dow Kicked Out Exxon in 2020 and Verizon in 2026. Both Beat Their Replacements - AOL.com](https://news.google.com/rss/articles/CBMifkFVX3lxTFB1a1pPTkdrVmFlQm1VNGh3Z0VadmtMRl9yUXF1MHMwQTNnVktGUXJ2SjdrZ2FFVEJJT21Md3A1QnVHbllxVGdfRFE1ei0taHVvZTlId0gzckFUbFJ4TlBUVm42WmlKbG91OXJTVnlGNVRxSVRuR2w2SnVkR2wtdw?oc=5) - AOL.com (2027-01-01)؛ العنوان بس

### رعاية صحية

**LLY** Eli Lilly
- [Eli Lilly offers new self-paying Zepbound patie... - Pluang](https://news.google.com/rss/articles/CBMiiwFBVV95cUxOWW1odThvWDBtWTF3YVNFR3NJYUtOWUtvY19MZWpaR3ZudHFFVjhXblVVa1locERoazNuR0hUcFotSUk4M1lsaFVVb0RNd2FUdF8tQTZ0OWpEbnpPMFFNRHlWM3JqYkdXbUlBTzVvaERxVVdoNDdQUU1HcEdHRzk3LXdkMmF0dm5HdS1Z?oc=5) - Pluang (2027-01-01)؛ العنوان بس

### إنترنت وإعلان

**GOOGL** Alphabet
- **NEW** [Kasich-Era Contracts Give Amazon (NASDAQ: AMZN), Meta (NASDAQ: META) And Alphabet (NASDAQ: GOOGL) Decades-Long Ohio Tax Edge Over Rivals - Foreign Policy Journal](https://news.google.com/rss/articles/CBMihgJBVV95cUxNRlhIV1c0aHROUlJ0T3pacHdxcGZBT3ZZdmRqU0hMT0ttV2ZMN0ZUZkhmWmhfcVIyMmF0blpTYVJTVHgxcVY3V2J2bTh6ejRPSVMzc1c4bFNzLURRcjFuT2N3V09QZV80QkxlX0lVLXdtQXZSMTFXRk5pYlBjYThlVUFraXRCR240UzBHbUFIZ2dwUkZnZ2dFeFZ5bVo2SjV4SW5oQ09iQ0NTamloYXRBQ1ZvelcxR3hxTDNkemxoTTgtd216NFkzYXRxVXhJWkFpM1RNbksxU2lhTlJhYTRWZWE3TlFfM1BiSTMyRjVsU0ZydFVvdER2YzR0RU9HNjRPajNCcHVR?oc=5) - Foreign Policy Journal (2027-01-02)؛ العنوان بس

**META** Meta
- **NEW** [Popular Meta Ray-Ban smart glasses are back at their lowest price thanks to Amazon deal - PC Guide](https://www.pcguide.com/deals/popular-meta-ray-ban-smart-glasses-are-back-at-their-lowest-price-thanks-to-amazon-deal/) - PC Guide (2027-01-02)؛ المقال اتقرا
- **NEW** [Key facts: Meta reportedly aids age checks; AI reset after Llama 4; LeCun cites limits - TradingView](https://www.tradingview.com/news/tradingview:fc41072ea9bcb:0-key-facts-meta-reportedly-aids-age-checks-ai-reset-after-llama-4-lecun-cites-limits/) - TradingView (2027-01-02)؛ العنوان بس

### تجزئة وسحابة

**AMZN** Amazon
- [1 Reason to Buy Amazon Stock for the New Year - Yahoo Finance](https://news.google.com/rss/articles/CBMilAFBVV95cUxNVHJGX0dsNG9iUmtSX29ObHd1TEh2NU1HSzcydWx3c1E2WlE2R0NWelBTOHhVbUtyd091ZHlUaEtfQVpITGRrRERMYzQ1RVAxYzVPUGx1alZ6b2JYdVRrRlNCVWtjdDBEYmhYYlVkMUt6LU1tYmwyV3AzUGJteW01Z0tjTnZuME5ZN0Q5VkFCNzhuSTF2?oc=5) - Yahoo Finance (2027-01-01)؛ العنوان بس

### أشباه الموصلات

**NVDA** Nvidia
- **NEW** [Key facts: NVIDIA Blackwell sales to China face ban; commitments disclosed; revenue rose - TradingView](https://www.tradingview.com/news/tradingview:dab3a67c2108c:0-key-facts-nvidia-blackwell-sales-to-china-face-ban-commitments-disclosed-revenue-rose/) - TradingView (2027-01-02)؛ العنوان بس
- **NEW** [2027 Nvidia Forecast Hinges on AI Spending and Margin Recovery - FXEmpire](https://news.google.com/rss/articles/CBMiswFBVV95cUxNbWphaFc5ckJvR2toVG5Zb1FhVG5NcW9QMnNrQW14UFhRRk1YNHBFZzBpbURSUTdoZlNwdkpVRFNIZlFzSlE1a2xINUpwcU11LUl4VGkzYjF3ckFZR0xhVmNnRkFNcURSRGMtS3dhaXdmTkdzZnVtQWk2R2hlc0ctYWJ0SExVMTJQeHprdWFGeTRpWTJDQkt1TEpocjNOUmtqVXFONWNWaGFRbGNUX0g0QVQwWQ?oc=5) - FXEmpire (2027-01-02)؛ العنوان بس

### Software

**MSFT** Microsoft
- **NEW** [Key facts: Microsoft joins NY AI law; extends EEA updates; German PCs run older Windows - TradingView](https://www.tradingview.com/news/tradingview:894c60a17859e:0-key-facts-microsoft-joins-ny-ai-law-extends-eea-updates-german-pcs-run-older-windows/) - TradingView (2027-01-02)؛ العنوان بس
- **NEW** [Dan Ives Says Microsoft Is The ‘Most Underrated’ Big Tech Stock, Sees Shares Soaring Over 53% To $700 - TradingView](https://news.google.com/rss/articles/CBMi7gFBVV95cUxQSkdXTjJCSGxubGZJVTRpR29VZTJSRmlERnljWDdRX01yNWJaWm1vb0EtTHVBUFREb2xmZDBqSEthNTVBUzJac09YUnJfejhuMWtoOWV4V2VaaHQ0RE1PTENPaWZseUg4ZW1LWkJtY3lRTUk5NkxKMkMyMmY1R25Ed2IzeHZLUjdQcGx2NHlQQlRKRWZ5XzRoYnJmOGJiMlByWHFTaUtwREJpSHRKS2RzV3pBdXhZbFpqR3ZraFFOSnJvdGdST1hBN3ZTeUhCbm9CZ0xrdENQTEJsZ0hOS25IMkRjcjlnU2VhZ1VhNnZn?oc=5) - TradingView (2027-01-02)؛ العنوان بس

متابعة الشركات: 10 شركة، 14 خبر، متخزنة من آخر فحص، 0 نداء موديل.

## التجارب

| النسخة | الافتراضات | صفقات | نسبة الإصابة | Brier | متوسط العائد | «Status» |
| --- | --- | --- | --- | --- | --- | «---» |
| امشي ورا السعر (خط الأساس) | المرشح المفضل بتاع السوق نفسه | 2 | 0.0% | 0.6078 | -100.0% | «baseline» |
| النسخة v1-current: القواعد الحالية | الميزة >= 0.06 | 1 | 100.0% | 0.4191 | +257.1% | «active» |

النسخة بتتقدم بس لو غلبت النشطة على نفس الأسواق المحلولة، بـ 0.01 نقطة Brier على الأقل، وبـ 20 صفقة على الأقل على الناحيتين. والنسخة اللي تخسر بتتقاعد وبتتسمى هنا؛ مفيش حاجة بتتشال في الهدوم.

تكلفة السجل لحد دلوقتي: 4228 نداء موديل و34381 ثانية على 155 تشغيل مقابل 3 اكتشاف - 1409.3 نداء و11460.3 ثانية لكل اكتشاف.

## اللي اتشال

اتشالوا بعد احتمال من الموديل: 120. اتحلوا من ساعتها: 2.

على 2 صفوف محلولة كان ليها سعر سوق نقارن بيه: Brier البوت 0.5969، Brier السوق 0.6078. البوت كان أقرب من السعر في 1 منهم.

الصفوف اللي اتشالت كانت في المتوسط متوقعة أحسن من سعر السوق. ده سبب إننا نبص على أنهي بوابة متشددة زيادة، مش سبب نشيل بوابة لوحدها.

- الميزة صغيرة بعد الرسوم: 2 صفوف محلولة، البوت أقرب من السعر في 1 من 2.

دي عينة صغيرة لحد ما تبقى مش صغيرة. موجودة هنا علشان البوابات تتحكم على النتايج مش على شكلها المرتب.

## سجل القياس

كل جهة خدتها المرحلة العميقة وعدّت حد الاختيار، متسجلة مهما كان التشغيل قرر عنها. كده الميزة بتتقاس، ومفيش حاجة هنا اختيار: رسالته والصفحة بيقروا الاختيارات بس. كل قيد محتفظ بالسعر اللي اتاخد عليه وبالربح اللي السعر ده دفع، بنسبة من اللي الجهة كلفته.

87 قيد: 83 مفتوح، 4 محلول. صح 2 من 4 (50%)، Brier 0.4054 مقابل سعر بـ 0.4658، ومتوسط الربح +58.7% للجهة.
- 11 سوق البوت غيّر جهتهم من ساعة ما اتسجلوا. كل واحد لسه قياس واحد: القيد بيتحسب على الجهة اللي هو عليها دلوقتي، والجهة والاحتمال اللي كان عليه محفوظين جنبها.
كل قيد جهة واحدة اتاخدت وبتتحسب لما تحل. مفيش حاجة هنا مركز ومفيش حاجة بتتحط.

بالترتيب: متوسطة 2/3 = 67% (+138.1% للجهة)، عالية 0/1 = 0% (-100.0% للجهة)

بالمجال: كريبتو 0/2 = 0% (-100.0% للجهة)، جيوسياسة 2/2 = 100% (+376.2% للجهة)

## البوابات اللي بتشتغل

الشيل على آخر 48 تشغيل:

- الخبر متسعّر خلاص: 702
- الموديل مالوش رأي: 488
- الميزة صغيرة بعد الرسوم: 200
- الفرق بين الشراء والبيع واسع: 104
- البحث عن الأخبار فشل (حد استخدام أو شبكة): 99
- مفيش أخبار: 55
- الصياغتين اختلفوا على الجهة: 55
- مفيش سبب إن السوق غلط: 47
- مفيش مقال اتقرأ: 47
- تقدير أعمى من غير سبب بتاريخ: 44
- القواعد غامضة أوي على إنها تحسم السؤال: 42
- التلات عينات افرقتوا أكتر من 10 نقطة: 28
- الفحص المضاد كسر الفكرة: 26
- بعيد عن السوق أكتر من إننا نرشحه: 15
- الصياغة التانية اتفقت بس جت تحت الحد: 12
- تاريخ السؤال بيخالف تاريخ الحل: 11
- دفتر الأوردرات مش قادر يملا الستيك: 10
- 115 استبعاد ببوابات النسخة دي ماعندهاش خلاص مش موجودين في الجدول ده: دول تاريخ، مش فلاتر.

اختيارات اتعملت في نفس ال48 تشغيل: 3.

مش بوابات: مزوّد الموديل مردّش 56 مرة. دي تشغيلات معرفتش تسأل الموديل، فمفيش مرشح اتقيّم - ومسيبة برة الأرقام فوق بدل ما تتعد كفلتر.

بوابات لسه ماشتغلتش: إجابة الموديل مش صالحة؛ دفتر الأوردرات مش مقروء؛ التقديرين اختلفوا؛ ثقة الموديل واطية؛ السبب بيقول السوق اتحل خلاص؛ مفيش دفتر أوردرات؛ و7 غيرها

بوابة ماشتغلتش مش معناها بوابة ميتة. ممكن تكون السبب إن اقتراح وحش ماتبعتش، والبوابة الهادية مش بتكلف حاجة. الرقم اللي يستاهل المراقبة مش كام مرة البوابة اشتغلت، لكن الاقتراحات اللي عدّت منها صح ولا لأ.

## المعايرة لحد دلوقتي

سجل بوت اقتراحات بوليماركت
اتولد: 2027-01-02 10:48 UTC

اختيارات اتعملت: 2
اتحلوا: 0
لسه مفتوحين: 2
مش قادرين نحكم عليهم: 0 (مفيش نتيجة اتنشرت في 14 يوم من تاريخ الحل؛ مش داخلين في أي درجة تحت)

مفيش اختيار اتحسم لحد دلوقتي، فمفيش نتيجة. سجل القياس اللي فوق اتقيّم على 4 سوق؛ القسم ده بيقيّم الاختيارات.
ده مش دليل في أي اتجاه. ارجع بعد كام أسبوع.

### سجل البوت نفسه: شغال

0 اقتراح محلول لحد دلوقتي، وده قليل إننا نحكم على السجل بيه. بيتقري من 8.

### المعايرة

أرقام الموديل خام: مفيش تصحيح بيتطبق لحد ما 30 اقتراح يحلوا وفيه 0.

احتمالات الموديل خام. منحنى المعايرة محتاج 30 اقتراح محلول وفيه 0 لحد دلوقتي؛ تركيبه على أقل من كده هيخلي الأرقام تبان أحسن من حقيقتها.

### خط الأساس

السعر على نفس نوع السوق: 0.1709 Brier على 12 سوق محلول كان البوت هيحلله. ده الرقم اللي أي توقع لازم يغلبه.

اقتراحات ورق مفتوحة:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
