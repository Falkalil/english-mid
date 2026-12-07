"""لغةُ وصفِ محتوى الكتاب (بيانات منظّمة لكل درس) + توليدُ أنشطةِ التدريبِ تلقائيًّا من محتوى «استمع وتعلّم»."""
import random, re

def _b(t, **kw):
    d = {'type': t}; d.update({k: v for k, v in kw.items() if v is not None}); return d

def dialog(lines, page=None, h=None, ar=None, title=None): return _b('dialog', lines=lines, page=page, h=h, ar=ar, title=title)
def chant(title, lines, page=None, h=None, ar=None, v=None, read=None): return _b('chant', title=title, lines=lines, page=page, h=h, ar=ar, v=v, read=read)
def read(title, lines, page=None, h='Listen and read.', ar='استمعْ واقرأ', v=None): return chant(title, lines, page, h, ar, v, True)
def words(items, page=None, h=None, ar=None, v=None): return _b('words', items=items, page=page, h=h, ar=ar, v=v)
def abc(items, page=None, h=None, ar=None, jingle=None, jingleT=None, jmap=None): return _b('abc', items=items, page=page, h=h, ar=ar, jingle=jingle, jingleT=jingleT, jmap=jmap)
def listen(items, pics=None, page=None, h=None, ar=None, v=None): return _b('listen', items=items, pics=pics, page=page, h=h, ar=ar, v=v)
def mcq(items, page=None, h=None, ar=None, nosay=None): return _b('mcq', items=items, page=page, h=h, ar=ar, nosay=nosay)
def tf(items, page=None, h=None, ar=None): return _b('tf', items=items, page=page, h=h, ar=ar)
def match(left, right, page=None, h=None, ar=None, lpic=None, rpic=None, hint=None, sayL=None): return _b('match', left=left, right=right, page=page, h=h, ar=ar, lpic=lpic, rpic=rpic, hint=hint, sayL=sayL)
def sort(bins, items, page=None, h=None, ar=None): return _b('sort', bins=bins, items=items, page=page, h=h, ar=ar)
def order(items, page=None, h=None, ar=None): return _b('order', items=items, page=page, h=h, ar=ar)
def spell(items, page=None, h=None, ar=None): return _b('spell', items=items, page=page, h=h, ar=ar)
def missing(items, page=None, h=None, ar=None, upper=None, pool=None): return _b('missing', items=items, page=page, h=h, ar=ar, upper=upper, pool=pool)
def blank(items, page=None, h=None, ar=None, bank=None): return _b('blank', items=items, page=page, h=h, ar=ar, bank=bank)
def trace(text, page=None, h=None, ar=None): return _b('trace', text=text, page=page, h=h, ar=ar)
def write(prompt=None, ideas=None, model=None, page=None, h=None, ar=None, ph=None): return _b('write', prompt=prompt, ideas=ideas, model=model, page=page, h=h, ar=ar, ph=ph)
def check(items, page=None): return _b('check', items=items, page=page)
def fun(title, say=None, page=None, h=None, ar=None, html=None, v=None): return _b('fun', title=title, say=say, page=page, h=h, ar=ar, html=html, v=v)
def advice(text, ar=None, page=None): return _b('advice', text=text, ar=ar, page=page)
def grammar(items, page=None, note=None): return _b('grammar', items=items, page=page, note=note)
def page(p, note=None, h=None, ar=None): return _b('page', page=p, note=note, h=h, ar=ar)
def text(html, h=None, ar=None, page=None, cls=None): return _b('text', html=html, h=h, ar=ar, page=page, cls=cls)

# ═══ توليدُ التدريب تلقائيًّا ═══
def _rng(seed): return random.Random(seed)
_WORDY = re.compile(r"^[A-Za-z' -]+[.!?]?$")

