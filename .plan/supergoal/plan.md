# Super Goal 1–3 (الفصل الأول = Part 1) — كتب تفاعلية
- المصدر: كتاب الطالب فقط (لا تسجيلات صوتية مرفقة → نطق Kokoro المولَّد مسبقًا كما في Top Goal 1).
- الصفحة في PDF = المطبوعة + 6. الفصل الأول: SG1 و SG2 الوحدات 1–8 + EXPANSION 1–4 و 5–8 (ص 2–77). SG3 الوحدات 1–6 + EXPANSION 1–3 و 4–6 (ص 2–73).
- الصفحات المرسومة: /home/claude/w/sgN/pages (1..83 أو 79)، ونصّ كل صفحة: /home/claude/w/sgN/text/p<المطبوعة>.txt
- الأداة: tools/supergoal (نسخة من tools/topgoal). المحتوى: tools/supergoal/content/sgN.py. البناء: python3 tools/supergoal/build.py N → /home/claude/out/supergoalN
- المستودع: Falkalil/english تحت supergoal1..3 (لا يوجد مستودع english-mid، والحجم يسمح).

## الحالة
- [x] رسم الصفحات واستخراج النص، تجهيز Kokoro وesbuild
- [x] SG1 محتوى + بناء (39 درسًا: 8 وحدات × 4 + EXPANSION 3+3 + مفردات؛ 289 كتلة تدريب؛ البناء بالصوت 1786 مقطعًا؛ فحص Playwright بلا أخطاء) — المخرج /home/claude/out/supergoal1
- [x] SG2 محتوى + بناء: 39 درسًا (38 + مفردات) و10 وحدات، بناء بالصوت ناجح → /home/claude/out/supergoal2 (content/sg2.py + u1..u8 + x1 + x2 + sgc)، فحص آلي بلا أخطاء كونسول، لم يُرفع
- [x] SG3 محتوى + بناء (٣٧ درسًا: الوحدات ١–٦ + EXPANSION ×٢ + مفردات؛ ٢٤٧ نشاطًا؛ صوت مولَّد ١٥٦٩ مقطعًا؛ الاستماع بلا تسجيلات = page() مع ملاحظة)
- [ ] فحص آلي + مراجعة
- [ ] نشر: Pages + ملف واحد (downloads) + APK (يحتاج مفتاح فهد) + موقع Book
