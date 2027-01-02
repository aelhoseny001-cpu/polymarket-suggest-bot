# اقتراحات بوليماركت

آخر تحديث: 2027-01-02 12:57 UTC

ورق بس. مفيش أي أوردر اتنفذ.

**مفيش حاجة تستاهل تاخدها في التشغيل ده.** دي الحالة العادية، والأرقام تحت بتقول كل حاجة وقفت فين.
- تسعير حسابي غلط: مفيش، بعد فحص 33 زوج من ناحيتين و83 مجموعة متعددة النتائج.
- الأسواق: 2,096 سوق مفتوح في القايمة، 182 عدّوا الفلاتر الصعبة (83 حدث مختلف بعد ضم 99 سوق مكرر لنفس الحدث)، 33 وصلوا للتحليل الكامل.
- الشركات: 10 شركة متابعة، 17 خبر، 14 خبر جديد من آخر فحص.
- أقرب حالة: Will SS Lazio win on 2027-01-02? (وقفت لأن الميزة كانت صغيرة بعد الرسوم).

## تكلفة تأخير تشغيل واحد

البوت بيقرر على سعر ومش قادر ينفذ غير على سعر تاني: الوسيط في السجل 62.1 دقيقة على آخر 23 فترة، بس الحد الأدنى بينطّي أي تشغيل مجدول جوه 720 دقيقة من اللي قبله، فالتأخير محسوب على 120 دقيقة. على 12 سوق بص لهم، و3,180 نافذة 120 دقيقة في مسارات أسعارهم، سعر YES اتحرك بوسيط 0.0 نقطة في 120 دقيقة، واتحرك 6 نقاط على الأقل - اللي هو الحد الأدنى للميزة - في 0 من 3,180 (0.0%).

الانحراف ده مش خسارة - بيجي في الاتجاهين - بس ده الغلط اللي بيدفعه أي إعادة تشغيل لما تملا التشغيل متأخر بدل سعر القرار، وهو حجم الغلطة لما الميزة تبقى رفيعة. ولما المسار ما يوصلش لبعيد كده، التنفيذ بيبقى على سعر القرار والصفقة بتتحسب مش قابلة للقياس.

- مسارات أسعار متخزنة: 12 (متطلوبة بنطاق 1 يوم كل 300 ثانية، ومضموعة تشغيل ورا تشغيل فكل واحد بيرجع لأول جلب للسوق ده: من 23.9 لـ 109.7 ساعة هنا، 1 من 12 اتقلّوا لنقطة كل 600 ثانية، والباقي متساب على 300 ثانية زي ما اتجابوا)
- مسارات اتجابت التشغيل ده: 12
- مسارات سعر فيها خرم: 2 من 12 (أكبرهم 60.8 ساعة) - وقفة كان ممكن تحصل جواهم

الاختبار الرجعي مش بيخلي نسبة الإصابة تزيد. بيقدر يقول أي قاعدة كانت هتعمل أحسن على البيانات اللي في السجل، وممكن يتحاكى على البيانات دي نفسها.

## تسعير حسابي غلط

دي مش محتاجة رأي في المستقبل. لو مجموعة نتايج لازم تدفع $1 بالظبط اشتريت بأقل من $1 بعد الرسوم، المكسب حسابي. ولسه ورق بس: مفيش حاجة بتتشرى هنا.

مفيش ولا واحد في الدورة دي. اتفحص 33 زوج من الجهتين و83 مجموعة متعددة النتائج، واتسعّر 0 منهم على الأسعار الحقيقية.

