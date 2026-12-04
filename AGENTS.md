# Aturan Wajib Proyek Syarah *Manahil al-'Irfan* (`C:\DATA\manahil`, repo `udox14/manahil`)

Aturan ini melengkapi `PANDUAN.md` dan `PROGRES.md` (ketiganya wajib dibaca di awal sesi). Jangan membaca `data.json`, `sumber/*.txt` utuh, atau HTML di `dist/` secara langsung. Gunakan `ambil.py` dan `cari.py`.

## 1. Gerbang mutu (non-negotiable)
- Setiap unit yang ditulis atau diubah **wajib lulus** `python3 cek_mutu.py <unit/rentang>` dengan **`TOTAL ISSUES: 0`** sebelum `python3 build.py N`.
- `python3 build.py N` wajib selesai tanpa GALAT. Perbarui `PROGRES.md`, commit, dan push di akhir sesi.
- Sebelum mabhats dinyatakan selesai: `python3 cek_mutu.py N --lengkap` → 0.
- `AMBANG`, `KATALOG`, dan aturan keragaman SVG di `cek_mutu.py` hanya diubah atas permintaan Udox.

## 2. Kedalaman tanpa tier
- Kedalaman mengikuti **L** (panjang matan) dan **jenis** (`ta'rif` / `khilaf` / `tarikh` / `syubhat` / `bayan`), lihat PANDUAN §5. Tebakan jenis boleh ditimpa dengan `jn`, **tidak boleh diturunkan demi menghindari ambang**.
- Penjelasan **tidak mengulang isi matan**. `ex` diisi alur argumen, komponen wajib jenis, perbandingan al-Itqan/al-Burhan, dan visual.
- Prosa `ex` dihitung di luar `<svg>`. Dilarang menyalin paragraf antar-bagian (anti-boilerplate).

## 3. Matan, terjemah, riwayat
- `mt` opsional. Bila ditulis: harakat **Opsi B** (hadits, atsar, syair, istilah kunci berharakat; prosa gundul). Kata, `<sup class="fn">`, `<span class="q">`, dan `<p class="sh">` wajib tetap.
- `tr` **utuh** (≥ 95% panjang matan), natural, `<p>` **1-ke-1** dengan matan (sub-judul `<p class="sh">` berpasangan). Hasyiyah `<sup class="fn">n</sup>` di tempat yang sama. Ayat diberi rujukan *QS. s:a*.
- `tk`: setiap riwayat yang diperiksa dicatat `{r, s, d}`. **Jangan mengarang derajat** (PANDUAN §6).

## 4. Kutipan dan ayat
- Kotak kutipan Arab `<figure class="dalil">` **hanya dari al-Itqan atau al-Burhan** (`sumber/`), disalin dari `cari.py … --baris`, diuji `cari.py cek …`, dengan `<cite>` yang cocok (±1 halaman). **Dilarang** mengutip pengantar atau catatan muhaqqiq modern.
- Ayat di syarah **selalu** `<span class="ay" data-r="s:a">﴿…﴾</span>`, teks (utuh atau penggalan berurutan) dari `cari.py ayat s:a`. Ayat panjang (≥ 5 kata Arab) **wajib di baris tersendiri** `<p class="ayb"><span class="ay" data-r="s:a">﴿…﴾</span></p>` (jangan digabung inline di tengah paragraf Indonesia).
- Rujukan lain: parafrase Indonesia dengan atribusi, tanpa kutipan Arab dan tanpa nomor halaman.

## 5. Visual
- Setiap `<svg>` wajib `data-bentuk` dari KATALOG (PANDUAN §10). **Jangan flowchart melulu**: bentuk mengikuti makna (timbangan untuk tarjih, perisai untuk syubhat, gelombang untuk tanjim, peta, pohon, sungai, dll.). `alur` ≤ 20% per mabhats, bentuk yang sama tidak boleh berturut-turut.
- Hanya kelas resmi `sv-*`, tanpa `#hex`, tanpa teks keluar bentuk atau saling tumpuk.

## 6. Gaya bahasa dan format
- Ramah pembaca umum, guru, dan siswa: hangat, natural, **tanpa jargon akademis Barat**, **tanpa kata "unit" maupun kode internal** di teks pembaca (pakai "bahasan" / "bagian").
- Ejaan: **Al-Qur'an**, **taubat**. Transliterasi gaya seri (PANDUAN §8).
- Kosakata `mf`: persis `<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>…`, **tanpa** `<thead>`/`<tbody>`; `mfn` = jumlah baris data.
- Tokoh: `<b class="tkh" data-t="Kunci">` dan kunci wajib ada di `syarah/tokoh.json`.
- Larangan: `<a href="#…">`; mengubah atau menghapus penanda hasyiyah/ayat/sub-judul di `mt`.
- `data.json` jangan diubah tangan. Koreksi sumber lewat `sumber/koreksi.json` + `python3 sumber/parse.py`. parse.py menolak bila unit yang sudah disyarah ikut bergeser.
