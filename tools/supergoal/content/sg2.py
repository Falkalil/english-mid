"""Super Goal 2 — Student's Book — Part 1 (الفصل الدراسي الأول): Units 1–8 + EXPANSION 1–4 و5–8 (ص ٢–٧٧).
النصوص منقولة من صفحات الكتاب. الصفحة في PDF = المطبوعة + 6. لا تسجيلاتَ ولا كتابَ تمارين: نطقٌ عصبيٌّ مولَّد مسبقًا.
ما ليس في الكتاب يُوسَم «إثراء» في عنوان النشاط."""
from sg2common import *
from sg2common import CAST
import sg2_u1, sg2_u2, sg2_u3, sg2_u4, sg2_u5, sg2_u6, sg2_u7, sg2_u8, sg2_x1, sg2_x2

META = dict(
    title='Super Goal 2 – الإنجليزي – الفصل الدراسي الأول', short='Super Goal 2',
    sub='Student’s Book · الفصل الدراسيّ الأوّل · كتابٌ تفاعليّ', tag='Super Goal 2 · الفصل الأوّل',
    name='Super Goal 2', badge='2', off=6, abcId='vocab',
    intro='نطقٌ طبيعيٌّ مولَّد (مع التحكّم في السرعة) للحواراتِ والنصوص بأصواتِ الشخصيّات، ومفرداتُ كلِّ وحدةٍ بنطقِها ومعناها، وقواعدُ وأنشطةٌ وألعاب — كلُّ نشاطٍ مرتبطٌ بصفحتِه في الكتاب.',
    botq=['intersection', 'witness', 'prescription', 'concierge', 'tournament', 'symptoms'],
    creditTop=45, creditColor='#2e7d4f', iconTitle=(140, 120, 1000, 380))

V = {}

def VOCAB(units):
    blocks = [text('<p>مفرداتُ وحداتِ الفصل الأوّل: اضغطْ أيَّ كلمةٍ لتسمعَ نطقَها.</p>', h='Vocabulary', ar='المفردات', page=2)]
    for t, ar, its in units:
        ws = []
        for it in its:
            for b in it['blocks']['learn']:
                if b['type'] == 'words':
                    ws += [x for x in b['items'] if x[1] and not x[1].startswith('/')]
        seen, uniq = set(), []
        for x in ws:
            if x[0] not in seen: seen.add(x[0]); uniq.append(x)
        blocks.append(words(uniq, page=its[0]['p'][0], h=t, ar=ar))
    return [lesson('vocab', 'Vocabulary — Part 1', 'مفرداتُ الفصلِ الأوّل', (2, 77), badge='📚', cast=CAST, learn=blocks, auto=False)]

_u = [(sg2_u1.U1(), 1), (sg2_u2.U2(), 2), (sg2_u3.U3(), 3), (sg2_u4.U4(), 4), (sg2_x1.X1(), 0), (sg2_u5.U5(), 5), (sg2_u6.U6(), 6), (sg2_u7.U7(), 7), (sg2_u8.U8(), 8), (sg2_x2.X2(), 0)]
I1, I2, I3, I4, IX1, I5, I6, I7, I8, IX2 = [x[0] for x in _u]

UNITS = [
    dict(n=1, t='Are You Here on Vacation?', ar='هل أنت هنا في إجازة؟', c='#2f8f4a', p=[2, 9], items=I1),
    dict(n=2, t='What Are They Making?', ar='ماذا يصنعون؟', c='#1f7ae0', p=[10, 17], items=I2),
    dict(n=3, t='Who’s Who', ar='مَن هو مَن؟ (المهن)', c='#8a3ab8', p=[18, 25], items=I3),
    dict(n=4, t='Favorite Pastimes', ar='هواياتٌ مفضّلة', c='#c8102e', p=[26, 33], items=I4),
    dict(n=0, t='EXPANSION Units 1–4', ar='توسّع: الوحدات ١–٤', c='#c98a00', p=[34, 39], items=IX1),
    dict(n=5, t='Is There Any Ice Cream?', ar='هل يوجد آيس كريم؟', c='#e0592a', p=[40, 47], items=I5),
    dict(n=6, t='What Was It Like?', ar='كيف كان؟', c='#0f8b8d', p=[48, 55], items=I6),
    dict(n=7, t='What Happened?', ar='ماذا حدث؟', c='#6a2c91', p=[56, 63], items=I7),
    dict(n=8, t='What’s Wrong?', ar='ما المشكلة؟ (الصحة)', c='#1a5fa8', p=[64, 71], items=I8),
    dict(n=0, t='EXPANSION Units 5–8', ar='توسّع: الوحدات ٥–٨', c='#b8860b', p=[72, 77], items=IX2),
]
UNITS.append(dict(n=0, t='Vocabulary', ar='المفردات', c='#0f8b8d', p=[2, 77],
                  items=VOCAB([(f"Unit {u['n']} · {u['t']}" if u['n'] else u['t'], u['ar'], u['items']) for u in UNITS])))
TOC_EXTRA = []
