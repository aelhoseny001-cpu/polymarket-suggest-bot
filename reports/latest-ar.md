# اقتراحات بوليماركت

آخر تحديث: 2027-01-02 16:47 UTC

ورق بس. مفيش أي أوردر اتنفذ.

**مفيش حاجة تستاهل تاخدها في التشغيل ده.** دي الحالة العادية، والأرقام تحت بتقول كل حاجة وقفت فين.
- تسعير حسابي غلط: مفيش، بعد فحص 18 زوج من ناحيتين و73 مجموعة متعددة النتائج.
- الأسواق: 2,062 سوق مفتوح في القايمة، 168 عدّوا الفلاتر الصعبة (78 حدث مختلف بعد ضم 90 سوق مكرر لنفس الحدث)، 18 وصلوا للتحليل الكامل.
- الشركات: 10 شركة متابعة، 15 خبر، 14 خبر جديد من آخر فحص.
- أقرب حالة: Will Red Star FC win on 2027-01-02? (وقفت لأن الميزة كانت صغيرة بعد الرسوم).

## تكلفة تأخير تشغيل واحد

البوت بيقرر على سعر ومش قادر ينفذ غير على سعر تاني: الوسيط في السجل 64.7 دقيقة على آخر 23 فترة، بس الحد الأدنى بينطّي أي تشغيل مجدول جوه 720 دقيقة من اللي قبله، فالتأخير محسوب على 120 دقيقة. على 12 سوق بص لهم، و3,181 نافذة 120 دقيقة في مسارات أسعارهم، سعر YES اتحرك بوسيط 0.0 نقطة في 120 دقيقة، واتحرك 6 نقاط على الأقل - اللي هو الحد الأدنى للميزة - في 57 من 3,181 (1.8%).

الانحراف ده مش خسارة - بيجي في الاتجاهين - بس ده الغلط اللي بيدفعه أي إعادة تشغيل لما تملا التشغيل متأخر بدل سعر القرار، وهو حجم الغلطة لما الميزة تبقى رفيعة. ولما المسار ما يوصلش لبعيد كده، التنفيذ بيبقى على سعر القرار والصفقة بتتحسب مش قابلة للقياس.

- مسارات أسعار متخزنة: 12 (متطلوبة بنطاق 1 يوم كل 300 ثانية، ومضموعة تشغيل ورا تشغيل فكل واحد بيرجع لأول جلب للسوق ده: من 23.9 لـ 115.7 ساعة هنا، 1 من 12 اتقلّوا لنقطة كل 600 ثانية، والباقي متساب على 300 ثانية زي ما اتجابوا)
- مسارات اتجابت التشغيل ده: 12
- مسارات سعر فيها خرم: 2 من 12 (أكبرهم 60.8 ساعة) - وقفة كان ممكن تحصل جواهم

الاختبار الرجعي مش بيخلي نسبة الإصابة تزيد. بيقدر يقول أي قاعدة كانت هتعمل أحسن على البيانات اللي في السجل، وممكن يتحاكى على البيانات دي نفسها.

## تسعير حسابي غلط

دي مش محتاجة رأي في المستقبل. لو مجموعة نتايج لازم تدفع $1 بالظبط اشتريت بأقل من $1 بعد الرسوم، المكسب حسابي. ولسه ورق بس: مفيش حاجة بتتشرى هنا.

مفيش ولا واحد في الدورة دي. اتفحص 18 زوج من الجهتين و73 مجموعة متعددة النتائج، واتسعّر 0 منهم على الأسعار الحقيقية.

