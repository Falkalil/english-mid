// بيانات الكتاب التفاعلي — Super Goal 2 – الإنجليزي – الفصل الدراسي الأول (مولَّد بـ tools/build.py)
export const BOOK = {"title": "Super Goal 2 – الإنجليزي – الفصل الدراسي الأول", "pages": 83, "w": 1101, "h": 1388, "ltr": true, "creditTop": 45, "creditColor": "#2e7d4f"};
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
"t": "Unit 1: Are You Here on Vacation? — هل أنت هنا في إجازة؟",
"items": [
[
"Listen and Discuss · Pair Work · استمع وناقش · عمل ثنائي",
2,
"ch"
],
[
"Grammar · Listening · Pronunciation · القواعد · الاستماع · النطق",
4,
"ch"
],
[
"Conversation · About You · Reading · المحادثة · عنك · القراءة",
6,
"ch"
],
[
"Writing · Project · Form & Function · الكتابة · المشروع · الصيغة والوظيفة",
8,
"ch"
]
]
},
{
"t": "Unit 2: What Are They Making? — ماذا يصنعون؟",
"items": [
[
"Listen and Discuss · Pair Work · استمع وناقش · عمل ثنائي",
10,
"ch"
],
[
"Grammar · Listening · Pronunciation · القواعد · الاستماع · النطق",
12,
"ch"
],
[
"Conversation · About You · Reading · المحادثة · عنك · القراءة",
14,
"ch"
],
[
"Writing · Project · Form & Function · الكتابة · المشروع · الصيغة والوظيفة",
16,
"ch"
]
]
},
{
"t": "Unit 3: Who’s Who — مَن هو مَن؟ (المهن)",
"items": [
[
"Listen and Discuss · Pair Work · استمع وناقش · عمل ثنائي",
18,
"ch"
],
[
"Grammar · Listening · Pronunciation · القواعد · الاستماع · النطق",
20,
"ch"
],
[
"Conversation · About You · Reading · المحادثة · عنك · القراءة",
22,
"ch"
],
[
"Writing · Project · Form & Function · الكتابة · المشروع · الصيغة والوظيفة",
24,
"ch"
]
]
},
{
"t": "Unit 4: Favorite Pastimes — هواياتٌ مفضّلة",
"items": [
[
"Listen and Discuss · Pair Work · استمع وناقش · عمل ثنائي",
26,
"ch"
],
[
"Grammar · Listening · Pronunciation · القواعد · الاستماع · النطق",
28,
"ch"
],
[
"Conversation · About You · Reading · المحادثة · عنك · القراءة",
30,
"ch"
],
[
"Writing · Project · Form & Function · الكتابة · المشروع · الصيغة والوظيفة",
32,
"ch"
]
]
},
{
"t": "EXPANSION Units 1–4 — توسّع: الوحدات ١–٤",
"items": [
[
"Language Review · مراجعة اللغة",
34,
"ch"
],
[
"Reading · القراءة",
36,
"ch"
],
[
"Chant Along · Writing · Project · أنشودة · كتابة · مشروع",
38,
"ch"
]
]
},
{
"t": "Unit 5: Is There Any Ice Cream? — هل يوجد آيس كريم؟",
"items": [
[
"Listen and Discuss · Pair Work · استمع وناقش · عمل ثنائي",
40,
"ch"
],
[
"Grammar · Listening · Pronunciation · القواعد · الاستماع · النطق",
42,
"ch"
],
[
"Conversation · About You · Reading · المحادثة · عنك · القراءة",
44,
"ch"
],
[
"Writing · Project · Form & Function · الكتابة · المشروع · الصيغة والوظيفة",
46,
"ch"
]
]
},
{
"t": "Unit 6: What Was It Like? — كيف كان؟",
"items": [
[
"Listen and Discuss · Pair Work · استمع وناقش · عمل ثنائي",
48,
"ch"
],
[
"Grammar · Listening · Pronunciation · القواعد · الاستماع · النطق",
50,
"ch"
],
[
"Conversation · About You · Reading · المحادثة · عنك · القراءة",
52,
"ch"
],
[
"Writing · Project · Form & Function · الكتابة · المشروع · الصيغة والوظيفة",
54,
"ch"
]
]
},
{
"t": "Unit 7: What Happened? — ماذا حدث؟",
"items": [
[
"Listen and Discuss · Pair Work · استمع وناقش · عمل ثنائي",
56,
"ch"
],
[
"Grammar · Listening · Pronunciation · القواعد · الاستماع · النطق",
58,
"ch"
],
[
"Conversation · About You · Reading · المحادثة · عنك · القراءة",
60,
"ch"
],
[
"Writing · Project · Form & Function · الكتابة · المشروع · الصيغة والوظيفة",
62,
"ch"
]
]
},
{
"t": "Unit 8: What’s Wrong? — ما المشكلة؟ (الصحة)",
"items": [
[
"Listen and Discuss · Pair Work · استمع وناقش · عمل ثنائي",
64,
"ch"
],
[
"Grammar · Listening · Pronunciation · القواعد · الاستماع · النطق",
66,
"ch"
],
[
"Conversation · About You · Reading · المحادثة · عنك · القراءة",
68,
"ch"
],
[
"Writing · Project · Form & Function · الكتابة · المشروع · الصيغة والوظيفة",
70,
"ch"
]
]
},
{
"t": "EXPANSION Units 5–8 — توسّع: الوحدات ٥–٨",
"items": [
[
"Language Review · مراجعة اللغة",
72,
"ch"
],
[
"Reading · Writing · Project · القراءة · الكتابة · المشروع",
74,
"ch"
],
[
"Chant Along · Vocabulary · أنشودة · مفردات",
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
"short": "Listen and Discuss · Pair Work (Are You Here on Vacation?)",
"from": 8,
"to": 9,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1b",
"title": "Grammar · Listening · Pronunciation",
"short": "Grammar · Listening · Pronunciation (Are You Here on Vacation?)",
"from": 10,
"to": 11,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1c",
"title": "Conversation · About You · Reading",
"short": "Conversation · About You · Reading (Are You Here on Vacation?)",
"from": 12,
"to": 13,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u1d",
"title": "Writing · Project · Form & Function",
"short": "Writing · Project · Form & Function (Are You Here on Vacation?)",
"from": 14,
"to": 15,
"kind": "lesson",
"ch": 1,
"color": "#2f8f4a"
},
{
"id": "u2a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (What Are They Making?)",
"from": 16,
"to": 17,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2b",
"title": "Grammar · Listening · Pronunciation",
"short": "Grammar · Listening · Pronunciation (What Are They Making?)",
"from": 18,
"to": 19,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2c",
"title": "Conversation · About You · Reading",
"short": "Conversation · About You · Reading (What Are They Making?)",
"from": 20,
"to": 21,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u2d",
"title": "Writing · Project · Form & Function",
"short": "Writing · Project · Form & Function (What Are They Making?)",
"from": 22,
"to": 23,
"kind": "lesson",
"ch": 2,
"color": "#1f7ae0"
},
{
"id": "u3a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Who’s Who)",
"from": 24,
"to": 25,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3b",
"title": "Grammar · Listening · Pronunciation",
"short": "Grammar · Listening · Pronunciation (Who’s Who)",
"from": 26,
"to": 27,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3c",
"title": "Conversation · About You · Reading",
"short": "Conversation · About You · Reading (Who’s Who)",
"from": 28,
"to": 29,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u3d",
"title": "Writing · Project · Form & Function",
"short": "Writing · Project · Form & Function (Who’s Who)",
"from": 30,
"to": 31,
"kind": "lesson",
"ch": 3,
"color": "#8a3ab8"
},
{
"id": "u4a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Favorite Pastimes)",
"from": 32,
"to": 33,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4b",
"title": "Grammar · Listening · Pronunciation",
"short": "Grammar · Listening · Pronunciation (Favorite Pastimes)",
"from": 34,
"to": 35,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4c",
"title": "Conversation · About You · Reading",
"short": "Conversation · About You · Reading (Favorite Pastimes)",
"from": 36,
"to": 37,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "u4d",
"title": "Writing · Project · Form & Function",
"short": "Writing · Project · Form & Function (Favorite Pastimes)",
"from": 38,
"to": 39,
"kind": "lesson",
"ch": 4,
"color": "#c8102e"
},
{
"id": "ux1a",
"title": "Language Review",
"short": "Language Review",
"from": 40,
"to": 41,
"kind": "lesson",
"ch": 0,
"color": "#c98a00"
},
{
"id": "ux1b",
"title": "Reading",
"short": "Reading",
"from": 42,
"to": 43,
"kind": "lesson",
"ch": 0,
"color": "#c98a00"
},
{
"id": "ux1c",
"title": "Chant Along · Writing · Project",
"short": "Chant Along · Writing · Project",
"from": 44,
"to": 45,
"kind": "lesson",
"ch": 0,
"color": "#c98a00"
},
{
"id": "u5a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (Is There Any Ice Cream?)",
"from": 46,
"to": 47,
"kind": "lesson",
"ch": 5,
"color": "#e0592a"
},
{
"id": "u5b",
"title": "Grammar · Listening · Pronunciation",
"short": "Grammar · Listening · Pronunciation (Is There Any Ice Cream?)",
"from": 48,
"to": 49,
"kind": "lesson",
"ch": 5,
"color": "#e0592a"
},
{
"id": "u5c",
"title": "Conversation · About You · Reading",
"short": "Conversation · About You · Reading (Is There Any Ice Cream?)",
"from": 50,
"to": 51,
"kind": "lesson",
"ch": 5,
"color": "#e0592a"
},
{
"id": "u5d",
"title": "Writing · Project · Form & Function",
"short": "Writing · Project · Form & Function (Is There Any Ice Cream?)",
"from": 52,
"to": 53,
"kind": "lesson",
"ch": 5,
"color": "#e0592a"
},
{
"id": "u6a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (What Was It Like?)",
"from": 54,
"to": 55,
"kind": "lesson",
"ch": 6,
"color": "#0f8b8d"
},
{
"id": "u6b",
"title": "Grammar · Listening · Pronunciation",
"short": "Grammar · Listening · Pronunciation (What Was It Like?)",
"from": 56,
"to": 57,
"kind": "lesson",
"ch": 6,
"color": "#0f8b8d"
},
{
"id": "u6c",
"title": "Conversation · About You · Reading",
"short": "Conversation · About You · Reading (What Was It Like?)",
"from": 58,
"to": 59,
"kind": "lesson",
"ch": 6,
"color": "#0f8b8d"
},
{
"id": "u6d",
"title": "Writing · Project · Form & Function",
"short": "Writing · Project · Form & Function (What Was It Like?)",
"from": 60,
"to": 61,
"kind": "lesson",
"ch": 6,
"color": "#0f8b8d"
},
{
"id": "u7a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (What Happened?)",
"from": 62,
"to": 63,
"kind": "lesson",
"ch": 7,
"color": "#6a2c91"
},
{
"id": "u7b",
"title": "Grammar · Listening · Pronunciation",
"short": "Grammar · Listening · Pronunciation (What Happened?)",
"from": 64,
"to": 65,
"kind": "lesson",
"ch": 7,
"color": "#6a2c91"
},
{
"id": "u7c",
"title": "Conversation · About You · Reading",
"short": "Conversation · About You · Reading (What Happened?)",
"from": 66,
"to": 67,
"kind": "lesson",
"ch": 7,
"color": "#6a2c91"
},
{
"id": "u7d",
"title": "Writing · Project · Form & Function",
"short": "Writing · Project · Form & Function (What Happened?)",
"from": 68,
"to": 69,
"kind": "lesson",
"ch": 7,
"color": "#6a2c91"
},
{
"id": "u8a",
"title": "Listen and Discuss · Pair Work",
"short": "Listen and Discuss · Pair Work (What’s Wrong?)",
"from": 70,
"to": 71,
"kind": "lesson",
"ch": 8,
"color": "#1a5fa8"
},
{
"id": "u8b",
"title": "Grammar · Listening · Pronunciation",
"short": "Grammar · Listening · Pronunciation (What’s Wrong?)",
"from": 72,
"to": 73,
"kind": "lesson",
"ch": 8,
"color": "#1a5fa8"
},
{
"id": "u8c",
"title": "Conversation · About You · Reading",
"short": "Conversation · About You · Reading (What’s Wrong?)",
"from": 74,
"to": 75,
"kind": "lesson",
"ch": 8,
"color": "#1a5fa8"
},
{
"id": "u8d",
"title": "Writing · Project · Form & Function",
"short": "Writing · Project · Form & Function (What’s Wrong?)",
"from": 76,
"to": 77,
"kind": "lesson",
"ch": 8,
"color": "#1a5fa8"
},
{
"id": "ux2a",
"title": "Language Review",
"short": "Language Review",
"from": 78,
"to": 79,
"kind": "lesson",
"ch": 0,
"color": "#b8860b"
},
{
"id": "ux2b",
"title": "Reading · Writing · Project",
"short": "Reading · Writing · Project",
"from": 80,
"to": 81,
"kind": "lesson",
"ch": 0,
"color": "#b8860b"
},
{
"id": "ux2c",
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