def auto_practice(lid, learn, cast):
    R = _rng(lid); out = []
    for b in learn:
        t = b['type']
        if t == 'dialog':
            L = b['lines']; qs = []
            for i, (w, s) in enumerate(L[:-1]):
                nx = L[i + 1]
                if nx[0] != w and s.strip().endswith('?'):
                    others = [x[1] for k, x in enumerate(L) if k not in (i, i + 1) and x[1] != nx[1] and not x[1].endswith('?')]
                    others = list(dict.fromkeys(others))
                    if len(others) >= 1:
                        opts = [nx[1]] + R.sample(others, min(2, len(others))); R.shuffle(opts)
                        qs.append([s, opts, opts.index(nx[1]), cast_voice(cast, w)])
            if qs: out.append(listen(qs, h='Listen and choose the answer.', ar='استمعْ إلى السؤالِ واخترِ الردَّ المناسب'))
            sents = [s for w, s in L if 3 <= len(s.split()) <= 9]
            sents = list(dict.fromkeys(sents))[:3]
            if sents:
                out.append(order([[_scramble(R, s), s] for s in sents], h='Put the words in order.', ar='رتِّبِ الكلماتِ لتكوِّنَ جملةً من الحوار'))
        elif t == 'words':
            its = list({x[1]: x for x in b['items'] if x[1] and not x[1].startswith('t:')}.values())
            its = [x for x in its if sum(1 for y in b['items'] if y[1] == x[1]) == 1]  # الصورُ غيرُ المكرّرة فقط
            if len(its) >= 3:
                qs = []
                for w, p, *_ in R.sample(its, min(6, len(its))):
                    opts = [p] + R.sample([x[1] for x in its if x[1] != p], min(3, len(its) - 1)); R.shuffle(opts)
                    qs.append([w, opts, opts.index(p), 'w'])
                out.append(listen(qs, pics=True, h='Listen and choose the picture.', ar='استمعْ إلى الكلمةِ واخترِ الصورة'))
                m = R.sample(its, min(6, len(its)))
                out.append(match([x[1] for x in m], [x[0] for x in m], lpic=True, h='Match the picture and the word.', ar='صِلِ الصورةَ بكلمتِها', sayL=[x[0] for x in m]))
            sp = [x for x in b['items'] if x[1] and re.fullmatch(r'[a-z]{3,7}', x[0])]
            if sp: out.append(spell([[x[0], x[1]] for x in R.sample(sp, min(4, len(sp)))]))
        elif t == 'abc':
            its = b['items']; lab = lambda L: L.upper() if len(L) == 1 else L.lower()
            bylab = {}
            for L, w, p, *snd in its:
                s0 = snd[0] if snd and snd[0] else '/' + L.lower() + '/'
                bylab.setdefault(lab(L), s0)
            if len(bylab) >= 3:
                qs = []; labs = list(bylab)
                for l in R.sample(labs, min(5, len(labs))):
                    opts = [l] + R.sample([x for x in labs if x != l], min(3, len(labs) - 1)); R.shuffle(opts)
                    qs.append([bylab[l], opts, opts.index(l), 'ph'])
                out.append(listen(qs, h='Listen to the sound. Which letter is it?', ar='استمعْ إلى الصوت: أيُّ حرفٍ هو؟'))
                ws = [x for x in its if x[1] and len(x[0]) == 1 and x[1][0].lower() == x[0].lower()]
                ws = list({x[1]: x for x in ws}.values())
                pool = sorted({x[0].lower() for x in its if len(x[0]) == 1})
                if len(ws) >= 2 and len(pool) >= 2:
                    out.append(missing([[x[1], 1, x[2]] for x in R.sample(ws, min(5, len(ws)))], h='Listen and write the first letter.', ar='استمعْ واخترِ الحرفَ الأوّلَ من الكلمة', pool=pool if len(pool) >= 4 else None))
        elif t == 'chant' and not b.get('read'):
            lines = [l for l in b['lines'] if l and 3 <= len(l.split()) <= 10 and _WORDY.match(l) and sum(len(w) > 2 for w in l.split()) >= 2]
            lines = list(dict.fromkeys(lines))
            if len(lines) >= 2:
                pick = R.sample(lines, min(3, len(lines))); items = []
                allw = sorted({re.sub(r'[^A-Za-z\']', '', w) for l in lines for w in l.split()} - {''})
                for l in pick:
                    ws = l.split(); last = ws[-1]; core = re.sub(r'[^A-Za-z\']', '', last); tail = last[len(last.rstrip('.!?,')):]
                    if not core: continue
                    opts = [core] + R.sample([w for w in allw if w.lower() != core.lower()], min(2, max(0, len(allw) - 1)))
                    R.shuffle(opts); items.append([' '.join(ws[:-1]), tail, core, opts])
                if items: out.append(blank(items, h='Complete the chant.', ar='أكملِ السطرَ من الأنشودة'))
    return out

_ar = lambda n: str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

def _scramble(R, s):
    ws = s.split(); ws2 = ws[:]
    for _ in range(10):
        R.shuffle(ws2)
        if ws2 != ws: break
    return ws2

def cast_voice(cast, w): return cast.get(w, [w, '', 'n'])[2]

def lesson(id, t, ar, p, learn, practice=(), wbp=(), badge='📘', kind='lesson', auto=True, cast=None, gq=None, unit_t='', wb_note=None):
    blocks = {'learn': list(learn)}
    pr = list(practice) + (auto_practice(id, learn, cast or {}) if auto else [])
    tabs = ['learn']
    if pr: blocks['practice'] = pr; tabs.append('practice')
    if wbp:
        blocks['wb'] = [text('<p>صفحاتُ كتابِ التمارين (Workbook) لهذا الدرس. اضغطْ «📖 ص» لفتحِ الصفحةِ في الكتابِ والكتابةِ عليها بأداتَي التظليلِ والكتابة.</p>' + (wb_note or ''), h='Workbook', ar='كتاب التمارين')] + [page(x) for x in wbp]
        tabs.append('wb')
    tabs.append('games')
    it = {'id': id, 'kind': kind, 'badge': badge, 't': t, 'ar': ar, 'u': unit_t, 's': f'ص {_ar(p[0])}–{_ar(p[1])}', 'wbp': list(wbp), 'p': list(p), 'tabs': tabs, 'blocks': blocks}
    if gq: it['gq'] = gq
    return it

# ═══ Top Goal: تسجيلاتُ الكتابِ الأصليّة ═══
def track(id, h=None, ar=None, page=None, text=None, sec='SB'):
    return _b('track', id=f'{sec}-{id}', lab=('Workbook' if sec == 'WB' else "Student's Book") + f' · Track {id}', h=h, ar=ar, page=page, text=text)

def ordr(sents, h='Order the words to make sentences.', ar='رتِّبِ الكلماتِ لتكوِّنَ جملة', page=None):
    """ترتيبُ جملٍ كاملة: تُقسَّمُ وتُخلَطُ بترتيبٍ ثابت"""
    R = random.Random('|'.join(sents)); return order([[_scramble(R, s), s] for s in sents], page=page, h=h, ar=ar)