## التشغيل ده
- بدأ: 2027-01-02 16:37 UTC
- التشغيل اللي قبله خلص: 2027-01-02 14:46 UTC (قبل ده بـ 110 دقيقة)
- تليجرام: اتبعت.
- أسواق مفتوحة في القايمة: 2062
- أسواق عدّت الفلاتر الصعبة: 168
- صحة فيد الأسواق: تمام (2062 من 2062 سوق مظبوط)
- أسواق مكررة لنفس الحدث: 90
- أسواق اتاختارت للتحليل العميق: 23
- أسواق وصلت للتحليل العميق: 18
- نوافذ الحل: 11 سوق فاضل لهم أقل من 48 ساعة للحل؛ 11 منهم وصلوا التحليل العميق (10 اتضافوا للمخزون عشان يوصلوا)
- نداءات موديل اتصرفت: 57 (الحد 890)
- أسواق حللتها المرحلة العميقة: 17 (الحد 110)
- خبر بتاريخ مقابل سبب بتاريخ: 17 سطر في المرحلة العميقة كان ليهم خبر بتاريخ، و3 منهم ذكروا حدث بتاريخ؛ و0 مكانش ليهم خبر، و0 منهم ذكروا حدث بتاريخ برضه.
- اختيارات اتاخدت: 0
- مسار القياس: 14 جهة اتسعّرت، 14 جوه نطاق 15-85، 4 عند فرق 6 نقطة، 3 عند ميزة 6 نقطة، 2 اتسجلوا
- البعد عن السعر: مرحلة الدفعة 10.9 نقطة في المتوسط على 14 سوق، والمرحلة العميقة 4.6 على 14 من 17 وصلوا للتحليل العميق
- مكان التقدير الأعمى، بالمجل (مرحلة الدفعة، محفوظ على التشغيلات): رياضة 151 سوق، 12.7 نقطة في المتوسط؛ أخرى 93 سوق، 18.8 نقطة في المتوسط؛ كريبتو 34 سوق، 26.9 نقطة في المتوسط؛ جيوسياسة 34 سوق، 20.6 نقطة في المتوسط؛ سياسة وانتخابات 14 سوق، 15.8 نقطة في المتوسط؛ شركات وأرباح 12 سوق، 16.7 نقطة في المتوسط؛ اقتصاد والفيدرالي 5 سوق، 26.7 نقطة في المتوسط
- ثبات التقدير من آخر تشغيل: الدفعة 262 سوق، الوسيط 3.6 نقطة (الأسوأ 68.6)؛ العميق 4 سوق، الوسيط 7.0 نقطة (الأسوأ 7.1)
- بعد التحليل العميق عن السعر: الوسيط 2.8 نقطة على 14 سوق السعر كان في البرومبت بتاعهم؛ بعد تدقيق الأدلة 3.7 نقطة، و0% منهم أبعد من 25 نقطة. مقاس على fallback-3 مش الأساسي: الأساسي رفض الدورة دي، فالرقم ده مش قابل للمقارنة برقم مقاس عليه.
- انحياز التقدير، مرحلة الدفعة: 1482 صف، متوسط البعد 21.2 نقطة قبل التصحيح و17.3 بعده، و80% عدّوا حد 6 نقطة قبل و81% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.160 + 0.448 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- انحياز التقدير، المرحلة العميقة: 358 صف، متوسط البعد 10.9 نقطة قبل التصحيح و10.3 بعده، و52% عدّوا حد 6 نقطة قبل و59% بعده؛ التصحيح المظبوط من السجل هو التقدير = 0.060 + 0.797 × السعر. الرقم ده متقاس على نفس الصفوف اللي التصحيح اظبط عليها، فبيقول التصحيح بيعمل إيه فيها، مش التشغيل الجاي هيعمل إيه.
- ملفات مرفقة: markets-en.csv, markets-ar.csv

## عينة المعايرة

- قاعدة العينة: كل سوق المرحلة العميقة جاوبت عليه وكان ليه سعر، وزوّد عليها لحد 100 سوق متسعّر في الدفعة الأقرب للحل، سطر واحد لكل سوق في كل دورة. العينة بطبيعتها متحيّزة لأسواق بتحل قريب، فالرقام دي بتوصف الأسواق القريبة أكتر من الفيد كله.
- متخزن دلوقتي: 1497 صف على 258 سوق مستنيين الحل؛ 0 صف انتهت صلاحيتهم من غير تقييم من بداية السجل (أقدم من 7 يوم).
- اتقيّموا: 7 سوق، 45 صف.
- قليلين إننا نقرأهم: 7 سوق اتقيّم، ومحتاجين 30 قبل ما الرقم يقول أي حاجة.
- بصمة برومبت المرحلة العميقة: 20625f0ad0fc
- مزوّد الموديل: fallback-3 (gemini-3.5-flash-lite)، لأن الأساسي رفض
- مزوّد المرحلة العميقة: «groq-2 (qwen/qwen3.8-27b)» 10 نداء، «groq (openai/gpt-oss-120b)» 6 نداء، «fallback (gemini-3.5-flash-lite)» 5 نداء، «fallback-2 (gemini-3.5-flash-lite)» 5 نداء، «fallback-4 (gemini-3.5-flash-lite)» 5 نداء، «fallback-5 (gemini-3.5-flash-lite)» 5 نداء، «fallback-3 (gemini-3.5-flash-lite)» 4 نداء
- المفاتيح المجانية اتحدّت 4 مرة في المرحلة العميقة؛ وكل مرة المفتاح برد دقيقة ورجع.
- انتظار المرحلة العميقة: 18 ثانية انتظار لمفتاح مجاني بيبرد.
- حد الطبقة المجانية: openrouter قال «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c»، openrouter-2 قال «Rate limit exceeded: free-models-per-day. Add 10 credits to unlock 1000 free model requests per day: https://openrouter.ai/settings/credits?utm_source=api&utm_c»، groq قال «Rate limit reached for model `openai/gpt-oss-120b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on tokens per minute (TPM): Limit 8»، groq-2 قال «Rate limit reached for model `qwen/qwen3.8-27b` in organization `org_01mb9fh7cdezt9qmpy3gn54pm8` service tier `on_demand` on input tokens per minute (ITPM): Lim»
- مفاتيح الموديل النهارده: fallback 121/450، fallback-2 119/450، fallback-3 119/450، fallback-4 116/450، fallback-5 102/450

