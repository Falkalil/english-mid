"""نسخةٌ بملفٍّ واحد تعملُ دونَ إنترنت (تُفتحُ مباشرةً من الجهاز file://): كلُّ الصفحاتِ والخطوطِ والأصواتِ والبرامجِ مضمّنة.
الاستعمال: python3 tools/make_offline.py <الصف> <المخرج.html>   (يحتاج esbuild: ESBUILD=/path/to/esbuild)"""
import os, re, sys, json, base64, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ESBUILD = '/home/claude/esb/node_modules/.bin/esbuild'

def b64(path, mime): return f'data:{mime};base64,' + base64.b64encode(open(path, 'rb').read()).decode()

def fonts_css(gdir):
    css = open(os.path.join(gdir, 'fonts/tajawal.css'), encoding='utf-8').read()
    return re.sub(r'url\(([^)]+\.woff2)\)', lambda m: f"url({b64(os.path.join(gdir, 'fonts', m.group(1)), 'font/woff2')})", css)

def bundle(entry, alias=None):
    cmd = [ESBUILD, entry, '--bundle', '--format=esm', '--minify', '--charset=utf8', '--log-level=warning']
    for a, b in (alias or {}).items(): cmd.append(f'--alias:{a}={b}')
    js = subprocess.run(cmd, check=True, capture_output=True, text=True).stdout
    return js.replace('</script', '<\\/script')

def main(g, out):
    gdir = f'/home/claude/out/supergoal{g}'
    css = fonts_css(gdir)
    # ── الدروس (تُفتحُ في إطارٍ من Blob)
    L = open(os.path.join(gdir, 'lessons/index.html'), encoding='utf-8').read()
    L = L.replace('<link rel="stylesheet" href="../fonts/tajawal.css">', f'<style>{css}</style>')
    L = re.sub(r'<script>if \(!/embed/.*?</script>', '', L, flags=re.S)
    ljs = bundle(os.path.join(gdir, 'lessons/js/app.js'))
    L = L.replace('<script type="module" src="js/app.js"></script>', f'<script type="module">{ljs}</script>')
    assert 'src="js/app.js"' not in L
    # ── الكتاب
    H = open(os.path.join(gdir, 'index.html'), encoding='utf-8').read()
    H = H.replace('<link href="fonts/tajawal.css" rel="stylesheet">', f'<style>{css}</style>')
    H = re.sub(r'<link rel="manifest"[^>]*>', '', H)
    H = re.sub(r'<link rel="(apple-touch-icon|icon)"[^>]*href="([^"]+)"[^>]*>', lambda m: m.group(0).replace(m.group(2), b64(os.path.join(gdir, m.group(2)), 'image/png')), H)
    H = re.sub(r'<script type="importmap">.*?</script>', '', H, flags=re.S)
    H = H.replace('<script src="js/offline.js"></script>', '')
    H = H.replace('<script src="js/pen.js"></script>', '<script>' + open(os.path.join(gdir, 'js/pen.js'), encoding='utf-8').read().replace('</script', '<\\/script') + '</script>')
    js = bundle(os.path.join(gdir, 'js/app.js'), {'three/addons': os.path.join(gdir, 'js/addons'), 'three': os.path.join(gdir, 'js/three.module.min.js')})
    pages = sorted(os.listdir(os.path.join(gdir, 'pages')), key=lambda f: int(f.split('.')[0]))
    IMG = {f'pages/{f}': b64(os.path.join(gdir, 'pages', f), 'image/webp') for f in pages}
    AMAP = json.load(open(os.path.join(gdir, 'audio/index.json'), encoding='utf-8'))
    AUD = {i: b64(os.path.join(gdir, 'audio', i + '.mp3'), 'audio/mpeg') for i in sorted(set(AMAP.values()))}
    TD = os.path.join(gdir, 'tracks')
    TRK = {f[:-4]: b64(os.path.join(TD, f), 'audio/mpeg') for f in sorted(os.listdir(TD))} if os.path.isdir(TD) else {}
    data = ('<script>window.__TRK=' + json.dumps(TRK) + ';window.__IMG=' + json.dumps(IMG) + ';window.__AUDMAP=' + json.dumps(AMAP, ensure_ascii=False) + ';window.__AUD=' + json.dumps(AUD) +
            ';window.__LESSON_URL=URL.createObjectURL(new Blob([' + json.dumps(L, ensure_ascii=False).replace('</', '<\\/') + '],{type:"text/html"}));</script>')
    H = H.replace('<script type="module" src="js/app.js"></script>', data + f'<script type="module">{js}</script>')
    assert 'src="js/app.js"' not in H
    open(out, 'w', encoding='utf-8').write(H)
    print(f'{out}: {os.path.getsize(out) / 1e6:.1f} MB ({len(IMG)} pages, {len(AUD)} audio clips)')

if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2])
