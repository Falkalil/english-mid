"""توليد النطق الإنجليزي الطبيعي (Kokoro — نموذج عصبي يعمل محليًا دون إنترنت) لكل نصوص الكتاب.
الاستعمال: python3 tools/gen_audio.py <مجلد_الصف> <ملف_القائمة.json>
القائمة: [[صوت، نص], ...]  ← ينشئ audio/<id>.mp3 و audio/index.json {"صوت|نص": id}
يحتاج: pip install kokoro-onnx soundfile  + ملفّا النموذج kokoro-v1.0.onnx و voices-v1.0.bin (KOKORO_DIR)
الأصوات: لكل شخصية صوت مختلف (ولد/بنت/معلم/أم...) مع رفع طبقة أصوات الأطفال قليلًا عبر ffmpeg."""
import os, re, sys, json, hashlib, subprocess, tempfile
import numpy as np, soundfile as sf

KDIR = os.environ.get('KOKORO_DIR', '/home/claude/tts')
CACHE = os.environ.get('AUDIO_CACHE', '/home/claude/english/build/audio-cache')

# صوت: (أساس Kokoro أو خليط، السرعة، رفع الطبقة)
VOICES = {  # (صوت Kokoro، السرعة، رفع الطبقة) — أصواتٌ طبيعيّةٌ دافئة بسرعةٍ هادئة، بلا تغييرٍ صناعيٍّ للطبقة
    'n':  ('af_heart', .85, 1.0),          # الراوية/المعلّمة: الجمل والتعليمات والأناشيد
    'w':  ('af_heart', .75, 1.0),          # الكلمات المفردة
    'ln': ('af_heart', .75, 1.0),          # أسماء الحروف
    'ph': ('af_heart', .75, 1.0),          # أصوات الحروف
    'T':  ('am_michael', .85, 1.0),        # المعلّم
    'F':  ('af_bella', .85, 1.0),          # المعلّمة / الأم
    'M':  ('am_onyx', .85, 1.0),           # رجل / الأب
    'Lb': ('am_puck', .85, 1.0),           # لبيب
    'La': ('af_aoede', .85, 1.0),          # لبيبة
    'b1': ('bm_george', .85, 1.0),         # أولاد
    'b2': ('bm_fable', .85, 1.0),
    'b3': ('am_fenrir', .85, 1.0),
    'g1': ('af_nicole', .85, 1.0),         # بنات
    'g2': ('bf_emma', .85, 1.0),
    'g3': ('af_kore', .85, 1.0),
    'g4': ('bf_isabella', .85, 1.0),
}
# نطقُ أسماءِ العلم (IPA) لتصحيحِ نطقِ الأسماءِ العربيّة
NAMES = {
    'Labeeba': 'ləbˈiːbə', 'Labeeb': 'ləbˈiːb', 'Noura': 'nˈuːɹə', 'Hashim': 'hˈɑːʃɪm', 'Abdullah': 'æbdˈʊlə',
    'Madinah': 'mədˈiːnə', 'Saeed': 'sɑːˈiːd', 'Amina': 'əmˈiːnə', 'Sabah': 'sˈɑːbɑː', 'Rana': 'ɹˈɑːnə',
    'Nawal': 'nəwˈɑːl', 'Omar': 'ˈoʊmɑːɹ', 'Ali': 'ˈɑːliː', 'Adel': 'ˈɑːdɪl', 'Samir': 'səmˈiːɹ', 'Badr': 'bˈɑːdɚ',
    'Amal': 'əmˈɑːl', 'Riyadh': 'ɹiːjˈɑːd', 'Abha': 'ˈæbhɑː', 'Dammam': 'dæmˈæm', 'Jizan': 'dʒiːzˈɑːn',
    'Faisal': 'fˈaɪsəl', 'Jeddah': 'dʒˈɛdə', 'Khalid': 'xˈɑːlɪd', 'Fahad': 'fˈɑːhæd', 'Mona': 'mˈoʊnə',
    'Jean': 'ʒˈɑːn',
    'Fournier': 'fʊɹnjˈeɪ',
    'Ketan': 'kˈeɪtɑːn',
    'Mumbai': 'mʊmbˈaɪ',
    'Delhi': 'dˈɛli',
    'Francisco': 'fɹænsˈɪskoʊ',
    'Ramirez': 'ɹɑːmˈiɹɛs',
    'Pancho': 'pˈɑːntʃoʊ',
    'Ghazali': 'ɡɑːzˈɑːli',
    'Ibrahim': 'ɪbɹɑːhˈiːm',
    'Faris': 'fˈɑːɹɪs',
    'Hussain': 'hʊsˈeɪn',
    'Saleh': 'sˈɑːlɛ',
    'Rajesh': 'ɹˈɑːdʒɛʃ',
    'Narwal': 'nˈɑːɹwɑːl',
    'Jinho': 'dʒˈɪnhoʊ',
    'Yousef': 'jˈuːsɛf',
    'Qassim': 'ɡˈɑːsɪm',
    'Gutierrez': 'ɡuːtjˈɛɹɛs',
    'Fadwa': 'fˈɑːdwɑː',
    'Hameed': 'hɑːmˈiːd',
    'Adnan': 'ˈɑːdnɑːn',
    'Fahd': 'fˈɑːhd',
    'Maha': 'mˈɑːhɑː',
    'Walid': 'wɑːlˈiːd',
    'Majid': 'mˈɑːdʒɪd',
    'Imad': 'ɪmˈɑːd',
    'Mariam': 'mˈɑːɹjɑːm',
    'Yahya': 'jˈɑːhjɑː',
    'Farah': 'fˈɑːɹɑː',
    'Refaa': 'ɹɛfˈɑːʔ',
    'Miró': 'miɹˈoʊ',
    'Kufic': 'kˈuːfɪk',
    'Thuluth': 'θˈʊluːθ',
    'Naskh': 'nˈæsk',
    "Ruq'ah": 'ɹˈʊkɑː',
    'Diwani': 'dɪwˈɑːni',
    "Ta'liq": 'tˈɑːlɪk',
    "Qur'an": 'kʊɹˈɑːn',
    "Qur'anic": 'kʊɹˈɑːnɪk',
    'Raffi': 'ɹˈɑːfi',
    'Dooley': 'dˈuːli',
    'Kim': 'kˈɪm',
    'Wang': 'wˈɑːŋ',
    'Yao': 'jˈaʊ',
    'Chen': 'tʃˈɛn',
    'Hong Kong': 'hɑːŋ kˈɑːŋ',
    'Seoul': 'sˈoʊl',
    'Mitch': 'mˈɪtʃ',
    'Rhinoviruses': 'ɹˈaɪnoʊvˌaɪɹəsᵻz',
    'Lim-Yo-Hwan': 'lˈɪm jˈoʊ hwˈɑːn',
    'Choi': 'tʃˈɔɪ',
    'Yeon-Sung': 'jˈʌn sˈʌŋ',
    'Suh-Ji-Houn': 'sˈʌ dʒˈiː hˈaʊn',
    'Khan': 'kˈɑːn',
    'COEX': 'kˈoʊɛks',
    'Peru': 'pɚɹˈuː',
    'Inca': 'ˈɪŋkə',
    'Kola': 'kˈoʊlə',
    'Gino': 'dʒˈiːnoʊ',
    'McArabia': 'mækɚɹˈeɪbiːə',
    'KSA': 'kˈeɪɛsˈeɪ',
    'Jordan': 'dʒˈɔːɹdən',
    'Vesuvius': 'vɪsˈuːviəs',
    'Mahmoud': 'mɑːmˈuːd',
    'Badria': 'bædɹˈiːə',
    'Sahar': 'sɑːhˈɑːɹ',
    'Majida': 'mɑːdʒˈiːdə',
    'Jamal': 'dʒɑːmˈɑːl',
    'Asma': 'ˈæsmɑː',
    'Hanan': 'hɑːnˈɑːn',
    'Aisha': 'ˈɑːɪʃə',
    'Ahmed': 'ˈɑːhmɛd',
    'Fatima': 'fˈɑːtɪmə',
    'Rovaniemi': 'ɹˈoʊvənjˌɛmi',
    'Coyoacan': 'kˌɔɪoʊɐkˈɑːn',
    'Kahlo': 'kˈɑːloʊ',
    'Hispaniola': 'hˌɪspænjˈoʊlə',
    'Hannun': 'hˈɑːnʊn',
    'Musa': 'mˈuːsɑː',
    'Hassan': 'hˈɑːsɑːn',
    'Jasem': 'dʒˈɑːsɪm',
    'Tariq': 'tˈɑːɹɪk',
    'Ashraf': 'ˈɑːʃɹɑːf',
    'Nasr': 'nˈɑːsɚ',
    'Fadi': 'fˈɑːdi',
    'Salman': 'sælmˈɑːn',
    'Abdulaziz': 'ɑːbdʊlɑːzˈiːz',
    'Makkah': 'mˈækə',
    'Tabuk': 'tɑːbˈuːk',
    'Al-Ahsa': 'ɑːl ˈɑːhsɑː',
    'Hima': 'hˈiːmɑː',
    'Marwah': 'mˈɑːɹwɑː',
    'Naseef': 'nɑːsˈiːf',
    'Bayt': 'bˈaɪt',
    'Al-Balad': 'ɑːl bɑːlˈɑːd',
    'Raouf': 'ɹɑːˈuːf',
    'Al-Zahrawi': 'ɑːl zɑːhɹˈɑːwi',
    'Asir': 'ɑːsˈiːɹ',
    'Futaleufu': 'fuːtɑːlɛfˈuː',
    'Lumière': 'lˌuːmiːˈɛɹ',
    'Méliès': 'meɪliːˈɛs',
    'Moctezuma': 'mɑːktɪzˈuːmə',
    'Hernán': 'ɛɹnˈɑːn',
    'Nestlé': 'nˈɛsleɪ',
    'Dubai': 'duːbˈaɪ',
    'Hawaii': 'həwˈaɪi',
    'Tabasco': 'təbˈæskoʊ',
    'Amman': 'ɑːmˈɑːn',
    'Kano': 'kˈɑːnoʊ',
    'Penang': 'pɪnˈæŋ',
    'UNESCO': 'juːnˈɛskoʊ',
    'Zugspitze': 'tsˈʊɡʃpɪtsə',
    'Garmisch-Partenkirchen': 'ɡˈɑːɹmɪʃ pˈɑːɹtənkˌɪɹkən',
    'Gutenberg': 'ɡˈuːtənbɜːɡ',
    'Sao Paulo': 'sɑːʊ pˈaʊloʊ',
}
# أصواتُ الحروف (Phonics) بالـ IPA — الوقفيّة تُتبَعُ بشوا خفيفة كما في تعليم الأطفال
SOUNDS = {
    'a': 'æ', 'b': 'bə', 'c': 'kə', 'd': 'də', 'e': 'ɛ', 'f': 'fff', 'g': 'ɡə', 'h': 'hə', 'i': 'ɪ', 'j': 'dʒə',
    'k': 'kə', 'l': 'lll', 'm': 'mmm', 'n': 'nnn', 'o': 'ɑː', 'p': 'pə', 'q': 'kwə', 'r': 'ɹɹɚ', 's': 'sss', 't': 'tə',
    'u': 'ʌ', 'v': 'vvv', 'w': 'wə', 'x': 'ks', 'y': 'jə', 'z': 'zzz',
    'a_e': 'eɪ', 'i_e': 'aɪ', 'o_e': 'oʊ', 'u_e': 'juː', 'e_e': 'iː', 'ee': 'iː', 'ea': 'iː', 'ie': 'aɪ',
    'ai': 'eɪ', 'ay': 'eɪ', 'oa': 'oʊ', 'oe': 'oʊ', 'ow': 'oʊ', 'ou': 'aʊ', 'oi': 'ɔɪ', 'oy': 'ɔɪ', 'ue': 'uː', 'ui': 'uː',
    'ar': 'ɑːɹ', 'or': 'ɔːɹ', 'er': 'ɚ', 'ir': 'ɚ', 'ur': 'ɚ', 'ere': 'ɛɹ', 'ear': 'ɛɹ', 'air': 'ɛɹ',
    'sh': 'ʃʃʃ', 'ch': 'tʃə', 'th': 'θθθ', 'ph': 'fff', 'wh': 'wə', 'ng': 'ŋ', 'nk': 'ŋk', 'ck': 'kə', 'kn': 'nnn',
    'cl': 'klə', 'cr': 'kɹə', 'gr': 'ɡɹə', 'gl': 'ɡlə', 'sn': 'snə', 'tr': 'tɹə', 'dr': 'dɹə', 'pl': 'plə', 'bl': 'blə',
    'iz': 'ɪz', 'Iz': 'ɪz', 'ız': 'ɪz', 'ow2': 'aʊ',
}