## التشغيل ده
- بدأ: 2027-01-02 12:46 UTC
- التشغيل اللي قبله خلص: 2027-01-02 10:48 UTC (قبل ده بـ 117 دقيقة)
- تليجرام: اتبعت.
- أسواق مفتوحة في القايمة: 2096
- أسواق عدّت الفلاتر الصعبة: 182
- صحة فيد الأسواق: تمام (2096 من 2096 سوق مظبوط)
- أسواق مكررة لنفس الحدث: 99
- أسواق اتاختارت للتحليل العميق: 44
- أسواق وصلت للتحليل العميق: 33
- نوافذ الحل: 34 سوق فاضل لهم أقل من 48 ساعة للحل؛ 26 منهم وصلوا التحليل العميق (33 اتضافوا للمخزون عشان يوصلوا)
- نداءات موديل اتصرفت: 115 (الحد 890)
- أسواق حللتها المرحلة العميقة: 30 (الحد 110)
- خبر بتاريخ مقابل سبب بتاريخ: 30 سطر في المرحلة العميقة كان ليهم خبر بتاريخ، و6 منهم ذكروا حدث بتاريخ؛ و0 مكانش ليهم خبر، و0 منهم ذكروا حدث بتاريخ برضه.
- اختيارات اتاخدت: 0
- مسار القياس: 21 جهة اتسعّرت، 21 جوه نطاق 15-85، 8 عند فرق 6 نقطة، 6 عند ميزة 6 نقطة، 2 اتسجلوا
- البعد عن السعر: مرحلة الدفعة 13.5 نقطة في المتوسط على 22 سوق، والمرحلة العميقة 6.4 على 22 من 30 وصلوا للتحليل العميق
- مكان التقدير الأعمى، بالمجل (مرحلة الدفعة، محفوظ على التشغيلات): رياضة 141 سوق، 12.5 نقطة في المتوسط؛ أخرى 92 سوق، 18.7 نقطة في المتوسط؛ جيوسياسة 33 سوق، 20.0 نقطة في المتوسط؛ كريبتو 31 سوق، 26.5 نقطة في المتوسط؛ سياسة وانتخابات 14 سوق، 15.8 نقطة في المتوسط؛ شركات وأرباح 12 سوق، 16.7 نقطة في المتوسط؛ اقتصاد والفيدرالي 5 سوق، 26.7 نقطة في المتوسط
- ثبات التقدير من آخر تشغيل: الدفعة 319 سوق، الوسيط 4.0 نقطة (الأسوأ 66.7)؛ العميق 4 سوق، الوسيط 1.0 نقطة (الأسوأ 7.0)
- بعد التحليل العميق عن السعر: الوسيط 6.6 نقطة على 22 سوق السعر كان في البرومبت بتاعهم؛ بعد تدقيق الأدلة 4.8 نقطة، و5% منهم أبعد من 25 نقطة. مقاس على المزوّد الاحتياطي مش الأساسي: الأساسي رفض الدورة دي، فالرقم ده مش قابل للمقارنة برقم مقاس عليه.
- انحياز التقدير، مرحلة الدفعة: 1465 صف، متوسط البعد 21.3 نقطة قبل التصحيح و17.3 بعده، و80% عدّوا حد 6 نقطة قبل و81% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.161 + 0.444 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- انحياز التقدير، المرحلة العميقة: 350 صف، متوسط البعد 11.2 نقطة قبل التصحيح و10.6 بعده، و53% عدّوا حد 6 نقطة قبل و60% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.063 + 0.790 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- العربي اتسأل تاني على 20 سوق: 19 رجعوا بالعربي، و1 لأ
- ملفات مرفقة: markets-en.csv, markets-ar.csv

## عينة المعايرة

- قاعدة العينة: كل سوق المرحلة العميقة جاوبت عليه وكان ليه سعر، وزوّد عليها لحد 100 سوق متسعّر في الدفعة الأقرب للحل، سطر واحد لكل سوق في كل دورة. العينة بطبيعتها متحيّزة لأسواق بتحل قريب، فالرقام دي بتوصف الأسواق القريبة أكتر من الفيد كله.
- متخزن دلوقتي: 1478 صف على 254 سوق مستنيين الحل؛ 0 صف انتهت صلاحيتهم من غير تقييم من بداية السجل (أقدم من 7 يوم).
- اتقيّموا: 6 سوق، 40 صف.
- قليلين إننا نقرأهم: 6 سوق اتقيّم، ومحتاجين 30 قبل ما الرقم يقول أي حاجة.
- بصمة برومبت المرحلة العميقة: 040f6e66a756
- المزوّد: احتياطي (gemini-3.5-flash-lite)، لأن الأساسي رفض
- مزوّد المرحلة العميقة: «fallback-5 (gemini-3.5-flash-lite)» 15 نداء، «fallback-3 (gemini-3.5-flash-lite)» 14 نداء، «fallback-4 (gemini-3.5-flash-lite)» 14 نداء، «fallback (gemini-3.5-flash-lite)» 13 نداء، «fallback-2 (gemini-3.5-flash-lite)» 13 نداء، «groq (openai/gpt-oss-120b)» 8 نداء، «groq-2 (qwen/qwen3.8-27b)» 1 نداء
- المفاتيح المجانية اتحدّت 4 مرة في المرحلة العميقة؛ وكل مرة المفتاح برد دقيقة ورجع.
- انتظار المرحلة العميقة: 48 ثانية انتظار لمفتاح مجاني بيبرد.
- البرومبت الأخف على نفس 6 أسواق: أعطى رقمًا في 0 مقابل 6 للبرومبت الحالي؛ اتفقا على الاتجاه في 0 واختلفا في 0؛ وذكر حدثًا بتاريخ في 0 مقابل 0.
- حد الطبقة المجانية: openrouter قال «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c»، openrouter-2 قال «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c»، groq قال «Rate limit reached for model `openai/gpt-oss-120b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on tokens per minute (TPM): Limit 8»، groq-2 قال «Request too large for model `qwen/qwen3.8-27b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on output tokens per minute (OTPM): Lim»
- مفاتيح الموديل النهارده: fallback 99/450، fallback-2 97/450، fallback-3 97/450، fallback-4 96/450، fallback-5 82/450

