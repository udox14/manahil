#!/usr/bin/env python3
"""Bangun ../data.json dari sumber/manahil.txt (export Syamilah, cet. 3 Isa al-Babi al-Halabi).

  python3 sumber/parse.py           -> tulis data.json + sumber/laporan-parse.txt
  python3 sumber/parse.py --cek     -> hanya laporan, tidak menulis data.json
  python3 sumber/parse.py --paksa   -> tetap menulis walau unit yang SUDAH disyarah bergeser (hanya atas izin Udox)

Langkah:
  1. Pecah teks per halaman cetak. Penanda "(j/h)" di Syamilah MENUTUP halaman j/h.
  2. Hasyiyah (catatan kaki az-Zarqani) di bawah "_____" dipetakan ke angka rujukan yang menempel di teks
     (contoh: "أيضا1." atau "{1وَلا"). Nomor diulang per unit: <sup class="fn">n</sup>.
  3. Paragraf yang terpotong pergantian halaman disambung lagi.
  4. Judul: label daftar isi Syamilah (pola "judul / ... / judul") dibuang; sub-judul dideteksi heuristik
     lalu dikoreksi dengan koreksi.json. Sub-judul tampil di matan sebagai <p class="sh">.
  5. Unit: gabungan sub-bagian sampai ±5.000 huruf (maks ±9.000); bagian yang sangat panjang dipecah di batas paragraf.

koreksi.json:
  {"bukan_judul": ["teks baris persis", ...],      -> baris yang keliru dianggap sub-judul
   "judul": ["teks baris persis", ...],            -> baris yang harus dianggap sub-judul
   "pecah_sebelum": ["awal teks paragraf", ...],   -> paksa unit baru dimulai di paragraf ini
   "gabung_sebelum": ["awal teks paragraf", ...]}  -> larang unit baru dimulai di paragraf ini
"""
import json, os, re, sys, glob, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, 'manahil.txt')
KOR = os.path.join(HERE, 'koreksi.json')
OUT = os.path.join(ROOT, 'data.json')
REP = os.path.join(HERE, 'laporan-parse.txt')

TARGET, MAXC, MINTAIL = 5000, 9000, 1500
PG = re.compile(r'^\((\d)/(\d+)\)$')
ORD = ['الحادي عشر', 'الثاني عشر', 'الثالث عشر', 'الرابع عشر', 'الخامس عشر', 'السادس عشر', 'السابع عشر',
       'الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس', 'السادس', 'السابع', 'الثامن', 'التاسع', 'العاشر']
NUM = {'الأول': 1, 'الثاني': 2, 'الثالث': 3, 'الرابع': 4, 'الخامس': 5, 'السادس': 6, 'السابع': 7, 'الثامن': 8,
       'التاسع': 9, 'العاشر': 10, 'الحادي عشر': 11, 'الثاني عشر': 12, 'الثالث عشر': 13, 'الرابع عشر': 14,
       'الخامس عشر': 15, 'السادس عشر': 16, 'السابع عشر': 17}
MAB = re.compile(r'^المبحث (%s)\s*:?\s*(.*)$' % '|'.join(ORD))
MAB_ID = ['Muqaddimah Penulis', "Makna 'Ulumul Qur'an", "Sejarah 'Ulumul Qur'an dan Lahirnya Istilahnya",
          "Turunnya Al-Qur'an", "Ayat yang Pertama dan Terakhir Turun", 'Asbabun Nuzul',
          "Turunnya Al-Qur'an atas Tujuh Huruf", 'Makki dan Madani', "Pengumpulan Al-Qur'an dan Sejarahnya",
          'Tertib Ayat dan Surah', "Penulisan Al-Qur'an, Rasm, dan Mushaf", "Qira'at, Para Qurra', dan Syubhatnya",
          'Tafsir dan Para Mufassir', "Terjemah Al-Qur'an dan Hukumnya", 'Naskh', 'Muhkam dan Mutasyabih',
          "Uslub Al-Qur'an", "I'jaz Al-Qur'an"]