الأسواق اللي عدّت الفلاتر، بالمجل: أخرى 21، جيوسياسة 17، سياسة وانتخابات 14، رياضة 9، كريبتو 8، شركات وأرباح 7، اقتصاد والفيدرالي 2 (أخرى 21 من 78، 27%)
كل السوق، بالمجل: رياضة 756، أخرى 559، سياسة وانتخابات 218، جيوسياسة 197، كريبتو 175، شركات وأرباح 97، اقتصاد والفيدرالي 60 (أخرى 559 من 2062، 27%)

فين الباقي راح:
- القواعد مش بتحدد السؤال: 0
- مفيش أخبار تنفع: 0
- البحث عن الأخبار فشل: 0
- الخبر متسعّر خلاص: 5
- الفرق بين الشراء والبيع واسع: 0
- مفيش دفتر أوردرات: 0
- دفتر الأوردرات مش مقروء: 0
- مفيش مقال اتقرأ: 1
- الموديل مالوش رأي: 3
- إجابة الموديل مش صالحة: 0
- ثقة الموديل واطية: 0
- مزوّد الموديل مردّش: 0
- مفيش مفتاح موديل متظبط: 0
- سجل البوت نفسه وقفه: 0
- تقدير أعمى من غير سبب بتاريخ: 0
- مفيش خبر بتاريخ نحكم بيه: 0
- إجابتها رقم حي مفيش خبر بيجيبه: 0
- بعيد عن السوق أكتر من إننا نرشحه: 0
- السبب بيقول السوق اتحل خلاص: 0
- التقدير اتحرك أكتر من 25 نقطة من آخر تشغيل: 0
- التقديرين اختلفوا: 0
- الصياغتين اختلفوا على الجهة: 2
- الصياغة التانية اتفقت بس جت تحت الحد: 1
- القواعد مش مقروءة بثقة: 0
- مفيش سبب إن السوق غلط: 0
- الفحص المضاد كسر الفكرة: 0
- الميزة صغيرة بعد الرسوم: 11
- دفتر الأوردرات مش قادر يملا الستيك: 0
- التنفيذ هيعدّي الحد: 0

91 من الأسواق دي عدّت الفلاتر ومش دخلت الترتيب الدورة دي: البولة هي أعلى الترتيب، فالسطور اللي فوق مش بتوصل لعدد الفلاتر.

الجدول بيعد كل سوق التشغيل حكم عليه. الملف سايب برّه 4 سوق تقديرهم كان جوه 6 نقط من السعر، فعدّ صفوفه مش هيطابق الجدول ده.

إجابات الموديل التشغيل ده جت من المزوّد البديل (gemini-3.5-flash-lite). الأساسي مكانش متاح، فده موديل مختلف عن اللي البرومبتات اتكتبت له.