الأسواق اللي عدّت الفلاتر، بالمجل: أخرى 22، جيوسياسة 21، سياسة وانتخابات 15، رياضة 8، كريبتو 8، شركات وأرباح 6، اقتصاد والفيدرالي 3 (أخرى 22 من 83، 27%)
كل السوق، بالمجل: أخرى 734، رياضة 558، سياسة وانتخابات 223، جيوسياسة 218، كريبتو 185، شركات وأرباح 109، اقتصاد والفيدرالي 69 (أخرى 734 من 2096، 35%)

فين الباقي راح:
- القواعد مش بتحدد السؤال: 0
- مفيش أخبار تنفع: 1
- البحث عن الأخبار فشل: 0
- الخبر متسعّر خلاص: 8
- الفرق بين الشراء والبيع واسع: 2
- مفيش دفتر أوردرات: 0
- دفتر الأوردرات مش مقروء: 0
- مفيش مقال اتقرأ: 3
- الموديل مالوش رأي: 8
- إجابة الموديل مش صالحة: 0
- ثقة الموديل واطية: 0
- مزوّد الموديل مردّش: 0
- مفيش مفتاح موديل متظبط: 0
- سجل البوت نفسه وقفه: 0
- تقدير أعمى من غير سبب بتاريخ: 1
- مفيش خبر بتاريخ نحكم بيه: 0
- بعيد عن السوق أكتر من إننا نرشحه: 0
- السبب بيقول السوق اتحل خلاص: 0
- التقدير اتحرك أكتر من 25 نقطة من آخر تشغيل: 0
- التقديرين اختلفوا: 0
- الصياغتين اختلفوا على الجهة: 4
- الصياغة التانية اتفقت بس جت تحت الحد: 1
- القواعد مش مقروءة بثقة: 0
- مفيش سبب إن السوق غلط: 1
- الفحص المضاد كسر الفكرة: 0
- الميزة صغيرة بعد الرسوم: 15
- دفتر الأوردرات مش قادر يملا الستيك: 0
- التنفيذ هيعدّي الحد: 0

100 من الأسواق دي عدّت الفلاتر ومش دخلت الترتيب الدورة دي: البولة هي أعلى الترتيب، فالسطور اللي فوق مش بتوصل لعدد الفلاتر.

الجدول بيعد كل سوق التشغيل حكم عليه. الملف سايب برّه 5 سوق تقديرهم كان جوه 6 نقط من السعر، فعدّ صفوفه مش هيطابق الجدول ده.

إجابات الموديل التشغيل ده جت من المزوّد البديل (gemini-3.5-flash-lite). الأساسي مكانش متاح، فده موديل مختلف عن اللي البرومبتات اتكتبت له.