def norm(s):
    s = re.sub(r'[’‘`´]', "'", s); s = re.sub(r'[“”]', '"', s); s = s.replace('…', '...')
    return re.sub(r'\s+', ' ', s).strip()

_k = None
def K():
    global _k
    if _k is None:
        from kokoro_onnx import Kokoro
        _k = Kokoro(f'{KDIR}/kokoro-v1.0.onnx', f'{KDIR}/voices-v1.0.bin')
    return _k

def style(base):
    k = K()
    if isinstance(base, str): return k.get_voice_style(base)
    return sum(k.get_voice_style(v) * w for v, w in base.items())

TOK = re.compile(r'/([A-Za-zıI_2]+)/|\b(' + '|'.join(sorted(NAMES, key=len, reverse=True)) + r")\b|\{([A-Z])\}")
LETTERS = re.compile(r'^[A-Za-z](?:[\s,.-]+[A-Za-z])*[.!]?$')
def phonemes(text, voice):
    lang = 'en-gb' if VOICES[voice][0].startswith('b') and isinstance(VOICES[voice][0], str) else 'en-us'
    """نصٌّ → فونيمات: الأجزاءُ العاديّة بـ espeak، والأصواتُ /x/ وأسماءُ العلمِ من القواميس أعلاه."""
    k = K(); t = norm(text)
    if voice == 'ln':  # اسمُ الحرف
        return k.tokenizer.phonemize(t.upper())
    if voice == 'ph':
        m = re.fullmatch(r'/(.+)/', t); key = m.group(1) if m else t.lower()
        return SOUNDS.get(key, SOUNDS.get(key.lower(), key))
    if re.fullmatch(r'(?:([A-Z])([a-z])\s*)+[.!]?', t) and all(a.lower() == b for a, b in re.findall(r'([A-Z])([a-z])', t)):  # Aa Bb Cc
        return ', '.join(k.tokenizer.phonemize(a) for a, b in re.findall(r'([A-Z])([a-z])', t)) + '.'
    if LETTERS.match(t) and len(t) > 1 or re.fullmatch(r'[A-Z]', t):  # سطرُ حروف: A B C D …
        return ', '.join(k.tokenizer.phonemize(L.upper()) for L in re.findall(r'[A-Za-z]', t)) + '.'
    t = re.sub(r'\b([A-Za-z])\b(?=\s+says\b)', lambda m: '{' + m.group(1).upper() + '}', t)
    t = re.sub(r'(?<=\w)/(?=\w)', ', ', t)
    out, last = [], 0
    for m in TOK.finditer(t):
        if m.group(1) and m.group(1) not in SOUNDS:
            continue  # ليس صوتَ حرف: يبقى نصًّا عاديًّا
        seg = t[last:m.start()]
        if seg.strip(): out.append(k.tokenizer.phonemize(seg, lang))
        out.append(SOUNDS[m.group(1)] if m.group(1) else NAMES[m.group(2)] if m.group(2) else k.tokenizer.phonemize(m.group(3)))
        # احتفظْ بعلامةِ الترقيمِ التالية
        last = m.end()
    seg = t[last:]
    if seg.strip(): out.append(k.tokenizer.phonemize(seg, lang))
    ph = ' '.join(x.strip() for x in out if x.strip())
    return re.sub(r'\s+([,.!?;:])', r'\1', ph)