AR_CH = '؀-ۿ'
FNREF = re.compile(r'(?<=[%s{}()"»\]])(\d{1,2})(?=[\s.,،:؛!?؟}{()"«»\[\]%s-]|$)' % (AR_CH, AR_CH))
JN_RX = [('syubhat', r'شبه'), ("ta'rif", r'معنى|تعريف|الاصطلاح|في اللغة|حقيقة|مدلول'),
         ('khilaf', r'أقوال|المذهب|مذاهب|آراء|الرأي|خلاف|الراجح|المختار'),
         ('tarikh', r'عهد|تاريخ|جمع القرآن|أبي بكر|عثمان|طبقات|نشأة')]


def load_kor():
    if os.path.exists(KOR):
        k = json.load(open(KOR, encoding='utf-8'))
    else:
        k = {}
    for f in ('bukan_judul', 'judul', 'pecah_sebelum', 'gabung_sebelum'):
        k.setdefault(f, [])
    return k


def read_lines():
    t = open(SRC, encoding='utf-8-sig').read().replace('\r', '')
    L = t.split('\n')
    # buang header Syamilah sampai "تصدير الطبعة الثالثة"
    start = next(i for i, l in enumerate(L) if l.strip().startswith('تصدير الطبعة الثالثة'))
    L = L[start:]
    drop = set()
    for i, l in enumerate(L):
        if l.strip() == '...':
            drop.add(i)
            if i >= 1: drop.add(i - 1)
            if i >= 2 and i + 1 < len(L) and L[i - 2].strip() == L[i + 1].strip(): drop.add(i - 2)
    out = []
    for i, l in enumerate(L):
        s = l.strip()
        if i in drop or s in ('المجلد الأول', 'المجلد الثاني'): continue
        out.append(s)
    return out


def pages(L):
    """-> list of (pg 'j/h', body_lines, {n: footnote})"""
    res, body, foot, infoot, lastn = [], [], {}, False, None
    for s in L:
        m = PG.match(s)
        if m:
            res.append(('%s/%s' % m.groups(), body, foot))
            body, foot, infoot, lastn = [], {}, False, None
            continue
        if s.startswith('_____'):
            infoot = True; continue
        if infoot:
            mm = re.match(r'^(\d{1,2})\s+(.*)$', s)
            if mm:
                lastn = int(mm.group(1)); foot[lastn] = mm.group(2).strip()
            elif s and lastn is not None:
                foot[lastn] += ' ' + s
            continue
        body.append(s)
    if body: res.append(('?', body, foot))
    return res


def is_heading(s, nxt_len, kor):
    if s in kor['bukan_judul']: return False
    if s in kor['judul']: return True
    if not s or len(s) >= 70 or len(s.split()) > 10: return False
    if s.endswith(('.', '،', ',')) or '...' in s or '{' in s: return False
    if re.match(r'^\d+\s', s): return False
    return nxt_len > 120


def build(kor, rep):
    L = read_lines()
    P = pages(L)
    # paragraf: (text_with_placeholders, kind, pages, fnmap)
    paras = []
    fn_unmatched = 0
    for pi, (pg, body, foot) in enumerate(P):
        used = set()
        lines = [x for x in body if x]
        for li, s in enumerate(lines):
            def rep_fn(m):
                n = int(m.group(1))
                if n in foot and n not in used:
                    used.add(n)
                    return '%s|%d' % (pi, n)
                return m.group(0)
            t = FNREF.sub(rep_fn, s) if foot else s
            cont = (li == 0 and paras and paras[-1]['open'])
            if cont:
                p = paras[-1]
                p['t'] += ' ' + t; p['pg'].append(pg)
            else:
                paras.append({'t': t, 'pg': [pg], 'open': False})
            # paragraf terbuka bila baris terakhir halaman tidak diakhiri tanda akhir kalimat
            paras[-1]['open'] = (li == len(lines) - 1) and not re.search(r'[.:!؟?»"\)}]$', t)
        for n, h in sorted(foot.items()):
            if n not in used and paras:
                # rujukan tidak ditemukan di teks: tempel di akhir paragraf terakhir halaman ini
                fn_unmatched += 1
                paras[-1]['t'] += '\uE000%d|%d\uE001' % (pi, n)
                rep.append('HASYIYAH DITEMPEL DI AKHIR PARAGRAF  hlm %s  [%d] %s' % (pg, n, h[:70]))
        FOOT[pi] = (pg, foot)
    rep.append('Hasyiyah tanpa rujukan di teks (ditempel di akhir paragraf): %d' % fn_unmatched)
    return paras


