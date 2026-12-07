"""يبني تطبيق أندرويد (APK) لكتاب: WebView يعرض ملفّات الكتاب من assets عبر نطاقٍ داخليّ (https://book.engN.local).
الاستعمال: python3 tools/make_apk.py <الصف> <مسار_القالب.apk> <مخزن_المفاتيح.p12> <كلمة_السر> <المخرج.apk>
القالب: APK كتابٍ سابقٍ من المجموعة نفسها (WebView صغير، الحزمة sa.arb1.book). يُغيَّر اسمُ الحزمة والنطاقُ بطولٍ ثابت
(arb1 → engN) في AndroidManifest وclasses.dex وresources.arsc، ويُغيَّرُ اسمُ التطبيق والأيقونة، وتُستبدلُ assets بالكتاب.
التوقيع: v1 (jarsigner) + v2 (APK Signature Scheme v2، مكتوبٌ هنا بـ cryptography)."""
import os, sys, io, re, struct, zipfile, hashlib, zlib, subprocess, tempfile, shutil
from PIL import Image

def patch_dex(b, old, new):
    assert len(old) == len(new)
    b = bytearray(b.replace(old, new))
    b[12:32] = hashlib.sha1(bytes(b[32:])).digest()           # signature
    b[8:12] = struct.pack('<I', zlib.adler32(bytes(b[12:])))   # checksum
    return bytes(b)

def patch_utf16(b, old, new):
    assert len(old) == len(new)
    return b.replace(old.encode('utf-16-le'), new.encode('utf-16-le'))

