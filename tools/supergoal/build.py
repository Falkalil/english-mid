"""يبني كتابًا تفاعليًّا للإنجليزي من بيانات المحتوى: python3 tools/build.py <الصف> [--no-audio]
المخرَج: <المستودع>/grade<N>/ (موقع ثابت يعمل دون إنترنت بعد أوّل فتح، ويعمل من file:// عبر النسخة ذات الملف الواحد)."""
import os, re, sys, json, shutil, importlib, html, subprocess
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOLS = os.path.dirname(os.path.abspath(__file__)); ENGINE = os.path.join(TOOLS, 'engine')
WORK = '/home/claude/w'; OUTROOT = '/home/claude/out'
sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(TOOLS, 'content'))
from dsl import cast_voice
VER = '3'

def norm(s):
    s = re.sub(r'[’‘`´]', "'", s); s = re.sub(r'[“”]', '"', s); s = s.replace('…', '...')
    return re.sub(r'\s+', ' ', s).strip()
AR = lambda n: str(n).translate(str.maketrans('0123456789', '٠١٢٣٤٥٦٧٨٩'))

# ═══ ما ينطقُه المحرّك (يجبُ أن يطابقَ lessons/js/app.js) ═══
def pairs_of(b, cast):
    t = b['type']; P = []
    cv = lambda w: cast.get(w, [w, '', 'n'])[2]
    if t == 'dialog': P += [(cv(w), s) for w, s in b['lines']]
    elif t == 'chant': P += [(b.get('v', 'n'), l) for l in b['lines'] if l]
    elif t == 'words': P += [(b.get('v', 'w'), x[0]) for x in b['items']]
    elif t == 'abc':
        for L, w, p, *snd in b['items']:
            P += [('ln', L), ('ph', snd[0] if snd and snd[0] else '/' + L.lower() + '/')]
            if w: P.append(('w', w))
        P += [('n', x) for x in b.get('jingle') or []]
    elif t == 'listen': P += [(it[3] if len(it) > 3 and it[3] else b.get('v', 'n'), it[0]) for it in b['items']]
    elif t == 'mcq':
        if not b.get('nosay'): P += [('n', re.sub(r'_+', '...', q)) for q, *_ in b['items']]
    elif t == 'tf': P += [('n', q) for q, *_ in b['items']]
    elif t == 'match':
        if not b.get('lpic') or b.get('sayL'): P += [('n', x) for x in (b.get('sayL') or b['left'])]
    elif t == 'sort': P += [('n', w) for w, *_ in b['items']]
    elif t == 'order':
        for it in b['items']:
            ok = it[1][0] if isinstance(it[1], list) else it[1]; v = it[2] if len(it) > 2 else 'n'
            P += [(v or 'n', ok), ('n', ok)]
    elif t == 'spell': P += [('n', w) for w, *_ in b['items']]
    elif t == 'missing': P += [('w', w) for w, *_ in b['items']]
    elif t == 'blank':
        for x, y, ans, *rest in b['items']:
            full = rest[2] if len(rest) > 2 and rest[2] else re.sub(r'\s+([.,!?])', r'\1', f'{x} {ans} {y}').strip()
            P += [(b.get('v', 'n'), full), ('n', full)]
    elif t == 'trace': P.append(('n', b['text']))
    elif t == 'write':
        P += [('n', x) for x in b.get('ideas') or []]
        if b.get('model'): P.append(('n', b['model']))
    elif t == 'fun': P += [(b.get('v', 'n'), x) for x in b.get('say') or []]
    elif t == 'advice': P.append(('n', b['text']))
    elif t == 'grammar': P += [('n', x) for x in b['items']]
    return [(v, norm(s)) for v, s in P if norm(s)]

def tap(t, v='n', shown=None):
    return f'<span class="say en" dir="ltr" lang="en" data-say="{html.escape(t)}" data-v="{v}">{html.escape(shown or t)}</span>'