FOOT = {}


def plain(t):
    t = re.sub('[^]*', '', t)
    return t


def segment(paras, kor, rep):
    """Kelompokkan ke mabhats + tandai sub-judul."""
    MBS = [{'kn': 0, 'ar': 'تصدير الطبعة الثالثة ومقدمة المؤلف', 'id': MAB_ID[0], 'ps': []}]
    for i, p in enumerate(paras):
        s = p['t'].strip()
        m = MAB.match(plain(s))
        if m:
            kn = NUM[m.group(1)]
            if kn != MBS[-1]['kn']:
                MBS.append({'kn': kn, 'ar': plain(s).strip(), 'id': MAB_ID[kn], 'ps': []})
            continue
        nxt = len(plain(paras[i + 1]['t'])) if i + 1 < len(paras) else 0
        p['sh'] = is_heading(plain(s), nxt, kor)
        MBS[-1]['ps'].append(p)
    if len(MBS) != 18:
        rep.append('GALAT: jumlah mabhats %d (harus 17 + muqaddimah)' % (len(MBS) - 1))
    return MBS


def to_html(t, fnc):
    """placeholder -> <sup class="fn">n</sup> (nomor per unit), ayat {…} -> <span class="q">﴿…﴾</span>"""
    def f(m):
        pi, n = m.group(1).split('|')
        pg, foot = FOOT[int(pi)]
        fnc.append({'n': len(fnc) + 1, 'h': foot[int(n)], 'pg': pg})
        return '<sup class="fn">%d</sup>' % len(fnc)
    t = t.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    t = re.sub(r'\{\s*([^{}]+?)\s*\}', lambda m: '<span class="q">﴿%s﴾</span>' % m.group(1).strip(), t)
    t = re.sub('([^]*)', f, t)
    return t


def guess_jn(title, text):
    for jn, rx in JN_RX:
        if re.search(rx, title): return jn
    head = text[:600]
    for jn, rx in JN_RX[2:]:
        if re.search(rx, head): return jn
    return 'bayan'


HADITH = re.compile(r'أخرجه|أخرج |رواه|روى |حديث|صلى الله عليه وسلم\s*:|قال رسول الله|عن (?:ابن |أبي |أنس|عائشة|عمر|علي|زيد)')


def units_of(mb, kor, rep):
    ps = mb['ps']
    # segmen = sub-judul + paragraf sesudahnya
    segs, cur = [], []
    for p in ps:
        force = any(plain(p['t']).startswith(x) for x in kor['pecah_sebelum'])
        if (p.get('sh') or force) and cur:
            segs.append(cur); cur = []
        cur.append(p)
    if cur: segs.append(cur)
    ln = lambda g: sum(len(plain(p['t'])) for p in g)
    groups, acc, g = [], 0, []
    for s in segs:
        nojoin = any(plain(s[0]['t']).startswith(x) for x in kor['gabung_sebelum'])
        if g and not nojoin and (acc >= TARGET or acc + ln(s) > MAXC):
            groups.append(g); g, acc = [], 0
        g += s; acc += ln(s)
    if g:
        if groups and acc < MINTAIL: groups[-1] += g
        else: groups.append(g)
    # pecah grup raksasa di batas paragraf
    out = []
    for g in groups:
        if ln(g) <= MAXC * 1.35:
            out.append(g); continue
        part, a = [], 0
        for p in g:
            part.append(p); a += len(plain(p['t']))
            if a >= TARGET * 1.15:
                out.append(part); part, a = [], 0
        if part:
            if a < MINTAIL and out: out[-1] += part
            else: out.append(part)
    return out