ملاحظات التشغيل:
- سانتيمنت: محفوظ من 2027-01-01 13:51 UTC (عمره 23 ساعة)؛ مفيش نداء اتعمل في التشغيل ده.
- مرحلة الدفعة سعّرت 400 من 835 سوق ظاهر: اللي بيحسم أقرب الأول، وبعدهم أكتر الكتب حركة.
- تقديرات الدفعة: 396 من 400 سوق رجعوا برقم في 16 دفعة (أكبر 25، 150 ثانية وقت موديل، 0 من غير إجابة، 0 معرفش نسأل عليه، 4 من غير رأي).
- الدورة دي جت بعد 117 دقيقة من اللي قبلها، جوّه أرضية الـ720 دقيقة، لأن 34 سوق في السوق كله عدّوا نافذة حل من ساعة الدورة اللي قبلها. الدورة دي سجّلتهم.
- 5 سوق أحدث خبر عندهم كان أقدم من نافذة التفاعل (6 ساعة): حركة السعر جت متأخرة عن إنها تكون رد فعل عليه، فالخبر اتقري كقديم مش متسعّر، والسوق راح للتحليل العميق.
- برومبت الدفعة مكانش فيه سعر التشغيل ده: كل سوق مرحلة الأهلية سعّرته اتسعّر أعمى، والسعر اتقارن بالإجابة في الكود بعدها.
- برومبت المرحلة العميقة كان فيه السعر التشغيل ده: المرحلة اللي بتقرر الاختيار شافت السوق شايف إيه، ورقمها اتقارن بالسعر ده في الكود بعدها.

## أقرب حالة التشغيل ده

Will SS Lazio win on 2027-01-02? (رياضة) وقفت هنا: الميزة صغيرة بعد الرسوم.

## أسواق وصلت للترتيب العالي

8 سوق وصلوا المرحلة دي في التشغيل ده. كلهم متسجلين، حتى اللي مبقوش اختيار، مع البوابة اللي وقفتهم.