ملاحظات التشغيل:
- سانتيمنت: محفوظ من 2027-01-02 14:36 UTC (عمره 2 ساعة)؛ مفيش نداء اتعمل في التشغيل ده.
- مرحلة الدفعة سعّرت 400 من 806 سوق ظاهر: اللي بيحسم أقرب الأول، وبعدهم أكتر الكتب حركة.
- تقديرات الدفعة: 355 من 400 سوق رجعوا برقم في 16 دفعة (أكبر 25، 204 ثانية وقت موديل، 0 من غير إجابة، 0 معرفش نسأل عليه، 45 من غير رأي).
- الدورة دي جت بعد 111 دقيقة من اللي قبلها، جوّه أرضية الـ720 دقيقة، لأن 11 سوق في السوق كله عدّوا نافذة حل من ساعة الدورة اللي قبلها. الدورة دي سجّلتهم.
- 2 سوق أحدث خبر عندهم كان أقدم من نافذة التفاعل (6 ساعة): حركة السعر جت متأخرة عن إنها تكون رد فعل عليه، فالخبر اتقري كقديم مش متسعّر، والسوق راح للتحليل العميق.
- برومبت الدفعة مكانش فيه سعر التشغيل ده: كل سوق مرحلة الأهلية سعّرته اتسعّر أعمى، والسعر اتقارن بالإجابة في الكود بعدها.
- برومبت المرحلة العميقة كان فيه السعر التشغيل ده: المرحلة اللي بتقرر الاختيار شافت السوق شايف إيه، ورقمها اتقارن بالسعر ده في الكود بعدها.

## أقرب حالة التشغيل ده

Will Red Star FC win on 2027-01-02? (رياضة) وقفت هنا: الميزة صغيرة بعد الرسوم.

## أسواق وصلت للترتيب العالي

7 سوق وصلوا المرحلة دي في التشغيل ده. كلهم متسجلين، حتى اللي مبقوش اختيار، مع البوابة اللي وقفتهم.

