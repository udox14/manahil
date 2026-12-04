#!/usr/bin/env python3
"""Pustaka bersama untuk ambil.py, cari.py, cek_mutu.py, build.py. Tidak dijalankan langsung."""
import json, os, re, difflib, collections
try:
    import sys; sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, *a)

# ------------------------------------------------------------------ kerangka
_J = None
def data():
    global _J
    if _J is None:
        _J = json.load(open(P('data.json'), encoding='utf-8'))
    return _J

def mabhats():
    return data()['MABHATS']

def units():
    """{uid: (mabhats, unit)}"""
    return {u['id']: (m, u) for m in mabhats() for u in m['u']}

def order():
    return [u['id'] for m in mabhats() for u in m['u']]

def plain(h):
    h = re.sub(r'<sup class="fn">(\d+)</sup>', r' [\1]', h or '')
    h = re.sub(r'<p class="sh">(.*?)</p>', r'\n  ### \1\n  ', h)
    h = re.sub(r'</p>\s*<p[^>]*>', '\n  ', h)
    return re.sub(r'<[^>]+>', '', h).strip()

def text_len(h):
    return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip())

# ------------------------------------------------------------------ normalisasi Arab
DIAC = re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭـ]')
WORD = re.compile(r'[ء-يٱً-ٰٟۖ-ۭـ]+')

def nw(w, alif=True):
    """normalisasi satu kata: tanpa harakat/tanda mushaf, hamzah & alif disatukan, ى=ي, ة=ه.
    alif=False membuang alif sama sekali (untuk membandingkan rasm Utsmani dengan imla'i)."""
    w = DIAC.sub('', w)
    w = re.sub('[أإآٱ]', 'ا', w)
    w = w.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    w = re.sub(r'[^ء-ي]', '', w)
    if not alif:
        w = w.replace('ا', '').replace('و', '').replace('ي', '')
    return w

def words(t, alif=True):
    return [x for x in (nw(m, alif) for m in WORD.findall(t or '')) if x]

# ------------------------------------------------------------------ Al-Qur'an (sumber/quran.json, rasm Utsmani QuranEnc + terjemah Kemenag)
_Q = None
def quran():
    global _Q
    if _Q is None:
        _Q = json.load(open(P('sumber', 'quran.json'), encoding='utf-8'))
        _Q['_w'] = {k: words(v, False) for k, v in _Q['ayat'].items()}
    return _Q

def ayat_ref_ok(ref):
    return ref in quran()['ayat']

def ayat_ref_parse(r):
    """'2:281' atau '2:281-282' -> daftar kunci"""
    m = re.fullmatch(r'(\d{1,3}):(\d{1,3})(?:-(\d{1,3}))?', r.strip())
    if not m: return []
    s, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2))
    return ['%d:%d' % (s, i) for i in range(a, b + 1)]