def synth(voice, text, out_mp3):
    base, speed, pitch = VOICES[voice]
    ph = phonemes(text, voice)
    lang = 'en-gb' if isinstance(base, str) and base.startswith('b') else 'en-us'
    s, sr = K().create(ph, voice=style(base), speed=speed, lang=lang, is_phonemes=True)
    pad = np.zeros(int(sr * .18), dtype=np.float32)
    s = np.concatenate([pad, s, pad])
    with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f: wav = f.name
    sf.write(wav, s, sr)
    af = f'rubberband=pitch={pitch}:formant=shifted,' if pitch != 1.0 else ''
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-af', af + 'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=24000',
                    '-ac', '1', '-codec:a', 'libmp3lame', '-b:a', '40k', out_mp3], check=True)
    os.unlink(wav)

def main(gdir, listfile):
    pairs = json.load(open(listfile, encoding='utf-8'))
    os.makedirs(CACHE, exist_ok=True); os.makedirs(f'{gdir}/audio', exist_ok=True)
    idx, seen, n_new = {}, {}, 0
    for v, t in pairs:
        key = f'{v}|{norm(t)}'
        if key in idx: continue
        h = hashlib.sha1(f'v4|{v}|{norm(t)}|{VOICES[v]}'.encode()).hexdigest()[:12]
        c = f'{CACHE}/{h}.mp3'
        if not os.path.exists(c) or os.path.getsize(c) < 500:
            synth(v, t, c); n_new += 1
            if n_new % 50 == 0: print('…', n_new, flush=True)
        fid = h
        dst = f'{gdir}/audio/{fid}.mp3'
        if not os.path.exists(dst):
            import shutil; shutil.copyfile(c, dst)
        idx[key] = fid
    keep = set(idx.values())
    for f in os.listdir(f'{gdir}/audio'):
        if f.endswith('.mp3') and f[:-4] not in keep: os.unlink(f'{gdir}/audio/{f}')
    json.dump(idx, open(f'{gdir}/audio/index.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print(f'audio: {len(idx)} clips ({n_new} new)')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
