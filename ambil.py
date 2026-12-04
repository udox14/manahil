#!/usr/bin/env python3
"""Keluarkan bahan kerja dalam bentuk ringkas (JANGAN membaca data.json / sumber/*.txt / dist langsung).

Pakai:
  python3 ambil.py --daftar            -> 17 mabhats + muqaddimah: jumlah unit, hasyiyah, unit yang sudah disyarah
  python3 ambil.py 5                   -> peta Mabhats 5: sub-judul + daftar unit (id, halaman, panjang, tebakan jenis, ayat, riwayat)
  python3 ambil.py 05-002              -> satu unit: jalur judul, matan polos dengan [n] di tempat hasyiyah, daftar hasyiyah,
                                          ayat dalam matan + rujukannya (otomatis), penanda riwayat, peringatan catatan kritis
  python3 ambil.py 05-002 --html       -> sertakan HTML matan apa adanya (perlu bila menulis ulang mt berharakat)
  python3 ambil.py 05-002 --banding    -> sertakan daftar sub-judul bab padanan di al-Itqan & al-Burhan (pakai cari.py untuk isinya)
  python3 ambil.py 05-002..05-004      -> beberapa unit berurutan
"""
import re, sys, glob, os, signal
if hasattr(signal, 'SIGPIPE'): signal.signal(signal.SIGPIPE, signal.SIG_DFL)
import alat

M = alat.mabhats()
U = alat.units()
ORDER = alat.order()
DONE = {os.path.basename(f)[:-5] for f in glob.glob(alat.P('syarah', '[0-9][0-9]', '[0-9][0-9]-[0-9][0-9][0-9].json'))}
MDONE = {int(os.path.basename(os.path.dirname(f))) for f in glob.glob(alat.P('syarah', '[0-9][0-9]', 'mabhats.json'))}


def show_unit(uid, html=False, band=False):
    m, u = U[uid]
    print('=' * 72)
    print('[%s] M%02d %s · hlm. %s · L=%d huruf · jenis (tebakan): %s · %d hasyiyah · %d ayat · %d paragraf riwayat%s' % (
        uid, m['kn'], m['id'], u['pg'], u['len'], u['jn'], len(u['fn']), u['ay'], u['hd'],
        '  · (file syarah sudah ada)' if uid in DONE else ''))
    if u['hp'] is not None:
        print('  # %s' % m['heads'][u['hp']]['ar'])
    kr = alat.kritis(u)
    if kr:
        print('  !! CATATAN KRITIS WAJIB (kr >= 300 huruf) — kata kunci: %s' % '، '.join(kr))
    print('-' * 72)
    print('  ' + alat.plain(u['mt']))
    if u['fn']:
        print('-' * 72 + '\n  HASYIYAH AZ-ZARQANI (tampil sebagai popup; jangan diubah):')
        for n in u['fn']:
            print('  (%d) hlm %s: %s' % (n['n'], n['pg'], n['h']))
    ays = re.findall(r'<span class="q">﴿(.*?)﴾</span>', u['mt'])
    if ays:
        print('-' * 72 + '\n  AYAT DALAM MATAN (rujukan tebakan otomatis; pakai untuk "QS. s:a" di terjemah):')
        seen = set()
        for a in ays:
            a = re.sub(r'<[^>]+>', '', a)
            if a in seen: continue
            seen.add(a)
            c = alat.cari_ayat(a, 2)
            ref = ', '.join('%s %s (%.0f%%)' % (alat.surah_name(r.split(':')[0]), r, x * 100) for x, r in c) or '?'
            print('  - %s… -> %s' % (' '.join(a.split()[:6]), ref))
    if html:
        print('-' * 72 + '\n  HTML: ' + u['mt'])
    if band:
        pb = alat.peta_banding().get('%02d' % m['kn'], {})
        print('-' * 72 + '\n  PADANAN DI KITAB PEMBANDING (isi: python3 cari.py <itqan|burhan> --baris A..B):')
        for key in ('itqan', 'burhan'):
            for e in pb.get(key, []):
                a, b = alat.rentang_bab(key, e['baris'])
                B = alat.banding(key)
                print('  %s naw\' %s: %s  [baris %d..%d, hlm %s–%s]' % (key, e['naw'], alat.bersih(B['L'][a])[:70], a, b, B['PG'][a], B['PG'][b - 1]))
                for i, t in B['H']:
                    if a < i < b: print('      · %d %s' % (i, t[:70]))
        if pb.get('ket'): print('  catatan: ' + pb['ket'])


args = [a for a in sys.argv[1:] if not a.startswith('--')]
if '--daftar' in sys.argv:
    for m in M:
        d = sum(1 for u in m['u'] if u['id'] in DONE)
        print('%2d  %3d unit  %3d hasyiyah  %s%s %-46s %s' % (m['kn'], len(m['u']), sum(len(u['fn']) for u in m['u']),
              ('✓%-3d' % d) if d else '    ', ' M' if m['kn'] in MDONE else '  ', m['id'][:46], m['ar'][:50]))
    sys.exit()
if not args:
    print(__doc__); sys.exit()
a = args[0]
if re.fullmatch(r'\d+', a):
    m = M[int(a)]
    print('MABHATS %d · %s · %s · %d unit · juz %d%s' % (m['kn'], m['id'], m['ar'], len(m['u']), m['jz'],
          ' · mabhats.json ada' if m['kn'] in MDONE else ''))
    by = {}
    for u in m['u']: by.setdefault(u['hp'], []).append(u)
    def ulist(us):
        for u in us:
            print('      %s%s  hlm.%-11s %5d h  %-8s %2d ay %2d rw %s %s' % (u['id'], '✓' if u['id'] in DONE else ' ', u['pg'], u['len'],
                  u['jn'], u['ay'], u['hd'], '!kr' if alat.kritis(u) else '   ', u['tar'][:44]))
    ulist(by.get(None, []))
    for h in m['heads']:
        print('  [%d] %s' % (h['i'], h['ar']))
        ulist(by.get(h['i'], []))
    sys.exit()
mm = re.fullmatch(r'(\d\d-\d\d\d)(?:\.\.(\d\d-\d\d\d))?', a)
if not mm or mm.group(1) not in U:
    print('Unit tidak dikenal: %s (bentuk: 05-002 atau 05-002..05-004)' % a); sys.exit(1)
i0 = ORDER.index(mm.group(1)); i1 = ORDER.index(mm.group(2)) if mm.group(2) else i0
for uid in ORDER[i0:i1 + 1]:
    show_unit(uid, '--html' in sys.argv, '--banding' in sys.argv)