def ayat_match(text, ref):
    """Rasio kata kutipan yang cocok berurutan dengan ayat (rangkaian ayat) pada ref. 0..1"""
    keys = ayat_ref_parse(ref)
    if not keys or not all(k in quran()['ayat'] for k in keys): return -1
    src = [w for k in keys for w in quran()['_w'][k]]
    qw = words(text, False)
    if not qw: return 0
    sm = difflib.SequenceMatcher(None, qw, src, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(qw)

def cari_ayat(text, n=5):
    """Cari ayat yang paling cocok dengan potongan teks (imla'i/Utsmani). -> [(rasio, ref)]"""
    Q = quran(); qw = words(text, False)
    if len(qw) < 2: return []
    first = qw[:3]
    res = []
    for k, aw in Q['_w'].items():
        if not any(w in aw for w in first): continue
        sm = difflib.SequenceMatcher(None, qw, aw, autojunk=False)
        r = sum(b.size for b in sm.get_matching_blocks()) / len(qw)
        if r >= 0.6: res.append((r, k))
    res.sort(key=lambda x: (-x[0], [int(z) for z in x[1].split(':')]))
    return res[:n]

def surah_name(n):
    s = quran()['surah'][int(n) - 1]
    return s['lat']

# ------------------------------------------------------------------ kitab pembanding (al-Itqan, al-Burhan) dari OpenITI
BANDING = {
    'itqan': dict(file='itqan.txt', nama="al-Itqan fi 'Ulum al-Qur'an", pengarang='as-Suyuthi (w. 911 H)', mulai=177,
                  cite=re.compile(r"Itqan")),
    'burhan': dict(file='burhan.txt', nama="al-Burhan fi 'Ulum al-Qur'an", pengarang='az-Zarkasyi (w. 794 H)', mulai=312,
                   cite=re.compile(r"Burhan")),
}
_B = {}
def banding(key):
    """-> dict(L=lines, PG=[halaman per baris 'j/h'], W=[kata], LN=[baris per kata], G=4-gram index, H=[(baris, judul)])
    Baris sebelum 'mulai' (pengantar muhaqqiq modern) tidak diindeks: tidak boleh dikutip."""
    if key in _B: return _B[key]
    cfg = BANDING[key]
    L = open(P('sumber', cfg['file']), encoding='utf-8').read().split('\n')
    # PageVxxPyyy menutup halaman yyy: baris sebelum penanda = halaman itu
    PG = [''] * len(L); marks = []
    for i, l in enumerate(L):
        for m in re.finditer(r'PageV(\d+)P(\d+)', l):
            marks.append((i, '%d/%d' % (int(m.group(1)), int(m.group(2)))))
    j = 0
    for i in range(len(L)):
        while j < len(marks) and marks[j][0] < i: j += 1
        PG[i] = marks[j][1] if j < len(marks) else ''
    W, LN = [], []
    for i, l in enumerate(L):
        if i < cfg['mulai'] or l.startswith('#META'): continue
        for m in WORD.findall(re.sub(r'PageV\d+P\d+|\bms\d+\b', ' ', l)):
            x = nw(m)
            if x: W.append(x); LN.append(i)
    G = collections.defaultdict(list)
    for i in range(len(W) - 4): G[tuple(W[i:i + 4])].append(i)
    H = [(i, re.sub(r'\s*\bms\d+\b\s*', ' ', l[6:]).strip()) for i, l in enumerate(L) if l.startswith('### |') and i >= cfg['mulai'] - 2]
    _B[key] = dict(L=L, PG=PG, W=W, LN=LN, G=G, H=H, cfg=cfg)
    return _B[key]

def bersih(l):
    l = re.sub(r'^(~~|# |###\s*[|$]+\s*)', '', l)
    l = re.sub(r'\s*\bms\d+\b\s*', ' ', l)
    return l

def cocok_kutipan(key, q):
    """Cocokkan kutipan Arab ke sumber pembanding. -> (rasio, [halaman])"""
    B = banding(key)
    qw = words(q)
    if len(qw) < 4: return 0, []
    best, seen = (0, None), set()
    for off in range(0, len(qw) - 3):
        for p in B['G'].get(tuple(qw[off:off + 4]), [])[:400]:
            s = max(0, p - off)
            if s in seen: continue
            seen.add(s)
            sm = difflib.SequenceMatcher(None, qw, B['W'][s:s + len(qw) + 3], autojunk=False)
            r = sum(b.size for b in sm.get_matching_blocks()) / len(qw)
            if r > best[0]: best = (r, s)
        if best[0] >= 0.98: break
    if best[1] is None: return 0, []
    s = best[1]
    pages = sorted({B['PG'][B['LN'][i]] for i in range(s, min(len(B['LN']), s + len(qw))) if B['PG'][B['LN'][i]]},
                   key=lambda x: tuple(int(z) for z in x.split('/')))
    return best[0], pages

def peta_banding():
    f = P('sumber', 'banding-peta.json')
    return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}

def rentang_bab(key, baris):
    """Rentang baris satu bab (heading di baris 'baris' sampai heading setingkat berikutnya)."""
    B = banding(key)
    hs = [h[0] for h in B['H']]
    nxt = [h for h in hs if h > baris and B['L'][h].startswith('### |') and 'النوع' in B['L'][h] and 'تابع' not in B['L'][h]]
    return baris, (nxt[0] if nxt else len(B['L']))

# ------------------------------------------------------------------ tokoh
def tokoh():
    f = P('syarah', 'tokoh.json')
    return json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}

# ------------------------------------------------------------------ penanda catatan kritis wajib
KRITIS_RX = re.compile(r'العقل الباطن|الأرواح|الروحي|التنويم|المغناطيسي|استحضار|الكلام النفسي|الاستواء|آيات الصفات|متشابه الصفات|'
                       r'التأويل|المفوضة|علم النفس|الطبيعة والكيمياء|إعجاز علمي|الكونيات|المستشرق|ترجمة القرآن|الوحي النفسي')

def kritis(u):
    return sorted(set(KRITIS_RX.findall(re.sub(r'<[^>]+>', '', u['mt']))))
