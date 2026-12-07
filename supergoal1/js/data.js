// بيانات الكتاب التفاعلي — Super Goal 1 – الإنجليزي – الفصل الدراسي الأول (مولَّد بـ tools/build.py)
export const BOOK = {"title": "Super Goal 1 – الإنجليزي – الفصل الدراسي الأول", "pages": 83, "w": 1101, "h": 1395, "ltr": true, "creditTop": 50, "creditColor": "#1b2f5e"};
export const ORIG = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83];
export const toPdf = p => { const q = p + 6, i = ORIG.indexOf(q); if (i >= 0) return i + 1; const k = ORIG.findIndex(o => o > q); return k < 0 ? ORIG.length : k + 1; };
export const toPrinted = n => (ORIG[n - 1] || n) - 6;
export const TRACKS = {};
export const MODELS = [];
export const TOC = [
{
"t": "المقدّمة",
"items": [
[
"الغلاف",
-5
],
[
"الفهرس (Contents)",
-3
],
[
"Scope and Sequence",
-2
]
]
},
{
"t": "Unit 1: Good Morning! — صباحُ الخير",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وتحدّثْ: التحيّاتُ والتعارف",
2,
"ch"
],
[
"Grammar · Pronunciation · About You · القواعد: الفعلُ be وصفاتُ الملكيّة",
4,
"ch"
],
[
"Conversation · محادثة: لقاءٌ في المطار",
6,
"ch"
],
[
"Reading · Writing · Project · القراءة والكتابة: طالبٌ جديد",
7,
"ch"
]
]
},
{
"t": "Unit 2: What Day Is Today? — ما اليومُ اليوم؟",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وتحدّثْ: الأيّامُ والشهورُ والأعمار",
10,
"ch"
],
[
"Grammar · Pronunciation · About You · القواعد: كلماتُ السؤال وحروفُ الجرّ",
12,
"ch"
],
[
"Conversation · محادثة: أيُّ يومٍ اليوم؟",
14,
"ch"
],
[
"Reading · Writing · Project · القراءة والكتابة: كم عمرُهم؟",
15,
"ch"
]
]
},
{
"t": "Unit 3: What’s That? — ما ذلك؟",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وتحدّثْ: في المتحف",
18,
"ch"
],
[
"Grammar · Pronunciation · About You · القواعد: this/that/these/those وفعلُ الأمر",
20,
"ch"
],
[
"Conversation · محادثة: في متحفِ التاريخِ الطبيعيّ",
22,
"ch"
],
[
"Reading · Writing · Project · القراءة والكتابة: متحفُ العلوم",
23,
"ch"
]
]
},
{
"t": "Unit 4: Around the World — حولَ العالم",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وتحدّثْ: حولَ العالم",
26,
"ch"
],
[
"Grammar · Numbers · Emails · Addresses · القواعد: be منفيًّا وسؤالًا، والأرقامُ والعناوين",
28,
"ch"
],
[
"Conversation · محادثة: في موقفِ حافلةِ المطار",
30,
"ch"
],
[
"Reading · Writing · Project · القراءة والكتابة: لابلاند، أرضُ شمسِ منتصفِ الليل",
31,
"ch"
]
]
},
{
"t": "EXPANSION Units 1–4 — توسّعٌ: الوحدات ١–٤",
"items": [
[
"Language Review · مراجعةُ اللغة",
34,
"ch"
],
[
"Reading · Writing · القراءةُ والكتابة: جائزةُ رحلة",
36,
"ch"
],
[
"Chant Along · Vocabulary · Project · الأنشودةُ والمفرداتُ والمشروع",
38,
"ch"
]
]
},
{
"t": "Unit 5: Families, Families — العائلات",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وتحدّثْ: العائلاتُ في المملكة",
40,
"ch"
],
[
"Grammar · Pronunciation · القواعد: have وصيغةُ الملكيّة وكميّاتٌ",
42,
"ch"
],
[
"Conversation · محادثة: أخبريني عن عائلتك",
44,
"ch"
],
[
"Reading · Writing · Project · القراءة والكتابة: القيمُ الأسريّة",
45,
"ch"
]
]
},
{
"t": "Unit 6: Is There a View? — هل توجدُ إطلالة؟",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وتحدّثْ: غرفُ المنزل",
48,
"ch"
],
[
"Grammar · Pronunciation · القواعد: There is / There are وحروفُ الجرّ",
50,
"ch"
],
[
"Conversation · محادثة: كيف هو بيتك؟",
52,
"ch"
],
[
"Reading · Writing · Project · القراءة والكتابة: بيوتٌ غير عاديّة",
53,
"ch"
]
]
},
{
"t": "Unit 7: Where Do You Live? — أين تسكن؟",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وتحدّثْ: أماكنُ الحيّ",
56,
"ch"
],
[
"Grammar · Pronunciation · القواعد: الأماكنُ والاتّجاهات",
58,
"ch"
],
[
"Conversation · محادثة: كيف أصلُ إلى الحديقة؟",
60,
"ch"
],
[
"Reading · Writing · Project · القراءة والكتابة: أحياءٌ مشهورة",
61,
"ch"
]
]
},
{
"t": "Unit 8: What Are You Doing? — ماذا تفعل؟",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وتحدّثْ: ماذا يفعلون؟",
64,
"ch"
],
[
"Grammar · Pronunciation · القواعد: المضارعُ المستمرّ",
66,
"ch"
],
[
"Conversation · محادثة: في محطّةِ القطار",
68,
"ch"
],
[
"Reading · Writing · Project · القراءة والكتابة: المكانُ المفضّلُ للمراهقين",
69,
"ch"
]
]
},
{
"t": "EXPANSION Units 5–8 — توسّعٌ: الوحدات ٥–٨",
"items": [
[
"Language Review · مراجعةُ اللغة",
72,
"ch"
],
[
"Reading · Writing · القراءةُ والكتابة: أصدقاءُ المراسلة",
74,
"ch"
],
[
"Chant Along · Vocabulary · الأنشودةُ والمفردات",
76,
"ch"
]
]
},
{
"t": "Vocabulary — المفردات",
"items": [
[
"Vocabulary — Part 1 · مفرداتُ الفصلِ الأوّل",
2,
"ch"
]
]
}
];
export const LESSONS = [
{
"id": "u1a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Good Morning!)",
"from": 8,
"to": 9,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1b",
"title": "Grammar · Pronunciation · About You",
"short": "Grammar · Pronunciation · About You (Good Morning!)",
"from": 10,
"to": 11,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1c",
"title": "Conversation",
"short": "Conversation (Good Morning!)",
"from": 12,
"to": 12,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u1d",
"title": "Reading · Writing · Project",
"short": "Reading · Writing · Project (Good Morning!)",
"from": 13,
"to": 15,
"kind": "lesson",
"ch": 1,
"color": "#1f7ae0"
},
{
"id": "u2a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (What Day Is Today?)",
"from": 16,
"to": 17,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2b",
"title": "Grammar · Pronunciation · About You",
"short": "Grammar · Pronunciation · About You (What Day Is Today?)",
"from": 18,
"to": 19,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2c",
"title": "Conversation",
"short": "Conversation (What Day Is Today?)",
"from": 20,
"to": 20,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u2d",
"title": "Reading · Writing · Project",
"short": "Reading · Writing · Project (What Day Is Today?)",
"from": 21,
"to": 23,
"kind": "lesson",
"ch": 2,
"color": "#2f8f4a"
},
{
"id": "u3a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (What’s That?)",
"from": 24,
"to": 25,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3b",
"title": "Grammar · Pronunciation · About You",
"short": "Grammar · Pronunciation · About You (What’s That?)",
"from": 26,
"to": 27,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3c",
"title": "Conversation",
"short": "Conversation (What’s That?)",
"from": 28,
"to": 28,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3d",
"title": "Reading · Writing · Project",
"short": "Reading · Writing · Project (What’s That?)",
"from": 29,
"to": 31,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u4a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Around the World)",
"from": 32,
"to": 33,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4b",
"title": "Grammar · Numbers · Emails · Addresses",
"short": "Grammar · Numbers · Emails · Addresses (Around the World)",
"from": 34,
"to": 35,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4c",
"title": "Conversation",
"short": "Conversation (Around the World)",
"from": 36,
"to": 36,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4d",
"title": "Reading · Writing · Project",
"short": "Reading · Writing · Project (Around the World)",
"from": 37,
"to": 39,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "x1",
"title": "Language Review",
"short": "Language Review",
"from": 40,
"to": 41,
"kind": "lesson",
"ch": 0,
"color": "#d9a014"
},
{
"id": "x2",
"title": "Reading · Writing",
"short": "Reading · Writing",
"from": 42,
"to": 43,
"kind": "lesson",
"ch": 0,
"color": "#d9a014"
},
{
"id": "x3",
"title": "Chant Along · Vocabulary · Project",
"short": "Chant Along · Vocabulary · Project",
"from": 44,
"to": 45,
"kind": "lesson",
"ch": 0,
"color": "#d9a014"
},
{
"id": "u5a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Families, Families)",
"from": 46,
"to": 47,
"kind": "lesson",
"ch": 5,
"color": "#e0592a"
},
{
"id": "u5b",
"title": "Grammar · Pronunciation",
"short": "Grammar · Pronunciation (Families, Families)",
"from": 48,
"to": 49,
"kind": "lesson",
"ch": 5,
"color": "#e0592a"
},
{
"id": "u5c",
"title": "Conversation",
"short": "Conversation (Families, Families)",
"from": 50,
"to": 50,
"kind": "lesson",
"ch": 5,
"color": "#e0592a"
},
{
"id": "u5d",
"title": "Reading · Writing · Project",
"short": "Reading · Writing · Project (Families, Families)",
"from": 51,
"to": 53,
"kind": "lesson",
"ch": 5,
"color": "#e0592a"
},
{
"id": "u6a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Is There a View?)",
"from": 54,
"to": 55,
"kind": "lesson",
"ch": 6,
"color": "#0f8b8d"
},
{
"id": "u6b",
"title": "Grammar · Pronunciation",
"short": "Grammar · Pronunciation (Is There a View?)",
"from": 56,
"to": 57,
"kind": "lesson",
"ch": 6,
"color": "#0f8b8d"
},
{
"id": "u6c",
"title": "Conversation",
"short": "Conversation (Is There a View?)",
"from": 58,
"to": 58,
"kind": "lesson",
"ch": 6,
"color": "#0f8b8d"
},
{
"id": "u6d",
"title": "Reading · Writing · Project",
"short": "Reading · Writing · Project (Is There a View?)",
"from": 59,
"to": 61,
"kind": "lesson",
"ch": 6,
"color": "#0f8b8d"
},
{
"id": "u7a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Where Do You Live?)",
"from": 62,
"to": 63,
"kind": "lesson",
"ch": 7,
"color": "#3a5a8a"
},
{
"id": "u7b",
"title": "Grammar · Pronunciation",
"short": "Grammar · Pronunciation (Where Do You Live?)",
"from": 64,
"to": 65,
"kind": "lesson",
"ch": 7,
"color": "#3a5a8a"
},
{
"id": "u7c",
"title": "Conversation",
"short": "Conversation (Where Do You Live?)",
"from": 66,
"to": 66,
"kind": "lesson",
"ch": 7,
"color": "#3a5a8a"
},
{
"id": "u7d",
"title": "Reading · Writing · Project",
"short": "Reading · Writing · Project (Where Do You Live?)",
"from": 67,
"to": 69,
"kind": "lesson",
"ch": 7,
"color": "#3a5a8a"
},
{
"id": "u8a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (What Are You Doing?)",
"from": 70,
"to": 71,
"kind": "lesson",
"ch": 8,
"color": "#b0407a"
},
{
"id": "u8b",
"title": "Grammar · Pronunciation",
"short": "Grammar · Pronunciation (What Are You Doing?)",
"from": 72,
"to": 73,
"kind": "lesson",
"ch": 8,
"color": "#b0407a"
},
{
"id": "u8c",
"title": "Conversation",
"short": "Conversation (What Are You Doing?)",
"from": 74,
"to": 74,
"kind": "lesson",
"ch": 8,
"color": "#b0407a"
},
{
"id": "u8d",
"title": "Reading · Writing · Project",
"short": "Reading · Writing · Project (What Are You Doing?)",
"from": 75,
"to": 77,
"kind": "lesson",
"ch": 8,
"color": "#b0407a"
},
{
"id": "x4",
"title": "Language Review",
"short": "Language Review",
"from": 78,
"to": 79,
"kind": "lesson",
"ch": 0,
"color": "#b8860b"
},
{
"id": "x5",
"title": "Reading · Writing",
"short": "Reading · Writing",
"from": 80,
"to": 81,
"kind": "lesson",
"ch": 0,
"color": "#b8860b"
},
{
"id": "x6",
"title": "Chant Along · Vocabulary",
"short": "Chant Along · Vocabulary",
"from": 82,
"to": 83,
"kind": "lesson",
"ch": 0,
"color": "#b8860b"
},
{
"id": "vocab",
"title": "Vocabulary — Part 1",
"short": "Vocabulary — Part 1",
"from": 8,
"to": 83,
"kind": "lesson",
"ch": 0,
"color": "#0f8b8d"
}
];