def main():
    kor = load_kor(); rep = []
    paras = build(kor, rep)
    MBS = segment(paras, kor, rep)
    J = {'meta': {'kitab': 'مناهل العرفان في علوم القرآن', 'penulis': 'محمد عبد العظيم الزرقاني (ت 1367هـ)',
                  'cetakan': 'Isa al-Babi al-Halabi, cet. ke-3, 2 juz (via al-Maktabah asy-Syamilah)'},
         'JUZ': [{'n': 1, 'ar': 'الجزء الأول', 'id': 'Juz Pertama', 'dari': 0, 'sampai': 11},
                 {'n': 2, 'ar': 'الجزء الثاني', 'id': 'Juz Kedua', 'dari': 12, 'sampai': 17}],
         'MABHATS': []}
    tot_u = tot_fn = 0
    for mb in MBS:
        kn = mb['kn']
        M = {'kn': kn, 'jz': 1 if kn <= 11 else 2, 'ar': mb['ar'], 'id': mb['id'], 'heads': [], 'u': []}
        for ui, g in enumerate(units_of(mb, kor, rep), 1):
            fnc, html, hp = [], [], None
            for p in g:
                if p.get('sh'):
                    M['heads'].append({'i': len(M['heads']), 'lv': 1, 'ar': plain(p['t']).strip().rstrip(':')})
                    if hp is None: hp = len(M['heads']) - 1
                    html.append('<p class="sh">%s</p>' % to_html(p['t'].rstrip(':'), fnc))
                elif ' ... ' in p['t'] and len(p['t']) < 160:
                    html.append('<p class="syi">%s</p>' % to_html(p['t'], fnc))
                else:
                    html.append('<p>%s</p>' % to_html(p['t'], fnc))
            if hp is None and M['heads']: hp = len(M['heads']) - 1   # lanjutan sub-judul sebelumnya
            pt = ' '.join(plain(p['t']) for p in g)
            pgs = [x for p in g for x in p['pg'] if x != '?']
            first = next((plain(p['t']) for p in g if not p.get('sh')), pt)
            title = next((plain(p['t']) for p in g if p.get('sh')), '')
            uid = '%02d-%03d' % (kn, ui)
            M['u'].append({'id': uid, 'hp': hp, 'pg': (pgs[0] + ('–' + pgs[-1] if pgs[-1] != pgs[0] else '')) if pgs else '',
                           'mt': ''.join(html), 'fn': fnc, 'len': len(re.sub(r'\s+', ' ', pt)),
                           'jn': guess_jn(title, pt), 'ay': len(re.findall(r'\{', pt)),
                           'hd': sum(1 for p in g if HADITH.search(plain(p['t']))),
                           'tar': ' '.join(first.split()[:7]),
                           'sig': hashlib.md5(pt[:400].encode()).hexdigest()[:10]})
            tot_fn += len(fnc)
        tot_u += len(M['u'])
        J['MABHATS'].append(M)
        rep.append('M%02d %-45s %3d unit %3d judul  hlm %s' % (kn, mb['id'][:45], len(M['u']), len(M['heads']),
                                                             M['u'][0]['pg'].split('–')[0] if M['u'] else '-'))
    rep.insert(0, 'Total: %d mabhats (+muqaddimah), %d unit, %d hasyiyah' % (len(J['MABHATS']) - 1, tot_u, tot_fn))
    # pengaman: unit yang sudah disyarah tidak boleh bergeser
    if os.path.exists(OUT):
        old = json.load(open(OUT, encoding='utf-8'))
        oldsig = {u['id']: u['sig'] for m in old['MABHATS'] for u in m['u']}
        newsig = {u['id']: u['sig'] for m in J['MABHATS'] for u in m['u']}
        done = [os.path.basename(f)[:-5] for f in glob.glob(os.path.join(ROOT, 'syarah', '[0-9][0-9]', '[0-9][0-9]-[0-9][0-9][0-9].json'))]
        moved = [d for d in done if oldsig.get(d) != newsig.get(d)]
        if moved:
            rep.append('BERGESER (sudah disyarah): ' + ', '.join(sorted(moved)))
            if '--paksa' not in sys.argv and '--cek' not in sys.argv:
                open(REP, 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
                print('\n'.join(rep[:3]))
                print('DITOLAK: %d unit yang sudah disyarah akan bergeser (%s). Perbaiki koreksi.json atau --paksa atas izin Udox.'
                      % (len(moved), ', '.join(sorted(moved)[:8])))
                sys.exit(1)
    open(REP, 'w', encoding='utf-8').write('\n'.join(rep) + '\n')
    if '--cek' not in sys.argv:
        json.dump(J, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    print('\n'.join(r for r in rep if not r.startswith('HASYIYAH DITEMPEL')))


if __name__ == '__main__':
    main()
