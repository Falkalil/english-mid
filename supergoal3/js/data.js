// بيانات الكتاب التفاعلي — Super Goal 3 – الإنجليزي – الفصل الدراسي الأول (مولَّد بـ tools/build.py)
export const BOOK = {"title": "Super Goal 3 – الإنجليزي – الفصل الدراسي الأول", "pages": 79, "w": 1101, "h": 1395, "ltr": true, "creditTop": 52, "creditColor": "#8a5a1a"};
export const ORIG = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79];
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
"t": "Unit 1: Lifestyles — أنماطُ الحياة",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وناقشْ · العملُ الثنائيّ",
2,
"ch"
],
[
"Grammar · القواعد: المضارعُ البسيط وظروفُ التكرار",
4,
"ch"
],
[
"Language in Context · Pronunciation · Conversation · اللغةُ في السياق · النطق · المحادثة",
6,
"ch"
],
[
"Reading: Do College Students Have a Healthy Lifestyle? · القراءة: هل لدى طلابِ الجامعةِ نمطُ حياةٍ صحّيّ؟",
8,
"ch"
],
[
"Writing · All, Both, Neither, None · الكتابة · all / both / neither / none",
10,
"ch"
]
]
},
{
"t": "Unit 2: Life Stories — قصصُ الحياة",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وناقشْ: أشخاصٌ في الأخبار",
12,
"ch"
],
[
"Grammar · القواعد: الماضي البسيط · used to",
14,
"ch"
],
[
"Listening · Pronunciation · Conversation · الاستماع · النطق · المحادثة",
16,
"ch"
],
[
"Reading: The King of Saudi Arabia · القراءة: ملكُ المملكةِ العربيّةِ السعوديّة",
18,
"ch"
],
[
"Writing · Time Expressions for the Past · الكتابة · تعابيرُ الزمنِ في الماضي",
20,
"ch"
]
]
},
{
"t": "Unit 3: When Are You Traveling? — متى ستسافر؟",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وناقشْ: في المطار",
22,
"ch"
],
[
"Grammar · القواعد: المستقبلُ والتعبيرُ عن الغرض",
24,
"ch"
],
[
"Listening · Pronunciation · Conversation · الاستماع · النطق · المحادثة",
26,
"ch"
],
[
"Reading: Study Arabic in Saudi Arabia · القراءة: تعلُّمُ العربيّةِ في المملكة",
28,
"ch"
],
[
"Writing · Time Clauses · الكتابة · جملُ الزمن وحروفُ الحركة",
30,
"ch"
]
]
},
{
"t": "EXPANSION Units 1–3 — مراجعةُ الوحداتِ ١–٣",
"items": [
[
"Language Review · مراجعةُ اللغة",
32,
"ch"
],
[
"Reading: Water for Life · القراءة: الماءُ للحياة",
34,
"ch"
],
[
"Chant Along: What Have They Done to You? · الأنشودة: ماذا فعلوا بك؟",
36,
"ch"
]
]
},
{
"t": "Unit 4: What Do I Need to Buy? — ماذا أحتاجُ أن أشتري؟",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وناقشْ: في السوبرماركت",
38,
"ch"
],
[
"Grammar · القواعد: التعابيرُ الكمّيّة · something / anything / nothing",
40,
"ch"
],
[
"Listening · Pronunciation · Conversation · الاستماع · النطق · المحادثة",
42,
"ch"
],
[
"Reading: Foods from the Americas · القراءة: أطعمةٌ من الأمريكتين",
44,
"ch"
],
[
"Writing · Reflexive Pronouns · Because / So · الكتابة · ضمائرُ الانعكاس · because و so",
46,
"ch"
]
]
},
{
"t": "Unit 5: Since When? — منذُ متى؟",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وناقشْ: الاختراعات",
48,
"ch"
],
[
"Grammar · القواعد: المضارعُ التامّ · for و since",
50,
"ch"
],
[
"Listening · Pronunciation · Conversation · الاستماع · النطق · المحادثة",
52,
"ch"
],
[
"Reading: A History of Special Effects · القراءة: تاريخُ المؤثّراتِ الخاصّة",
54,
"ch"
],
[
"Writing · The Passive · الكتابة · المبنيّ للمجهول",
56,
"ch"
]
]
},
{
"t": "Unit 6: Do You Know Where It Is? — هل تعرفُ أين هو؟",
"items": [
[
"Listen and Discuss · Pair Work · استمعْ وناقشْ: أيُّ مكانٍ هذا؟",
58,
"ch"
],
[
"Grammar · القواعد: المقارنة · as…as · الأسئلةُ غيرُ المباشرة",
60,
"ch"
],
[
"Listening · Pronunciation · Conversation · الاستماع · النطق · المحادثة",
62,
"ch"
],
[
"Reading: The Bride of the Red Sea · القراءة: عروسُ البحرِ الأحمر",
64,
"ch"
],
[
"Writing · The Definite Article · الكتابة · أداةُ التعريف the",
66,
"ch"
]
]
},
{
"t": "EXPANSION Units 4–6 — مراجعةُ الوحداتِ ٤–٦",
"items": [
[
"Language Review · مراجعةُ اللغة",
68,
"ch"
],
[
"Reading: Adventure Trips · القراءة: رحلاتُ المغامرات",
70,
"ch"
],
[
"Chant Along: I’ve Missed You! · الأنشودة: اشتقتُ إليكم",
72,
"ch"
]
]
},
{
"t": "Vocabulary — المفردات",
"items": [
[
"Vocabulary — Part 1 · مفرداتُ الفصلِ الأوّل",
-2,
"ch"
]
]
}
];
export const LESSONS = [
{
"id": "u1a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Lifestyles)",
"from": 8,
"to": 9,
"kind": "lesson",
"ch": 1,
"color": "#e0592a"
},
{
"id": "u1b",
"title": "Grammar",
"short": "Grammar (Lifestyles)",
"from": 10,
"to": 11,
"kind": "lesson",
"ch": 1,
"color": "#e0592a"
},
{
"id": "u1c",
"title": "Language in Context · Pronunciation · Conversation",
"short": "Language in Context · Pronunciation · Conversation (Lifestyles)",
"from": 12,
"to": 13,
"kind": "lesson",
"ch": 1,
"color": "#e0592a"
},
{
"id": "u1d",
"title": "Reading: Do College Students Have a Healthy Lifestyle?",
"short": "Reading: Do College Students Have a Healthy Lifestyle? (Lifestyles)",
"from": 14,
"to": 15,
"kind": "lesson",
"ch": 1,
"color": "#e0592a"
},
{
"id": "u1e",
"title": "Writing · All, Both, Neither, None",
"short": "Writing · All, Both, Neither, None (Lifestyles)",
"from": 16,
"to": 17,
"kind": "lesson",
"ch": 1,
"color": "#e0592a"
},
{
"id": "u2a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Life Stories)",
"from": 18,
"to": 19,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2b",
"title": "Grammar",
"short": "Grammar (Life Stories)",
"from": 20,
"to": 21,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2c",
"title": "Listening · Pronunciation · Conversation",
"short": "Listening · Pronunciation · Conversation (Life Stories)",
"from": 22,
"to": 23,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2d",
"title": "Reading: The King of Saudi Arabia",
"short": "Reading: The King of Saudi Arabia (Life Stories)",
"from": 24,
"to": 25,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2e",
"title": "Writing · Time Expressions for the Past",
"short": "Writing · Time Expressions for the Past (Life Stories)",
"from": 26,
"to": 27,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u3a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (When Are You Traveling?)",
"from": 28,
"to": 29,
"kind": "lesson",
"ch": 3,
"color": "#c8102e"
},
{
"id": "u3b",
"title": "Grammar",
"short": "Grammar (When Are You Traveling?)",
"from": 30,
"to": 31,
"kind": "lesson",
"ch": 3,
"color": "#c8102e"
},
{
"id": "u3c",
"title": "Listening · Pronunciation · Conversation",
"short": "Listening · Pronunciation · Conversation (When Are You Traveling?)",
"from": 32,
"to": 33,
"kind": "lesson",
"ch": 3,
"color": "#c8102e"
},
{
"id": "u3d",
"title": "Reading: Study Arabic in Saudi Arabia",
"short": "Reading: Study Arabic in Saudi Arabia (When Are You Traveling?)",
"from": 34,
"to": 35,
"kind": "lesson",
"ch": 3,
"color": "#c8102e"
},
{
"id": "u3e",
"title": "Writing · Time Clauses",
"short": "Writing · Time Clauses (When Are You Traveling?)",
"from": 36,
"to": 37,
"kind": "lesson",
"ch": 3,
"color": "#c8102e"
},
{
"id": "e1",
"title": "Language Review",
"short": "Language Review",
"from": 38,
"to": 39,
"kind": "lesson",
"ch": 0,
"color": "#8a3ab8"
},
{
"id": "e2",
"title": "Reading: Water for Life",
"short": "Reading: Water for Life",
"from": 40,
"to": 41,
"kind": "lesson",
"ch": 0,
"color": "#8a3ab8"
},
{
"id": "e3",
"title": "Chant Along: What Have They Done to You?",
"short": "Chant Along: What Have They Done to You?",
"from": 42,
"to": 43,
"kind": "lesson",
"ch": 0,
"color": "#8a3ab8"
},
{
"id": "u4a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (What Do I Need to Buy?)",
"from": 44,
"to": 45,
"kind": "lesson",
"ch": 4,
"color": "#2f8f4a"
},
{
"id": "u4b",
"title": "Grammar",
"short": "Grammar (What Do I Need to Buy?)",
"from": 46,
"to": 47,
"kind": "lesson",
"ch": 4,
"color": "#2f8f4a"
},
{
"id": "u4c",
"title": "Listening · Pronunciation · Conversation",
"short": "Listening · Pronunciation · Conversation (What Do I Need to Buy?)",
"from": 48,
"to": 49,
"kind": "lesson",
"ch": 4,
"color": "#2f8f4a"
},
{
"id": "u4d",
"title": "Reading: Foods from the Americas",
"short": "Reading: Foods from the Americas (What Do I Need to Buy?)",
"from": 50,
"to": 51,
"kind": "lesson",
"ch": 4,
"color": "#2f8f4a"
},
{
"id": "u4e",
"title": "Writing · Reflexive Pronouns · Because / So",
"short": "Writing · Reflexive Pronouns · Because / So (What Do I Need to Buy?)",
"from": 52,
"to": 53,
"kind": "lesson",
"ch": 4,
"color": "#2f8f4a"
},
{
"id": "u5a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Since When?)",
"from": 54,
"to": 55,
"kind": "lesson",
"ch": 5,
"color": "#0f8b8d"
},
{
"id": "u5b",
"title": "Grammar",
"short": "Grammar (Since When?)",
"from": 56,
"to": 57,
"kind": "lesson",
"ch": 5,
"color": "#0f8b8d"
},
{
"id": "u5c",
"title": "Listening · Pronunciation · Conversation",
"short": "Listening · Pronunciation · Conversation (Since When?)",
"from": 58,
"to": 59,
"kind": "lesson",
"ch": 5,
"color": "#0f8b8d"
},
{
"id": "u5d",
"title": "Reading: A History of Special Effects",
"short": "Reading: A History of Special Effects (Since When?)",
"from": 60,
"to": 61,
"kind": "lesson",
"ch": 5,
"color": "#0f8b8d"
},
{
"id": "u5e",
"title": "Writing · The Passive",
"short": "Writing · The Passive (Since When?)",
"from": 62,
"to": 63,
"kind": "lesson",
"ch": 5,
"color": "#0f8b8d"
},
{
"id": "u6a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Do You Know Where It Is?)",
"from": 64,
"to": 65,
"kind": "lesson",
"ch": 6,
"color": "#b8860b"
},
{
"id": "u6b",
"title": "Grammar",
"short": "Grammar (Do You Know Where It Is?)",
"from": 66,
"to": 67,
"kind": "lesson",
"ch": 6,
"color": "#b8860b"
},
{
"id": "u6c",
"title": "Listening · Pronunciation · Conversation",
"short": "Listening · Pronunciation · Conversation (Do You Know Where It Is?)",
"from": 68,
"to": 69,
"kind": "lesson",
"ch": 6,
"color": "#b8860b"
},
{
"id": "u6d",
"title": "Reading: The Bride of the Red Sea",
"short": "Reading: The Bride of the Red Sea (Do You Know Where It Is?)",
"from": 70,
"to": 71,
"kind": "lesson",
"ch": 6,
"color": "#b8860b"
},
{
"id": "u6e",
"title": "Writing · The Definite Article",
"short": "Writing · The Definite Article (Do You Know Where It Is?)",
"from": 72,
"to": 73,
"kind": "lesson",
"ch": 6,
"color": "#b8860b"
},
{
"id": "e4",
"title": "Language Review",
"short": "Language Review",
"from": 74,
"to": 75,
"kind": "lesson",
"ch": 0,
"color": "#6a2c91"
},
{
"id": "e5",
"title": "Reading: Adventure Trips",
"short": "Reading: Adventure Trips",
"from": 76,
"to": 77,
"kind": "lesson",
"ch": 0,
"color": "#6a2c91"
},
{
"id": "e6",
"title": "Chant Along: I’ve Missed You!",
"short": "Chant Along: I’ve Missed You!",
"from": 78,
"to": 79,
"kind": "lesson",
"ch": 0,
"color": "#6a2c91"
},
{
"id": "vocab",
"title": "Vocabulary — Part 1",
"short": "Vocabulary — Part 1",
"from": 4,
"to": 4,
"kind": "lesson",
"ch": 0,
"color": "#2a6f97"
}
];
