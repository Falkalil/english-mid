"""يرسمُ صفحاتِ الفصلِ الأوّل من Super Goal: python3 render.py <n> <pdf> <آخر_صفحة_مطبوعة>
الصفحة في PDF = المطبوعة + 6. الصفحات: الغلاف والمقدّمة (١–٧) ثم Part 1."""
import sys, os, json, pymupdf as fitz
from PIL import Image
g, pdf, last = sys.argv[1], sys.argv[2], int(sys.argv[3])
W = f'/home/claude/w/sg{g}'; os.makedirs(W + '/pages', exist_ok=True)
d = fitz.open(pdf)
ORIG = list(range(1, last + 6 + 1))
json.dump(ORIG, open(W + '/orig.json', 'w'))
for n, p in enumerate(ORIG, 1):
    pg = d[p - 1]; z = 1101 / pg.rect.width
    pix = pg.get_pixmap(matrix=fitz.Matrix(z, z))
    Image.frombytes('RGB', (pix.width, pix.height), pix.samples).save(f'{W}/pages/{n}.webp', 'WEBP', quality=72, method=6)
print(g, len(ORIG))