def build(g, audio=True):
    C = importlib.import_module(f'sg{g}')
    OUT = os.path.join(OUTROOT, f'supergoal{g}'); KEY = f'supergoal{g}'
    M = C.META; OFF = M['off']
    ORIG = json.load(open(f'{WORK}/sg{g}/orig.json'))
    def P2N(p):  # الصفحة المطبوعة ← رقمُها في الكتاب التفاعلي
        q = p + OFF
        if q in ORIG: return ORIG.index(q) + 1
        return next((i + 1 for i, o in enumerate(ORIG) if o > q), len(ORIG))
    os.makedirs(OUT, exist_ok=True)
    rep = {'{{KEY}}': KEY, '{{VER}}': VER, '{{TITLE}}': M['title'], '{{SHORT}}': M['short']}
    def cp(src, dst, sub=True):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if sub and src.endswith(('.html', '.js', '.css', '.webmanifest')):
            s = open(src, encoding='utf-8').read()
            for a, b in rep.items(): s = s.replace(a, b)
            open(dst, 'w', encoding='utf-8').write(s)
        else: shutil.copyfile(src, dst)
    for dp, dn, fn in os.walk(ENGINE):
        for f in fn:
            src = os.path.join(dp, f); rel = os.path.relpath(src, ENGINE)
            cp(src, os.path.join(OUT, rel))
    # الصفحات
    pd = os.path.join(OUT, 'pages'); os.makedirs(pd, exist_ok=True)
    srcp = f'{WORK}/sg{g}/pages'; N = len([f for f in os.listdir(srcp) if f.endswith('.webp')])
    for i in range(1, N + 1):
        d = os.path.join(pd, f'{i}.webp')
        if not os.path.exists(d) or os.path.getsize(d) != os.path.getsize(os.path.join(srcp, f'{i}.webp')): shutil.copyfile(os.path.join(srcp, f'{i}.webp'), d)
    W, Hh = Image.open(os.path.join(pd, '1.webp')).size
    # الأيقونات من الغلاف
    cov = Image.open(os.path.join(pd, '1.webp')).convert('RGB'); cw, ch = cov.size
    sq = cov.crop(M.get('iconBox', (int(cw * .05), int(ch * .14), int(cw * .95), int(ch * .14) + int(cw * .9))))
    if M.get('iconTitle'):  # أيقونة: عنوان الغلاف في وسط مربّع بلون الغلاف (هامش آمن لأقنعة أندرويد)
        t = cov.crop(M['iconTitle']); S = 1024; tw = int(S * .74); th = int(t.height * tw / t.width)
        sq = Image.new('RGB', (S, S), cov.getpixel((cw // 2, int(ch * .5)))); sq.paste(t.resize((tw, th), Image.LANCZOS), ((S - tw) // 2, (S - th) // 2))
    for n, s in (('icon-512.png', 512), ('icon-192.png', 192), ('apple-touch-icon.png', 180)): sq.resize((s, s), Image.LANCZOS).save(os.path.join(OUT, n))
    # بيانات الدروس
    ITEMS, UNITS_META, LESSONS, TOC = {}, [], [], []
    TOC.append({'t': 'المقدّمة', 'items': [['الغلاف', 1 - OFF], ['الفهرس (Contents)', 3 - OFF], ['Scope and Sequence', 4 - OFF]]})
    import random
    for U in C.UNITS:  # خلطُ الخياراتِ بترتيبٍ ثابت (حتى لا تكونَ الإجابةُ الأولى دائمًا)
        for it in U['items']:
            for k, bl in it['blocks'].items():
                for j, b in enumerate(bl):
                    if b['type'] in ('mcq', 'listen') and not b.get('keep'):
                        for q, item in enumerate(b['items']):
                            R = random.Random(f"{it['id']}-{k}-{j}-{q}"); o = list(item[1]); right = o[item[2]]; R.shuffle(o)
                            item[1] = o; item[2] = o.index(right)
    for U in C.UNITS:
        UNITS_META.append({'n': U['n'], 't': U['t'], 'ar': U['ar'], 'c': U['c'], 'p': U['p'], 'items': [it['id'] for it in U['items']]})
        TOC.append({'t': (f"Unit {U['n']}: " if U['n'] else '') + U['t'] + ' — ' + U['ar'], 'items': [[it['t'] + (' · ' + it['ar'] if it.get('ar') else ''), it['p'][0], 'ch'] for it in U['items']]})
        for it in U['items']:
            ITEMS[it['id']] = it
            LESSONS.append({'id': it['id'], 'title': it['t'], 'short': f"{it['t']}" + (f" ({U['t']})" if U['n'] else ''), 'from': P2N(it['p'][0]), 'to': P2N(it['p'][1]), 'kind': 'lesson', 'ch': U['n'], 'color': U['c']})
            for wp in it.get('wbp', []):
                LESSONS.append({'id': it['id'], 'title': it['t'], 'short': f"{it['t']} — Workbook", 'from': P2N(wp), 'to': P2N(wp), 'kind': 'lesson', 'ch': U['n'], 'color': U['c']})
    TOC += C.TOC_EXTRA
    # المساعد
    BOT, seen = [], set()
    for U in C.UNITS:
        for it in U['items']:
            for b in sum(it['blocks'].values(), []):
                if b['type'] == 'words':
                    for w, p, ar, *_ in b['items']:
                        if w.lower() in seen or not ar: continue
                        seen.add(w.lower())
                        keys = [w.lower(), re.sub(r'^(a|an|the) ', '', w.lower())] + [a.strip() for a in re.split('[،/]', ar) if a.strip()]
                        pic = p if p and not p.startswith(('#', 't:')) else ''
                        BOT.append([keys, f"{pic} {tap(w, 'w')} = <b>{ar}</b><br><small>{U['t']} · {it['t']} — ص {AR(it['p'][0])}</small> <button class=\"pg\" data-go=\"{it['p'][0]}\">📖 افتح الصفحة</button>"])
    botq = ''.join(f'<button data-q="{html.escape(q)}">{html.escape(q)}</button>' for q in M['botq'])
    js = '// بيانات الكتاب — مولَّدة بـ tools/build.py من tools/supergoal/content/sg%d.py\n' % g
    for k, v in (('META', {**{k: M[k] for k in ('title', 'sub', 'tag', 'name', 'intro', 'badge', 'off', 'abcId')}, 'key': KEY, 'orig': ORIG}), ('CAST', C.CAST), ('UNITS_META', UNITS_META), ('ITEMS', ITEMS), ('BOT', BOT)):
        js += f'export const {k} = {json.dumps(v, ensure_ascii=False, separators=(",", ":"))};\n'
    open(os.path.join(OUT, 'lessons/js/book.js'), 'w', encoding='utf-8').write(js)
    s = open(os.path.join(OUT, 'lessons/index.html'), encoding='utf-8').read().replace('{{BOTQ}}', botq)
    open(os.path.join(OUT, 'lessons/index.html'), 'w', encoding='utf-8').write(s)
    TRACKS = {}
    tf = f'{WORK}/sg{g}/tracks.json'
    if os.path.exists(tf):
        os.makedirs(os.path.join(OUT, 'tracks'), exist_ok=True)
        for k, v in json.load(open(tf)).items():
            for x, y, sec, t, *lab in v:
                tid = f'{sec}-{t}'; shutil.copyfile(f'{WORK}/sg{g}/tracks/{tid}.mp3', os.path.join(OUT, 'tracks', tid + '.mp3'))
                TRACKS.setdefault(int(k), []).append([x, y, tid, lab[0] if lab else ('Workbook' if sec == 'WB' else "Student's Book") + ' · Track ' + t])
    book = {'title': M['title'], 'pages': N, 'w': W, 'h': Hh, 'ltr': True, 'creditTop': M.get('creditTop', 66), 'creditColor': M.get('creditColor', '#1f6b52')}
    data = f"""// بيانات الكتاب التفاعلي — {M['title']} (مولَّد بـ tools/build.py)
export const BOOK = {json.dumps(book, ensure_ascii=False)};
export const ORIG = {json.dumps(ORIG)};
export const toPdf = p => {{ const q = p + {OFF}, i = ORIG.indexOf(q); if (i >= 0) return i + 1; const k = ORIG.findIndex(o => o > q); return k < 0 ? ORIG.length : k + 1; }};
export const toPrinted = n => (ORIG[n - 1] || n) - {OFF};
export const TRACKS = {json.dumps(TRACKS)};
export const MODELS = [];
export const TOC = {json.dumps(TOC, ensure_ascii=False, indent=0)};
export const LESSONS = {json.dumps(LESSONS, ensure_ascii=False, indent=0)};
"""
    open(os.path.join(OUT, 'js/data.js'), 'w', encoding='utf-8').write(data)
    # المانيفست
    man = {'name': M['title'], 'short_name': M['short'], 'lang': 'ar', 'dir': 'rtl', 'start_url': './index.html', 'scope': './', 'display': 'standalone', 'orientation': 'any', 'background_color': '#3b2a1c', 'theme_color': '#1f6b52',
           'icons': [{'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any maskable'}]}
    json.dump(man, open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False)
    # الصوت
    pairs, seenp = [], set()
    for U in C.UNITS:
        for it in U['items']:
            for b in sum(it['blocks'].values(), []):
                for p in pairs_of(b, C.CAST):
                    if p not in seenp: seenp.add(p); pairs.append(list(p))
    pairs.append(['n', "Hello! Let's learn English."])
    pairs = [p for p in pairs if p[1]]
    lf = os.path.join(WORK, f'build-audio-sg{g}.json')
    json.dump(pairs, open(lf, 'w', encoding='utf-8'), ensure_ascii=False)
    if audio:
        subprocess.run([sys.executable, os.path.join(TOOLS, 'gen_audio.py'), OUT, lf], check=True)
    os.unlink(lf)
    # العمل دون إنترنت: sw + precache
    files = []
    for dp, dn, fn in os.walk(OUT):
        for f in fn:
            rel = os.path.relpath(os.path.join(dp, f), OUT).replace(os.sep, '/')
            if rel in ('sw.js',) or rel.startswith('tools/'): continue
            files.append(rel)
    files.sort()
    json.dump(files, open(os.path.join(OUT, 'precache.json'), 'w'))
    core = ['./', './index.html', './manifest.webmanifest', './precache.json', './fonts/tajawal.css', './js/app.js', './js/data.js', './js/lesson.js', './js/offline.js', './js/pen.js', './js/practice.js', './js/three.module.min.js', './js/addons/controls/OrbitControls.js', './lessons/index.html', './lessons/js/app.js', './lessons/js/book.js', './lessons/js/kit.js', './lessons/js/play.js', './lessons/js/tts.js', './audio/index.json']
    sw = open(os.path.join(TOOLS, 'sw.template.js'), encoding='utf-8').read().replace('{{CACHE}}', f'{KEY}-book-v{VER}').replace('{{CORE}}', json.dumps(core))
    open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(sw)
    print(f'grade{g}: {N} pages, {len(ITEMS)} lessons, {len(pairs)} spoken items, {len(BOT)} bot words')

if __name__ == '__main__':
    build(int(sys.argv[1]), audio='--no-audio' not in sys.argv)
