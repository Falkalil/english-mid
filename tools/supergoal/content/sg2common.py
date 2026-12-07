"""أدوات مشتركة لمحتوى Super Goal 2 (الفصل الأول)."""
import sys, os
from dsl import *

def W(spec):
    """'word|عربي|emoji; ...' ← عناصر words"""
    out = []
    for x in spec.strip().split(';'):
        x = x.strip()
        if not x: continue
        w, a, *e = [y.strip() for y in x.split('|')]
        out.append([w, e[0] if e else '', a])
    return out

# شخصيّات الكتاب (اسم: [الاسم، اللون، الصوت، الإيموجي]) — الأولاد b1 b2 b3 M T، البنات g1 g2 g3 F، المعلّم T
_B = ['b1', 'b2', 'b3', 'M', 'T']; _G = ['g1', 'g2', 'g3', 'F']
_COL = ['#1a74b8', '#c0571a', '#2a9d8f', '#b0407a', '#6b5b3e', '#3a5a8a', '#8a3ab8', '#2f8f4a']
CAST = {}
def cast(boys='', girls=''):
    for i, n in enumerate([x.strip() for x in boys.split(',') if x.strip()]): CAST[n] = [n, _COL[(len(CAST)) % 8], _B[i % 5], '👨' if i % 2 else '👦']
    for i, n in enumerate([x.strip() for x in girls.split(',') if x.strip()]): CAST[n] = [n, _COL[(len(CAST)) % 8], _G[i % 4], '👩' if i % 2 else '👧']

def les(uid, k, t, ar, p, learn, practice=(), badge='📘', ut='', auto=True):
    return lesson(f'u{uid}{k}', t, ar, tuple(p), unit_t=ut, badge=badge, cast=CAST, learn=learn, practice=practice, auto=auto)

def D(s):
    """'Name: line | Name: line ...' ← lines لـ dialog (الاسمُ حتى أوّل نقطتين)"""
    out = []
    for x in s.strip().split('\n'):
        x = x.strip()
        if not x: continue
        n, t = x.split(':', 1); out.append([n.strip(), t.strip()])
    return out
