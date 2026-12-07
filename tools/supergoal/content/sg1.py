"""Super Goal 1 — Student's Book — Part 1 (الفصل الدراسي الأول): Units 1–8 + EXPANSION 1–4 و5–8.
النصوص منقولة من صفحات الكتاب (الصفحة في PDF = المطبوعة + 6). لا تسجيلاتَ مرفقة: نطقٌ عصبيٌّ طبيعيّ مولَّد مسبقًا مع التحكّم في السرعة."""
from sg1common import *
import sg1_u12, sg1_u34, sg1_x1, sg1_u56, sg1_u7, sg1_u8x2

META = dict(
    title='Super Goal 1 – الإنجليزي – الفصل الدراسي الأول', short='Super Goal 1',
    sub='Student’s Book · الفصل الدراسيّ الأوّل · كتابٌ تفاعليّ', tag='Super Goal 1 · الفصل الأوّل',
    name='Super Goal 1', badge='1', off=6, abcId='vocab',
    intro='قراءةٌ صوتيّةٌ هادئةٌ بأصواتٍ طبيعيّة (مع التحكّم في السرعة) للحواراتِ والنصوصِ والأناشيد، ومفرداتُ كلِّ وحدةٍ بنطقِها ومعناها، وقواعدُ وأنشطةٌ وألعاب — كلُّ نشاطٍ مرتبطٌ بصفحتِه في الكتاب.',
    botq=['neighborhood', 'souvenir', 'nephew', 'dishwasher', 'nationality', 'would like'],
    creditTop=50, creditColor='#1b2f5e', iconTitle=(140, 120, 1000, 380))

U = [
    dict(n=1, t='Good Morning!', ar='صباحُ الخير', c='#1f7ae0', p=[2, 9], items=sg1_u12.U1()),
    dict(n=2, t='What Day Is Today?', ar='ما اليومُ اليوم؟', c='#2f8f4a', p=[10, 17], items=sg1_u12.U2()),
    dict(n=3, t='What’s That?', ar='ما ذلك؟', c='#8a3ab8', p=[18, 25], items=sg1_u34.U3()),
    dict(n=4, t='Around the World', ar='حولَ العالم', c='#c8102e', p=[26, 33], items=sg1_u34.U4()),
    dict(n=0, t='EXPANSION Units 1–4', ar='توسّعٌ: الوحدات ١–٤', c='#d9a014', p=[34, 39], items=sg1_x1.X1()),
    dict(n=5, t='Families, Families', ar='العائلات', c='#e0592a', p=[40, 47], items=sg1_u56.U5()),
    dict(n=6, t='Is There a View?', ar='هل توجدُ إطلالة؟', c='#0f8b8d', p=[48, 55], items=sg1_u56.U6()),
    dict(n=7, t='Where Do You Live?', ar='أين تسكن؟', c='#3a5a8a', p=[56, 63], items=sg1_u7.U7()),
    dict(n=8, t='What Are You Doing?', ar='ماذا تفعل؟', c='#b0407a', p=[64, 71], items=sg1_u8x2.U8()),
    dict(n=0, t='EXPANSION Units 5–8', ar='توسّعٌ: الوحدات ٥–٨', c='#b8860b', p=[72, 77], items=sg1_u8x2.X2()),
]


def VOCAB():
    """مفرداتُ الفصل: تُجمَعُ آليًّا من كتلِ words في الدروس (بلا أعدادٍ مصوّرةٍ ولا مكرّر)."""
    blocks, seen = [text('<p>مفرداتُ الوحداتِ كما وردت في الكتاب (Part 1): اضغطْ أيَّ كلمةٍ لتسمعَ نطقَها. (المعاني العربيّة: إثراء)</p>', h='Vocabulary', ar='المفردات', page=2)], set()
    for un in U:
        its = []
        first = None
        for it in un['items']:
            for b in it['blocks']['learn']:
                if b['type'] != 'words': continue
                first = first or b.get('page')
                for w in b['items']:
                    k = w[0].lower()
                    if k in seen or not w[2] or (w[1] or '').startswith('t:') or not (w[1] or ''): continue
                    seen.add(k); its.append(w)
        if its:
            title = (f"Unit {un['n']} · " if un['n'] else '') + un['t']
            blocks.append(words(its, page=first or un['p'][0], h=title, ar=un['ar']))
    return [lesson('vocab', 'Vocabulary — Part 1', 'مفرداتُ الفصلِ الأوّل', (2, 77), badge='📚', cast=CAST, learn=blocks, auto=False)]


UNITS = U + [dict(n=0, t='Vocabulary', ar='المفردات', c='#0f8b8d', p=[2, 77], items=VOCAB())]
TOC_EXTRA = []