| السوق | الجهة | سعر السوق | تقدير البوت | الفرق | الميزة بعد الرسوم | لو كسب | وقفت عند |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Will Red Star FC win on 2027-01-02?](https://polymarket.com/market/fr2-raf-rst-2027-01-02-rst) | NO | 65% | 67% | +2 | +0.7 | +54% | الميزة صغيرة بعد الرسوم |
| [Will AC Monza vs. AC Milan end in a draw?](https://polymarket.com/market/sea-mon-mil-2027-01-02-draw) | NO | 74% | 77% | +3 | +2.2 | +35% | الميزة صغيرة بعد الرسوم |
| [Will Georgia Bulldogs win the 2027 CFP National Championship?](https://polymarket.com/market/will-georgia-bulldogs-win-the-2027-cfp-national-championship) | NO | 44% | 50% | +6 | +4.4 | +127% | الميزة صغيرة بعد الرسوم |
| [AFC Bournemouth vs. Aston Villa FC: Both Teams to Score](https://polymarket.com/market/epl-bou-ast-2027-01-02-btts) | YES | 63% | 63% | +0 | -1.0 | +59% | الميزة صغيرة بعد الرسوم |
| [RCD Espanyol de Barcelona vs. FC Barcelona: Both Teams to Score](https://polymarket.com/market/lal-esp-bar-2027-01-02-btts) | YES | 59% | 59% | +0 | -0.9 | +70% | الميزة صغيرة بعد الرسوم |
| [Will USL Dunkerque win on 2027-01-02?](https://polymarket.com/market/fr2-usd-usb-2027-01-02-usd) | YES | 35% | 43% | +8 | +7.3 | +186% | الصياغة التانية اتفقت بس جت تحت الحد |
| [Will Mirra Andreeva win the 2027 Women's Australian Open?](https://polymarket.com/market/will-mirra-andreeva-win-the-2027-womens-australian-open) | NO | 81% | 83% | +2 | +1.3 | +24% | الميزة صغيرة بعد الرسوم |

## النتيجة

مفيش حاجة تستاهل تاخدها النهارده.

## الشركات والقطاعات

(الملخصات اللي تحت مكتوبة بالعربي من الموديل اللي قرا الأخبار، ونفس السطر بالإنجليزي في التقرير الإنجليزي. عناوين الأخبار سايبينها زي ما الصحف نشرتها، مش مترجمة.)

اتفحصت 2027-01-02 16:47 UTC. الجديد من آخر فحص متعلم عليه NEW.

ده مراقب أخبار. بيقول اللي حصل ومعناه للشركة. مش بيتوقع سعر السهم ومش بينفذ أي أوردر.

### عربيات وطاقة

**TSLA** Tesla
- **NEW** [Tesla Reports Record Quarterly, Annual Deliveries, Easily Beating Views - Investor's Business Daily](https://www.investors.com/news/tesla-deliveries-quarterly-annual-deliveries-2026-tsla-stock/) - Investor's Business Daily (2027-01-02)؛ المقال اتقرا
- **NEW** [Tesla says sold record number of vehicles worldwide in 2026 - Gulf Today](https://www.gulftoday.ae/business/2027/01/02/tesla-says-sold-record-number-of-vehicles-worldwide-in-2026) - Gulf Today (2027-01-02)؛ المقال اتقرا، جزء منه

### بنوك

**JPM** JPMorgan Chase
- [JPMorgan billionaire Jamie Dimon among Wall Street bosses unlocking $3.2 billion stock awards - Billionaires.Africa](https://news.google.com/rss/articles/CBMi0gFBVV95cUxNVWVwaTl0bHFJaGkzbHlTWEo4ZHZUWVVQR0hQeTBNYkU5MHNyRDdwbW9NLWJZUW96TmlMbkFEWFJLY1VJdk5lOHNxRGFTSUZET2ZkR0lBclEyM3pNbjZrdVZQNTJfWGJ3dW9DZnViejZsc2xNbV85UHJDcFBFWXdGUVJGNlg4ZkM0R3habVlndFpwWXBGUEZPdFhzX3JwaG1OOXB5OTVRb2pNaWZMRDB0RUluVmt6WnV5WVF1YkhpSWpMUlZiSHhMZzdxYXlsVW9PV2c?oc=5) - Billionaires.Africa (2027-01-02)؛ العنوان بس

### هاردوير استهلاكي

**AAPL** Apple
- **NEW** [Apple (AAPL): One 1980 Share Is 224 Shares, Worth $75,562 - FourWeekMBA](https://news.google.com/rss/articles/CBMiUEFVX3lxTE8xdWZxNmNrZnl5dVBrdjY0d1pYaTd1ZDJ3dHlsTjZOemdrRW1EdkRjQ2t6Sk9rLU9qcVRVZU1DenU2b2JxMk9FOGxZS2h4eS02?oc=5) - FourWeekMBA (2027-01-02)؛ العنوان بس
- **NEW** [Berkshire’s Portfolio Is Concentrated in 5 Stocks, but Apple May Be Its Best Buy for 2027 - SSBCrack](https://news.google.com/rss/articles/CBMitAFBVV95cUxPN1hPMWtDMFRuOEJjaWtZTmtZWmJxaHZJVFdBNHpIZ3F5YkxzQ1dxWmJzUVJ2WUNGVzZVSTNLeVd2dF9ZckZkcFhkUHJrSGl6bEwxX1NIWHJNejdUS3g2OUNZVzNpZFVCMTQwWTJacnJEYnF1YXRjTHhiSjU0UjJqYU5PUllUREJXQUcxYTZfOXphLU0yeHZpSGRqS01tVDdrZmR3M3BRUGI3bFJMdE9Bc3NyZEU?oc=5) - SSBCrack (2027-01-02)؛ العنوان بس

### طاقة

**XOM** Exxon Mobil
- **NEW** [The Dow Kicked Out Exxon in 2020 and Verizon in 2026. Both Beat Their Replacements - 24/7 Wall St.](https://news.google.com/rss/articles/CBMiwwFBVV95cUxQSVBPWnZmczJoeHk2VTZIdXNnU3MzM1RpLUhmSXdnZWxDT2pEaVd6SW1MMURWbVVPb1FILTJxOTBWVmRPUThGV21MQkdUNW11UVVvN2hxZURXWXU5MERuR2NUczZyTXlVblVCc09QNnE4eFBlX3JWenJlV0o2TXJZVnZQQnhDaFlCWGdYQTVEb2hxU0V0bGdjUzhvamctWTE2eTY1X1IwZXBwdVVaU3EtazZfN3pDMElJRVdQTEpOSFFzdXM?oc=5) - 24/7 Wall St. (2027-01-01)؛ العنوان بس

### إنترنت وإعلان

**GOOGL** Alphabet
- **NEW** [Alphabet (GOOGL) Needs $142.7B for Its First $500B Year - FourWeekMBA](https://news.google.com/rss/articles/CBMilgFBVV95cUxPYWF5Y0VGcUpBZHBhTWRneWNFZGFfOTdhcXJ1ckVESVRyRHlVRXUwX21fU2w5MWJRWlIzUnc2allfZVNqZFZiMkx0V0NrWGlNaTlhVFhRalFORlQyNnlXX25PMW1MRDBudHM3eEdDVWI3Mk1iWTYtMG5jMXFsTDFuTXpEV21SWGNMM2w0OFZSTktzbEs3cHc?oc=5) - FourWeekMBA (2027-01-02)؛ العنوان بس

**META** Meta
- **NEW** [Meta Money, Declining Enrollment Issues District 24 Legislators Will Take To Upcoming Session - KCCR-AM](https://www.kccrradio.com/2027/01/02/meta-money-declining-enrollment-issues-district-24-legislators-will-take-to-upcoming-session/) - KCCR-AM (2027-01-02)؛ المقال اتقرا
- **NEW** [Meta (META) Outlook: $14.6B More Sales, No More Profit - FourWeekMBA](https://news.google.com/rss/articles/CBMikwFBVV95cUxOOEdYRlJGR1I1c0lxZmRMeVlTQnByRkIyNHkyNGVrSlJsUUFJZTg0TF81eTNiR2dXa2RNclZhVFFMUDJ5OUpmVnNBQThYMTY5eE9wUzhKQmxUNU5oQnA2UkJzN1BtZ1BDTTZCWEdTY3VtUkp2czVYRTB2X2J1Znl3cTktRHlRQ1NKcjc4Q1dLeWRDQVk?oc=5) - FourWeekMBA (2027-01-02)؛ العنوان بس

### تجزئة وسحابة

**AMZN** Amazon
- **NEW** [She Spends $45,000 on Amazon in Six Months Getting Ready to Apply for Medicaid at 79. Her Receipts Show Only Totals, and That Delays Her Nursing Home Coverage - 24/7 Wall St.](https://news.google.com/rss/articles/CBMirgJBVV95cUxNMjZYOHFBNE9XU3NIbGxBcGlNNG0tQlE0ZkNsM2VpWFBiQ2MybldlcW9OZTR2MWU1RFlGSzF0WHRKMVdKOWFnMkt3TVJKMWh1clNzdXFONmtjNndqZTh5dlFHR211TUJMNHRQdXItQ3Jhdmk5RjJRQUVMcVpzWlVVcHhHX0lmM3hIcXdKZkRLZXdFUDhkWWVXR1BvNC1iWThQdjNIMlVhdG1HOEw0MDYtYXZ2Z0R0bmk2NHNiOFZpbFhVYVdzaE9DRDF0QVQya0JVVDdwLUdfamNkei1nNkZWNEVkckFjQmxEX0Zybk5tSjcyWUtuTUVuVWFaUlN3SmN2YjBDNkVaX001VFR1cUVzRFF5WmhzSUNtUTdSZ0tRcUhaWjVETlA2XzJOM2h1Zw?oc=5) - 24/7 Wall St. (2027-01-02)؛ العنوان بس
- **NEW** [Goldman Sees Amazon’s AWS AI Sales Nearly Quintupling to $137 Billion by 2028 - Yahoo Finance](https://news.google.com/rss/articles/CBMilAFBVV95cUxPLVRVVTZ2amt2NklOdWYxNGRqR1JWRlU1azB3VWtUeTRIUzl5LVZYR3ppMFlESE9iZjRhZ0pVSnRzZVJNVGpjSGQ3TjVyaUlWUVoxeTdwUDlyaVlpdTViQXBici1iSllGbEVaUURCaVpYVklZOFVRLW9MYTE4Qzd3dDZzRFdjTXlEeW16X3cxa1l3bFdX?oc=5) - Yahoo Finance (2027-01-02)؛ العنوان بس

### أشباه الموصلات

**NVDA** Nvidia
- **NEW** [At CES 2027, all eyes will be on Nvidia and Jensen Huang - GamesBeat](https://gamesbeat.com/at-ces-2027-all-eyes-will-be-on-nvidia-and-jensen-huang/) - GamesBeat (2027-01-02)؛ المقال اتقرا

### Software

**MSFT** Microsoft
- **NEW** [Microsoft’s Cheaper AI Security Model Has a Catch Its Tests Revealed - ProPakistani](https://news.google.com/rss/articles/CBMipgFBVV95cUxOV3ZLZjNleUNpY1lzbFBhTnVmY2E3UGllYmpPX1NrcGlxbG1JcVp4ZHRraXlCWjV4LUctQkhaNm10NDBWN0l4YlB2Ykw3eFNUTWNYbnkxQkxYUGRiM3pEZi1ZbFY2NDFpNWVLVEMzWnV5U00tMmFWd1MyM1NGS0RLNUZoQkZSVGh0cDVXOW9QN1E2aGo0MWlaR251M1ZiX0NMRERIVjFR0gGrAUFVX3lxTE5SdmhyZDZfM1REblNNSWpTYmZIM2VpalRXenV2SUF1N0hwRjlRbkpDNVRGYzktVGh0UnJ3a2Q5bmZ3Z2tqelAyQVJLMzBmam82MXFPUGt2elNNMENjNjR4RHhLWVhwWmVsVHlsQ3ZoZlJjZ193US1vdUtQUWxVYm4zZ0U2Sm15bWlXWEtNRGZwdm9iN19VUUtJTjk1NFNKMkdZbmtsTGpUbGQ3NA?oc=5) - ProPakistani (2027-01-02)؛ العنوان بس
- **NEW** [Microsoft targets a scalable quantum computer b... - Pluang](https://news.google.com/rss/articles/CBMiiwFBVV95cUxQeUpERVB3Y2xOZ3VyOU1kXzBVSkVJQ0FjTTdPVGJRbWhsazVYbnMzSHFGanFfelU4LWtNTW5VV2pMVFdFQ2NLR2x6VmpJRVZDTHRuRDI1SkluamZMTHczX21CZ0NVdUE3elFZcHRoRWhQcjg0Uk05OW15cTNMT3Q5d1BxakI5bkM5VUFF?oc=5) - Pluang (2027-01-02)؛ العنوان بس

Company watch: 10 companies, 15 stories, 14 new since the last check, 1 model call.

## التجارب

| النسخة | الافتراضات | صفقات | نسبة الإصابة | Brier | متوسط العائد | «Status» |
| --- | --- | --- | --- | --- | --- | «---» |
| امشي ورا السعر (خط الأساس) | المرشح المفضل بتاع السوق نفسه | 14 | 57.1% | 0.2597 | -11.1% | «baseline» |
| النسخة v1-current: القواعد الحالية | الميزة >= 0.06 | 0 | مفيش صفقات | مش متقيّم | مش متقيّم | «active» |

النسخة بتتقدم بس لو غلبت النشطة على نفس الأسواق المحلولة، بـ 0.01 نقطة Brier على الأقل، وبـ 20 صفقة على الأقل على الناحيتين. والنسخة اللي تخسر بتتقاعد وبتتسمى هنا؛ مفيش حاجة بتتشال في الهدوم.

تكلفة السجل لحد دلوقتي: 4470 نداء موديل و36296 ثانية على 158 تشغيل مقابل 3 اكتشاف - 1490.0 نداء و12098.7 ثانية لكل اكتشاف.

## اللي اتشال

اتشالوا بعد احتمال من الموديل: 120. اتحلوا من ساعتها: 23.

على 23 صفوف محلولة كان ليها سعر سوق نقارن بيه: Brier البوت 0.2507، Brier السوق 0.2419. البوت كان أقرب من السعر في 17 منهم.

الصفوف اللي اتشالت مكانتش أحسن من سعر السوق، فالحجّة دي البوابات مكانتش بترمي ميزة.

- الميزة صغيرة بعد الرسوم: 20 صفوف محلولة، البوت أقرب من السعر في 15 من 20.
- مفيش سبب إن السوق غلط: 2 صفوف محلولة، البوت أقرب من السعر في 2 من 2.
- الفحص المضاد كسر الفكرة: 1 صفوف محلولة، البوت أقرب من السعر في 0 من 1.

دي عينة صغيرة لحد ما تبقى مش صغيرة. موجودة هنا علشان البوابات تتحكم على النتايج مش على شكلها المرتب.

## سجل القياس

كل جهة خدتها المرحلة العميقة وعدّت حد الاختيار، متسجلة مهما كان التشغيل قرر عنها. كده الميزة بتتقاس، ومفيش حاجة هنا اختيار: رسالته والصفحة بيقروا الاختيارات بس. كل قيد محتفظ بالسعر اللي اتاخد عليه وبالربح اللي السعر ده دفع، بنسبة من اللي الجهة كلفته.

93 قيد: 88 مفتوح، 5 محلول. صح 2 من 5 (40%)، Brier 0.4128 مقابل سعر بـ 0.4159، ومتوسط الربح +19.0% للجهة.
- 11 سوق البوت غيّر جهتهم من ساعة ما اتسجلوا. كل واحد لسه قياس واحد: القيد بيتحسب على الجهة اللي هو عليها دلوقتي، والجهة والاحتمال اللي كان عليه محفوظين جنبها.
كل قيد جهة واحدة اتاخدت وبتتحسب لما تحل. مفيش حاجة هنا مركز ومفيش حاجة بتتحط.

بالترتيب: متوسطة 2/3 = 67% (+138.1% للجهة)، عالية 0/2 = 0% (-100.0% للجهة)

بالمجال: كريبتو 0/2 = 0% (-100.0% للجهة)، جيوسياسة 2/2 = 100% (+376.2% للجهة)، رياضة 0/1 = 0% (-100.0% للجهة)

## البوابات اللي بتشتغل

الشيل على آخر 48 تشغيل:

- الخبر متسعّر خلاص: 694
- الموديل مالوش رأي: 492
- الميزة صغيرة بعد الرسوم: 232
- الفرق بين الشراء والبيع واسع: 111
- البحث عن الأخبار فشل (حد استخدام أو شبكة): 99
- الصياغتين اختلفوا على الجهة: 62
- مفيش أخبار: 58
- مفيش مقال اتقرأ: 51
- مفيش سبب إن السوق غلط: 46
- تقدير أعمى من غير سبب بتاريخ: 46
- القواعد غامضة أوي على إنها تحسم السؤال: 42
- التلات عينات افرقتوا أكتر من 10 نقطة: 28
- الفحص المضاد كسر الفكرة: 25
- بعيد عن السوق أكتر من إننا نرشحه: 15
- الصياغة التانية اتفقت بس جت تحت الحد: 14
- تاريخ السؤال بيخالف تاريخ الحل: 4
- إجابتها رقم حي مفيش خبر بيجيبه: 2
- 115 استبعاد ببوابات النسخة دي ماعندهاش خلاص مش موجودين في الجدول ده: دول تاريخ، مش فلاتر.

اختيارات اتعملت في نفس ال48 تشغيل: 1.

مش بوابات: مزوّد الموديل مردّش 56 مرة. دي تشغيلات معرفتش تسأل الموديل، فمفيش مرشح اتقيّم - ومسيبة برة الأرقام فوق بدل ما تتعد كفلتر.

بوابات لسه ماشتغلتش: إجابة الموديل مش صالحة؛ دفتر الأوردرات مش مقروء؛ التقديرين اختلفوا؛ ثقة الموديل واطية؛ السبب بيقول السوق اتحل خلاص؛ مفيش دفتر أوردرات؛ و8 غيرها

بوابة ماشتغلتش مش معناها بوابة ميتة. ممكن تكون السبب إن اقتراح وحش ماتبعتش، والبوابة الهادية مش بتكلف حاجة. الرقم اللي يستاهل المراقبة مش كام مرة البوابة اشتغلت، لكن الاقتراحات اللي عدّت منها صح ولا لأ.

## المعايرة لحد دلوقتي

سجل بوت اقتراحات بوليماركت
اتولد: 2027-01-02 16:47 UTC

اختيارات اتعملت: 2
اتحلوا: 0
لسه مفتوحين: 2
مش قادرين نحكم عليهم: 0 (مفيش نتيجة اتنشرت في 14 يوم من تاريخ الحل؛ مش داخلين في أي درجة تحت)

مفيش اختيار اتحسم لحد دلوقتي، فمفيش نتيجة. سجل القياس اللي فوق اتقيّم على 5 سوق؛ القسم ده بيقيّم الاختيارات.
ده مش دليل في أي اتجاه. ارجع بعد كام أسبوع.

### سجل البوت نفسه: شغال

0 اقتراح محلول لحد دلوقتي، وده قليل إننا نحكم على السجل بيه. بيتقري من 8.

### المعايرة

أرقام الموديل خام: مفيش تصحيح بيتطبق لحد ما 30 اقتراح يحلوا وفيه 0.

احتمالات الموديل خام. منحنى المعايرة محتاج 30 اقتراح محلول وفيه 0 لحد دلوقتي؛ تركيبه على أقل من كده هيخلي الأرقام تبان أحسن من حقيقتها.

### خط الأساس

السعر على نفس نوع السوق: 0.1621 Brier على 14 سوق محلول كان البوت هيحلله. ده الرقم اللي أي توقع لازم يغلبه.

اقتراحات ورق مفتوحة:
  2026-12-29  YES Will Washington Commanders win the 2026 NFC East?
  2026-12-30  NO  US x Cuba effective ceasefire continues through January 15...
