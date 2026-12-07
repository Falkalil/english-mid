"""أدواتٌ مشتركة لكتاب Super Goal 1 (الفصل الأول): المفردات، الشخصيات، ومولّد الدروس."""
from dsl import *

CAST = {
    'Mom': ['Mom', '#b0407a', 'F', '👩'], 'Dad': ['Dad', '#3a5a8a', 'M', '👨'], 'Teacher': ['Teacher', '#2a6f97', 'T', '🧑‍🏫'],
    'Mr. Porter': ['Mr. Porter', '#6b5b3e', 'M', '👨‍🦳'], 'George': ['George', '#1a74b8', 'b1', '👦'], 'Mr. Lang': ['Mr. Lang', '#3a5a8a', 'T', '👨‍💼'],
    'Danny': ['Danny', '#1a74b8', 'b1', '👦'], 'Alex': ['Alex', '#c0571a', 'b2', '🧑'], 'Fatima': ['Fatima', '#c03a8a', 'g1', '👧'], 'Mona': ['Mona', '#2a9d8f', 'g2', '👩'],
    'Asma': ['Asma', '#c03a8a', 'g1', '👧'], 'Hanan': ['Hanan', '#2a9d8f', 'g2', '👩'], 'Tom': ['Tom', '#1a74b8', 'b1', '👦'], 'Michael': ['Michael', '#c0571a', 'b2', '🧑'],
    'Carlos': ['Carlos', '#c0571a', 'M', '🧔'], 'Rick': ['Rick', '#1a74b8', 'T', '👨'], 'Ali': ['Ali', '#1a74b8', 'b1', '👦'], 'Ahmed': ['Ahmed', '#c0571a', 'b2', '🧒'],
    'Omar': ['Omar', '#2f8f4a', 'b3', '🧑'], 'John': ['John', '#2f6fb8', 'b2', '👦'],
    'A': ['Student A', '#1a74b8', 'b1', '🙋‍♂️'], 'B': ['Student B', '#c03a8a', 'g1', '🙋‍♀️'], 'C': ['Student C', '#2a9d8f', 'b2', '🧑'],
}


def W(spec):
    """'word|عربي|emoji; ...' ← عناصر words"""
    out = []
    for x in spec.strip().split(';'):
        x = x.strip()
        if not x: continue
        w, a, *e = [y.strip() for y in x.split('|')]
        out.append([w, e[0] if e else '', a])
    return out


def lsn(n, k, t, ar, p, learn, practice, ut, badge='📘', auto=True):
    return lesson(f'u{n}{k}', t, ar, p, unit_t=ut, badge=badge, cast=CAST, learn=learn, practice=practice, auto=auto)


def E(k, t, ar, p, learn, practice, ut, badge='📘', auto=True):
    """دروسُ EXPANSION: المعرِّفُ x<k>"""
    return lesson(f'x{k}', t, ar, p, unit_t=ut, badge=badge, cast=CAST, learn=learn, practice=practice, auto=auto)