| السوق | الجهة | سعر السوق | تقدير البوت | الفرق | الميزة بعد الرسوم | لو كسب | وقفت عند |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will SS Lazio win on 2027-01-02?](https://polymarket.com/market/sea-fio-laz-2027-01-02-laz) | YES | 49% | 56% | +7 | +5.6 | +104% | الميزة صغيرة بعد الرسوم |
| [Will ACF Fiorentina win on 2027-01-02?](https://polymarket.com/market/sea-fio-laz-2027-01-02-fio) | NO | 74% | 81% | +7 | +5.7 | +35% | الميزة صغيرة بعد الرسوم |
| [Will Sunderland AFC vs. Hull City AFC end in a draw?](https://polymarket.com/market/epl-sun-hul-2027-01-02-draw) | NO | 70% | 72% | +2 | +0.8 | +43% | الميزة صغيرة بعد الرسوم |
| [Will Brentford FC win on 2027-01-02?](https://polymarket.com/market/epl-bre-cry-2027-01-02-bre) | YES | 63% | 65% | +2 | +0.6 | +59% | الميزة صغيرة بعد الرسوم |
| [Will Levante UD vs. Valencia CF end in a draw?](https://polymarket.com/market/lal-lev-val-2027-01-02-draw) | NO | 71% | 75% | +4 | +3.0 | +41% | الميزة صغيرة بعد الرسوم |
| [Exact Score: Sunderland AFC 1 - 0 Hull City AFC?](https://polymarket.com/market/epl-sun-hul-2027-01-02-exact-score-1-0) | NO | 85% | 91% | +6 | +5.2 | +18% | الميزة صغيرة بعد الرسوم |
| [Exact Score: Arsenal FC 2 - 0 Ipswich Town FC?](https://polymarket.com/market/epl-ars-ips-2027-01-02-exact-score-2-0) | NO | 85% | 91% | +6 | +5.2 | +18% | الميزة صغيرة بعد الرسوم |
| [Will the San Francisco 49ers win the 2027 NFL league championship?](https://polymarket.com/market/will-the-san-francisco-49ers-win-the-2027-nfl-league-championship) | NO | 72% | 75% | +3 | +2.1 | +38% | الميزة صغيرة بعد الرسوم |

## النتيجة

مفيش حاجة تستاهل تاخدها النهارده.

## الشركات والقطاعات

(الملخصات اللي تحت مكتوبة بالعربي من الموديل اللي قرا الأخبار، ونفس السطر بالإنجليزي في التقرير الإنجليزي. عناوين الأخبار سايبينها زي ما الصحف نشرتها، مش مترجمة.)

اتفحصت 2027-01-02 12:56 UTC. الجديد من آخر فحص متعلم عليه NEW.

ده مراقب أخبار. بيقول اللي حصل ومعناه للشركة. مش بيتوقع سعر السهم ومش بينفذ أي أوردر.

### عربيات وطاقة

**TSLA** Tesla
- **NEW** [Tesla Optimus robots playing soccer are not humans in costumes, Musk explains the AI architecture, more - Tesla Oracle](https://www.teslaoracle.com/2027/01/02/tesla-optimus-robots-playing-soccer-are-not-humans-in-costumes-musk-explains-the-ai-architecture-more/) - Tesla Oracle (2027-01-02)؛ المقال اتقرا
- **NEW** [Tesla, Inc. (TSLA) Options Chain - Yahoo Finance - Yahoo! Finance Canada](https://news.google.com/rss/articles/CBMihAFBVV95cUxOVlAzcTlFbmFxcFR1TDhMcTYwR19JRWVDdFl2RnpYM3J5MVRKTTFheEQxYnVqV1hCa2pyNHN6QVQwUHhhWUJwaVpadENkSExqYmljeFB1QS05dkhQclFaa0E3OHgxN202akJEYUdDYlM2YjNuT3VBejdzRXBrWDlTZjFrcmU?oc=5) - Yahoo! Finance Canada (2027-01-02)؛ العنوان بس

### بنوك

**JPM** JPMorgan Chase
- **NEW** [JPMorgan billionaire Jamie Dimon among Wall Street bosses unlocking $3.2 billion stock awards - Billionaires.Africa](https://news.google.com/rss/articles/CBMi0gFBVV95cUxNVWVwaTl0bHFJaGkzbHlTWEo4ZHZUWVVQR0hQeTBNYkU5MHNyRDdwbW9NLWJZUW96TmlMbkFEWFJLY1VJdk5lOHNxRGFTSUZET2ZkR0lBclEyM3pNbjZrdVZQNTJfWGJ3dW9DZnViejZsc2xNbV85UHJDcFBFWXdGUVJGNlg4ZkM0R3habVlndFpwWXBGUEZPdFhzX3JwaG1OOXB5OTVRb2pNaWZMRDB0RUluVmt6WnV5WVF1YkhpSWpMUlZiSHhMZzdxYXlsVW9PV2c?oc=5) - Billionaires.Africa (2027-01-02)؛ العنوان بس
- **NEW** [JPMorgan Chase stock linked to $747 million Syria payment - AD HOC NEWS](https://news.google.com/rss/articles/CBMiuwFBVV95cUxNS2l0YnN5UG5MY1FLVXgwR2R3eVpCQXlxQ0M5NE13bHJXTzMxVkJnV3JDdWtmVFo0V1Jqb3JDdjR5eTlSa19kLWNfYjRQaXA1eEhLaVZ2S2R2bEJVa0FjXzVJVk5HeWxGNmtzcThoRGZ2TVhMYnU4dTZvdlRtalh4QTdRSU56R3pVMjhlVzVoclFCek5ENGhWbE80TDFOMzlwRUU3V3l2Mk5nTmdsb1pRZ1ROY1gzbXZ4V1hV?oc=5) - AD HOC NEWS (2027-01-02)؛ العنوان بس

### هاردوير استهلاكي

**AAPL** Apple
- **NEW** [Apple Is a 'Sleeping Giant': Dan Ives Says 20 Per Cent of the World Could Access AI Through Its Devices - International Business Times UK](https://www.ibtimes.co.uk/apple-ai-gateway-analyst-sleeping-giant-1842407) - International Business Times UK (2027-01-02)؛ المقال اتقرا
- **NEW** [Apple Is The World’s Largest Company By a Long Shot. Will It Stay That Way in 2027? - Nasdaq](https://www.nasdaq.com/articles/apple-worlds-largest-company-long-shot-will-it-stay-way-2027) - Nasdaq (2027-01-02)؛ العنوان بس

### طاقة

**XOM** Exxon Mobil
- [The Dow Kicked Out Exxon in 2020 and Verizon in 2026. Both Beat Their Replacements - AOL.com](https://news.google.com/rss/articles/CBMifkFVX3lxTFB1a1pPTkdrVmFlQm1VNGh3Z0VadmtMRl9yUXF1MHMwQTNnVktGUXJ2SjdrZ2FFVEJJT21Md3A1QnVHbllxVGdfRFE1ei0taHVvZTlId0gzckFUbFJ4TlBUVm42WmlKbG91OXJTVnlGNVRxSVRuR2w2SnVkR2wtdw?oc=5) - AOL.com (2027-01-01)؛ العنوان بس

### إنترنت وإعلان

**GOOGL** Alphabet
- **NEW** [Alphabet Entered 2027 With Negative Cash Flow and Rising AI Spending - JournalArta](https://news.google.com/rss/articles/CBMiqwFBVV95cUxOLUdyd2xNOGYwZ0lWVWJ0eXl6T21YWXd1cldiUmhwZ1FyMWtBdEZZYzdWQWxnZjFCU3JzQmN1UUhORzc3dzViRzYxSVYwTHlUbzEtb3JOVDZMOWdReWtScjdfaUZZalZyNzVfYTdON0JpaHlfZlFLSEFCdWR2UEtrdVk2dnNtN3hwTVpEdUhjNTBnTFQzZXV5Q0xPd3ZLbEd3UEZHT0hBcGtWdnM?oc=5) - JournalArta (2027-01-02)؛ العنوان بس
- [Kasich-Era Contracts Give Amazon (NASDAQ: AMZN), Meta (NASDAQ: META) And Alphabet (NASDAQ: GOOGL) Decades-Long Ohio Tax Edge Over Rivals - Foreign Policy Journal](https://news.google.com/rss/articles/CBMihgJBVV95cUxNRlhIV1c0aHROUlJ0T3pacHdxcGZBT3ZZdmRqU0hMT0ttV2ZMN0ZUZkhmWmhfcVIyMmF0blpTYVJTVHgxcVY3V2J2bTh6ejRPSVMzc1c4bFNzLURRcjFuT2N3V09QZV80QkxlX0lVLXdtQXZSMTFXRk5pYlBjYThlVUFraXRCR240UzBHbUFIZ2dwUkZnZ2dFeFZ5bVo2SjV4SW5oQ09iQ0NTamloYXRBQ1ZvelcxR3hxTDNkemxoTTgtd216NFkzYXRxVXhJWkFpM1RNbksxU2lhTlJhYTRWZWE3TlFfM1BiSTMyRjVsU0ZydFVvdER2YzR0RU9HNjRPajNCcHVR?oc=5) - Foreign Policy Journal (2027-01-02)؛ العنوان بس

**META** Meta
- **NEW** [Meta AI Chief’s Claim That AI Will Replace Humans Raises a New Concern for Retirees - FinanceBuzz](https://news.google.com/rss/articles/CBMicEFVX3lxTE1sRGpCd3kxNERudWoxZmtzeWk1N1VXcndRc2ZBVlRFYkU3YXFVSlZjdlpoNXlBWlRXV204MUJ5RjBKVk1NWlNZQy1ZV2I5emp1Szd2VldPQ2ozXzRvUVdSblQ1NDk5c2oxNm5vbGNreVk?oc=5) - FinanceBuzz (2027-01-02)؛ العنوان بس
- **NEW** [Meta AI chief caught on tape insulting humans with slur, and it’s just another sign of closet AI doomerism - Yahoo Tech](https://news.google.com/rss/articles/CBMiiwFBVV95cUxNalY4ODc4YkQ4cmhTTUNzd196ckh4bEpISHhVdms4dkRYVExiVWlkOThnWHhLWVk3Rm52WGJ1LW5pNjFzOWFsVEJTbGphcTVGWnplZmJmRXNoR2YyU0Nza0ItSThabEdSOTNRcmd6X3Y2bFIySTlScWhvLUJYb0ZObUE3MUtjdU85OC1j?oc=5) - Yahoo Tech (2027-01-02)؛ العنوان بس

### تجزئة وسحابة

**AMZN** Amazon
- **NEW** [Amazon could reach $500 per share by 2033 under... - Pluang](https://news.google.com/rss/articles/CBMijAFBVV95cUxPQWxFQnpRWDBkUlJubmREZmZCenBjVFI1cjRRR1FJOGZIZmhURkZYdkJhSHp1TS1EMmRjYlhPWi1pTmRRRm1XUS1lbzE1dHhhMVl4Ymc1MnVrdnFUZ1lLOVozTmNvTjlqcmo3aWdkVmRGSGFsaFR4d2MtYzhGSEpRRm55QnpKN3Yxb0RmTQ?oc=5) - Pluang (2027-01-02)؛ العنوان بس
- **NEW** [Prediction: This Is When Amazon Stock Will Hit $500 a Share - Yahoo Finance](https://news.google.com/rss/articles/CBMinAFBVV95cUxQb0hHYy1pdWJIY0M2TGt2TWhyWU1QV3JoZUpJTXBnd3NOQ1RrVUNIdGtMeTJZRG00RmtBX0JjRWYxVjZ0eEFnb0RkVVJnbUNDNDctc2ZZb3hYdW5YdE5FbHQ3RmZoMTRBRndJWGdyaXp3VktscnNNWG81aFZvOVQzdHNoVXc0SUpQWGc0QXFMbDRqRG91V21RQUY1dmE?oc=5) - Yahoo Finance (2027-01-02)؛ العنوان بس

### أشباه الموصلات

**NVDA** Nvidia
- **NEW** [Researcher Links Satoshi's First Bitcoin to 5-GPU Nvidia Rig - Bitcoin News](https://news.google.com/rss/articles/CBMimgFBVV95cUxPaVVRNjQxajlZb0ZNd0l2bjdaYm90ZktIVDN3a3JwSDhWSURfLUswT2lyUlBHeFR2X1BLWDBEU2FmWFo3SVB0bnkwQXBYZDFEcDZXT0FHTUozamFhblhmZ1BoVGRMUTFkTUN1ck56WDRzRUpKZXJ6UFBKVUluVmVFUFc3eXpNVnVKOWhoaXBralFWcldpTTdvdnRn?oc=5) - Bitcoin News (2027-01-02)؛ العنوان بس

### Software

**MSFT** Microsoft
- [Key facts: Microsoft joins NY AI law; extends EEA updates; German PCs run older Windows - TradingView](https://news.google.com/rss/articles/CBMi3wFBVV95cUxQdTFsd25sZnlfUm1OMkthZHpnMDBHX1lQNlBPT05MUjNXem05OWdCWFFTeWRCcDVESGVjT05OMU9jMWRLelNwZnA5Q3EwU3kyYUVPZF96dGQxc09vMl85X0JUbFZiSVpORlRGNFZZY1dEbERpeElqR2UxdWY5aER2MHdQMXdaejluWUxOYWIyc2FZRklrMmxyRHRoS0phcnJNTXIxT2MzaTFob1ZqcmpiblNfVUVLampQSkxGV3JaLW9yUzNlTG9UdlFtd1ZsQXF4b0pnVmwxSVBuQzJ3Z04w?oc=5) - TradingView (2027-01-02)؛ العنوان بس

Company watch: 10 companies, 17 stories, 14 new since the last check, 1 model call.

## التجارب

| النسخة | الافتراضات | صفقات | نسبة الإصابة | Brier | متوسط العائد | «Status» |
| --- | --- | --- | --- | --- | --- | «---» |
| امشي ورا السعر (خط الأساس) | المرشح المفضل بتاع السوق نفسه | 3 | 33.3% | 0.3370 | -58.6% | «baseline» |
| النسخة v1-current: القواعد الحالية | الميزة >= 0.06 | 1 | 100.0% | 0.4191 | +257.1% | «active» |

النسخة بتتقدم بس لو غلبت النشطة على نفس الأسواق المحلولة، بـ 0.01 نقطة Brier على الأقل، وبـ 20 صفقة على الأقل على الناحيتين. والنسخة اللي تخسر بتتقاعد وبتتسمى هنا؛ مفيش حاجة بتتشال في الهدوم.

تكلفة السجل لحد دلوقتي: 4343 نداء موديل و35064 ثانية على 156 تشغيل مقابل 3 اكتشاف - 1447.7 نداء و11688.0 ثانية لكل اكتشاف.

## اللي اتشال

اتشالوا بعد احتمال من الموديل: 120. اتحلوا من ساعتها: 3.

على 3 صفوف محلولة كان ليها سعر سوق نقارن بيه: Brier البوت 0.3599، Brier السوق 0.3370. البوت كان أقرب من السعر في 2 منهم.

الصفوف اللي اتشالت مكانتش أحسن من سعر السوق، فالحجّة دي البوابات مكانتش بترمي ميزة.

- الميزة صغيرة بعد الرسوم: 3 صفوف محلولة، البوت أقرب من السعر في 2 من 3.

دي عينة صغيرة لحد ما تبقى مش صغيرة. موجودة هنا علشان البوابات تتحكم على النتايج مش على شكلها المرتب.

## سجل القياس

كل جهة خدتها المرحلة العميقة وعدّت حد الاختيار، متسجلة مهما كان التشغيل قرر عنها. كده الميزة بتتقاس، ومفيش حاجة هنا اختيار: رسالته والصفحة بيقروا الاختيارات بس. كل قيد محتفظ بالسعر اللي اتاخد عليه وبالربح اللي السعر ده دفع، بنسبة من اللي الجهة كلفته.

89 قيد: 85 مفتوح، 4 محلول. صح 2 من 4 (50%)، Brier 0.4054 مقابل سعر بـ 0.4658، ومتوسط الربح +58.7% للجهة.
- 11 سوق البوت غيّر جهتهم من ساعة ما اتسجلوا. كل واحد لسه قياس واحد: القيد بيتحسب على الجهة اللي هو عليها دلوقتي، والجهة والاحتمال اللي كان عليه محفوظين جنبها.
كل قيد جهة واحدة اتاخدت وبتتحسب لما تحل. مفيش حاجة هنا مركز ومفيش حاجة بتتحط.

بالترتيب: متوسطة 2/3 = 67% (+138.1% للجهة)، عالية 0/1 = 0% (-100.0% للجهة)

بالمجال: كريبتو 0/2 = 0% (-100.0% للجهة)، جيوسياسة 2/2 = 100% (+376.2% للجهة)

## البوابات اللي بتشتغل

الشيل على آخر 48 تشغيل:

- الخبر متسعّر خلاص: 705
- الموديل مالوش رأي: 495
- الميزة صغيرة بعد الرسوم: 214
- الفرق بين الشراء والبيع واسع: 106
- البحث عن الأخبار فشل (حد استخدام أو شبكة): 99
- الصياغتين اختلفوا على الجهة: 59
- مفيش أخبار: 56
- مفيش مقال اتقرأ: 50
- مفيش سبب إن السوق غلط: 46
- تقدير أعمى من غير سبب بتاريخ: 45
- القواعد غامضة أوي على إنها تحسم السؤال: 42
- التلات عينات افرقتوا أكتر من 10 نقطة: 28
- الفحص المضاد كسر الفكرة: 26
- بعيد عن السوق أكتر من إننا نرشحه: 15
- الصياغة التانية اتفقت بس جت تحت الحد: 13
- تاريخ السؤال بيخالف تاريخ الحل: 11
- دفتر الأوردرات مش قادر يملا الستيك: 10
- 115 استبعاد ببوابات النسخة دي ماعندهاش خلاص مش موجودين في الجدول ده: دول تاريخ، مش فلاتر.

اختيارات اتعملت في نفس ال48 تشغيل: 3.

مش بوابات: مزوّد الموديل مردّش 56 مرة. دي تشغيلات معرفتش تسأل الموديل، فمفيش مرشح اتقيّم - ومسيبة برة الأرقام فوق بدل ما تتعد كفلتر.

بوابات لسه ماشتغلتش: إجابة الموديل مش صالحة؛ دفتر الأوردرات مش مقروء؛ التقديرين اختلفوا؛ ثقة الموديل واطية؛ السبب بيقول السوق اتحل خلاص؛ مفيش دفتر أوردرات؛ و7 غيرها

بوابة ماشتغلتش مش معناها بوابة ميتة. ممكن تكون السبب إن اقتراح وحش ماتبعتش، والبوابة الهادية مش بتكلف حاجة. الرقم اللي يستاهل المراقبة مش كام مرة البوابة اشتغلت، لكن الاقتراحات اللي عدّت منها صح ولا لأ.

## المعايرة لحد دلوقتي

سجل بوت اقتراحات بوليماركت
اتولد: 2027-01-02 12:57 UTC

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