def set_label(arsc, old_label, new_label):
    """يستبدلُ نصًّا في مجمّعِ النصوصِ العامّ في resources.arsc (يعيدُ بناءَ المجمّع)."""
    typ, hsz, size = struct.unpack_from('<HHI', arsc, 0)
    p = hsz  # أوّلُ مقطع: Global string pool
    st, shs, ssz, cnt, scnt, flags, sstart, stystart = struct.unpack_from('<HHIIIIII', arsc, p)
    assert st == 0x0001
    utf8 = bool(flags & 0x100)
    offs = struct.unpack_from(f'<{cnt}I', arsc, p + shs)
    base = p + sstart
    def read(o):
        q = base + o
        if utf8:
            n16 = arsc[q]; q += 2 if n16 & 0x80 else 1
            n8 = arsc[q]
            if n8 & 0x80: n8 = ((n8 & 0x7f) << 8) | arsc[q + 1]; q += 2
            else: q += 1
            return arsc[q:q + n8].decode('utf-8')
        n = struct.unpack_from('<H', arsc, q)[0]; q += 2
        return arsc[q:q + 2 * n].decode('utf-16-le')
    strs = [read(o) for o in offs]
    if old_label is None: old_label = next(x for x in strs if not x.startswith('res/'))
    assert old_label in strs, strs
    strs = [new_label if s == old_label else s for s in strs]
    data = bytearray(); noffs = []
    for s in strs:
        noffs.append(len(data))
        if utf8:
            e = s.encode('utf-8'); n16 = len(s.encode('utf-16-le')) // 2
            def ln(n): return bytes([n]) if n < 0x80 else bytes([0x80 | (n >> 8), n & 0xff])
            data += ln(n16) + ln(len(e)) + e + b'\0'
        else:
            e = s.encode('utf-16-le'); data += struct.pack('<H', len(e) // 2) + e + b'\0\0'
    while len(data) % 4: data += b'\0'
    assert scnt == 0
    hdr_rest = arsc[p + 28:p + shs]  # أيُّ بقيّةٍ في الترويسة
    new_sstart = shs + 4 * cnt
    chunk = struct.pack('<HHIIIIII', st, shs, new_sstart + len(data), cnt, scnt, flags, new_sstart, 0) + hdr_rest + struct.pack(f'<{cnt}I', *noffs) + bytes(data)
    out = bytearray(arsc[:p]) + chunk + arsc[p + ssz:]
    struct.pack_into('<I', out, 4, len(out))
    return bytes(out)

def write_aligned(entries, path):
    """entries: [(name, bytes, stored)] — المخزّنةُ بلا ضغطٍ تُحاذى على ٤ بايت (شرطُ أندرويد 11+ لـ resources.arsc)."""
    with open(path, 'wb') as f, zipfile.ZipFile(f, 'w') as z:
        for name, data, stored in entries:
            zi = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_STORED if stored else zipfile.ZIP_DEFLATED
            zi.create_system = 0; zi.external_attr = 0
            if stored:
                off = f.tell() + 30 + len(name.encode('utf-8'))
                pad = (4 - off % 4) % 4
                zi.extra = b'\0' * pad
            z.writestr(zi, data)

def realign(src, dst):
    with zipfile.ZipFile(src) as z:
        ents = [(i.filename, z.read(i.filename), i.compress_type == zipfile.ZIP_STORED) for i in z.infolist()]
    write_aligned(ents, dst)

# ═══ APK Signature Scheme v2 ═══
def v2_sign(path, key_pem, cert_der):
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import padding
    key = serialization.load_pem_private_key(key_pem, None)
    pub = key.public_key().public_bytes(serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    d = open(path, 'rb').read()
    eocd = d.rfind(b'PK\x05\x06'); cd_off = struct.unpack_from('<I', d, eocd + 16)[0]
    s1, s3, s4 = d[:cd_off], d[cd_off:eocd], bytearray(d[eocd:])
    def chunks(b):
        return [b[i:i + 1048576] for i in range(0, len(b), 1048576)]
    cds = []
    for sec in (s1, s3, bytes(s4)):
        for c in chunks(sec): cds.append(hashlib.sha256(b'\xa5' + struct.pack('<I', len(c)) + c).digest())
    top = hashlib.sha256(b'\x5a' + struct.pack('<I', len(cds)) + b''.join(cds)).digest()
    LP = lambda b: struct.pack('<I', len(b)) + b
    ALG = 0x0103
    digests = LP(LP(struct.pack('<I', ALG) + LP(top)))
    certs = LP(LP(cert_der))
    signed = digests + certs + LP(b'')
    sig = key.sign(signed, padding.PKCS1v15(), hashes.SHA256())
    signer = LP(signed) + LP(LP(struct.pack('<I', ALG) + LP(sig))) + LP(pub)
    value = LP(LP(signer))
    pair = struct.pack('<Q', 4 + len(value)) + struct.pack('<I', 0x7109871a) + value
    bsize = len(pair) + 8 + 16
    block = struct.pack('<Q', bsize) + pair + struct.pack('<Q', bsize) + b'APK Sig Block 42'
    struct.pack_into('<I', s4, 16, cd_off + len(block))
    open(path, 'wb').write(s1 + block + s3 + bytes(s4))

def main(g, template, p12, pw, out):
    ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    gdir = os.environ.get('BOOK_DIR', f'/home/claude/out/supergoal{g}'); tag = f'sgo{g}'; OLD = os.environ.get('OLD_TAG', 'eng1')
    T = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(T, 'content')); sys.path.insert(0, T)
    import importlib; C = importlib.import_module(f'sg{g}')
    label = C.META['short'] if 'label' not in C.META else C.META['label']
    T = zipfile.ZipFile(template)
    old_label = None
    ents = []
    for i in T.infolist():
        n = i.filename
        if n.startswith('META-INF/') or n.startswith('assets/'): continue
        b = T.read(n)
        if n == 'AndroidManifest.xml':
            b = patch_utf16(b, f'sa.{OLD}.book', f'sa.{tag}.book'); assert b.count(f'sa.{tag}.book'.encode('utf-16-le'))
        elif n == 'classes.dex': b = patch_dex(b, OLD.encode(), tag.encode()); assert tag.encode() in b
        elif n == 'resources.arsc':
            b = patch_utf16(b, f'sa.{OLD}.book', f'sa.{tag}.book')
            b = set_label(b, None, label); old_label = True  # اسمُ التطبيق: النصُّ الوحيدُ غيرُ مسارِ الأيقونات
        elif n.startswith('res/mipmap') and n.endswith('.png'):
            sz = Image.open(io.BytesIO(b)).size
            im = Image.open(os.path.join(gdir, 'icon-512.png')).convert('RGBA').resize(sz, Image.LANCZOS)
            bb = io.BytesIO(); im.save(bb, 'PNG', optimize=True); b = bb.getvalue()
        ents.append((n, b, i.compress_type == zipfile.ZIP_STORED))
    for dp, dn, fn in os.walk(gdir):
        for f in sorted(fn):
            full = os.path.join(dp, f); rel = os.path.relpath(full, gdir).replace(os.sep, '/')
            if rel.startswith('tools/'): continue
            stored = rel.endswith(('.webp', '.png', '.mp3', '.woff2'))
            ents.append(('assets/' + rel, open(full, 'rb').read(), stored))
    tmp = tempfile.mkdtemp(); u = os.path.join(tmp, 'u.apk')
    write_aligned(ents, u)
    # v1
    subprocess.run(['jarsigner', '-keystore', p12, '-storetype', 'PKCS12', '-storepass', pw, '-sigalg', 'SHA256withRSA', '-digestalg', 'SHA-256', '-sigfile', 'BOOK', u, 'book'], check=True, stdout=subprocess.DEVNULL)
    realign(u, out)
    # v2
    key_pem = subprocess.run(['openssl', 'pkcs12', '-in', p12, '-nocerts', '-nodes', '-passin', 'pass:' + pw], check=True, capture_output=True).stdout
    key_pem = key_pem[key_pem.index(b'-----BEGIN'):]
    cert_pem = subprocess.run(['openssl', 'pkcs12', '-in', p12, '-clcerts', '-nokeys', '-passin', 'pass:' + pw], check=True, capture_output=True).stdout
    cert_der = subprocess.run(['openssl', 'x509', '-outform', 'DER'], input=cert_pem[cert_pem.index(b'-----BEGIN'):], check=True, capture_output=True).stdout
    v2_sign(out, key_pem, cert_der)
    shutil.rmtree(tmp)
    print(f'{out}: {os.path.getsize(out) / 1e6:.1f} MB · sa.{tag}.book · «{label}»')

if __name__ == '__main__':
    main(int(sys.argv[1]), *sys.argv[2:6])
