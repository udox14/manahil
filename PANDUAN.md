# PANDUAN Syarah *Manahil al-'Irfan fi 'Ulum al-Qur'an*

> **Status: DIKUNCI (v1.0, 2026-12-04)** setelah sampel pertama (`05-002` dan `14-005`) disetujui Udox. Panduan ini, `AGENTS.md`, dan `AMBANG` di `cek_mutu.py` hanya diubah atas permintaan Udox.

## 1. Tujuan

Buku digital *Manahil al-'Irfan* karya Syaikh Muhammad 'Abdul 'Azhim az-Zarqani (w. 1367 H/1948 M) untuk pembaca web Maktabah/Kitabuna. Isinya matan Arab, hasyiyah az-Zarqani dalam popup, terjemah utuh, dan penjelasan. Kitab ini tidak punya syarah. Karena itu, lapisan penjelasan dibangun sendiri dengan pembanding *al-Itqan* (as-Suyuthi) dan *al-Burhan* (az-Zarkasyi).

Watak kitabnya: **argumentatif ala Azhar**. Az-Zarqani menyusun klaim, dalil, bantahan, dan kesimpulan. Banyak bagiannya membantah syubhat. Ia sering merujuk silang ke mabhats lain. Tugas penjelasan:

1. **membedah alur argumen** (bukan parafrase matan),
2. **membandingkan** dengan as-Suyuthi dan az-Zarkasyi (sepakat, berbeda, menambah),
3. **memverifikasi** (riwayat dan derajatnya, ayat, kutipan),
4. **meluruskan** (catatan kritis untuk sains yang sudah usang, posisi akidah, data yang sudah bergeser), dan
5. **membumikan** untuk pengajaran ('Ulumul Qur'an adalah mapel di MA keagamaan): cara menjelaskan ke siswa, latihan soal.

Pembaca sasaran: guru dan siswa MA, santri, dan pembaca umum yang serius. Dikerjakan unit demi unit, lintas chat.

## 2. Isi folder `C:\DATA\manahil`

| File | Fungsi | Diubah? |
|---|---|---|
| `PANDUAN.md` | aturan ini | hanya bila Udox minta |
| `AGENTS.md` | aturan wajib ringkas (gerbang mutu, larangan) | hanya bila Udox minta |
| `PROGRES.md` | status, istilah baku, catatan antar-chat | **ya, tiap akhir chat** |
| `data.json` | kerangka: 17 mabhats + muqaddimah, 213 unit, 99 hasyiyah | jangan (hasil `sumber/parse.py`) |
| `syarah/buku.json` | pengantar buku + peta 17 mabhats | ya, sekali |
| `syarah/tokoh.json` | daftar tokoh untuk popup | **ya, bertambah** |
| `syarah/NN/mabhats.json` | isian tingkat mabhats | **ya** |
| `syarah/NN/NN-UUU.json` | isian satu unit | **ya, ini kerjanya** |
| `alat.py` | pustaka bersama (tidak dijalankan langsung) | tidak |
| `ambil.py` | bahan kerja: peta mabhats, matan unit, hasyiyah, ayat, padanan bab | tidak |
| `cari.py` | ayat (rasm Utsmani + terjemah Kemenag), pencarian dan kutipan al-Itqan/al-Burhan | tidak |
| `cek_mutu.py` | gerbang mutu (harus `TOTAL ISSUES: 0`) | `AMBANG` hanya bila Udox minta |
| `build.py` | validasi, gabung, tulis `dist/*.html`, ringkasan PROGRES | tidak |
| `template.html`, `style.css` | pembaca (tema **Nila Azhar + Tembaga**) | hanya bila perlu fitur baru |
| `jilid.json` | **2 jilid HTML** mengikuti 2 juz cetakan | tidak |
| `sumber/` | teks sumber, pengurai, peta padanan, koreksi (lihat `sumber/README.md`) | sumber baru disimpan di sini |

## 3. Alur satu chat

1. Baca `PANDUAN.md`, `AGENTS.md`, `PROGRES.md` (cukup tiga ini). **Jangan** membaca `data.json`, `sumber/*.txt` utuh, atau `dist/`.
2. `python3 ambil.py N` → peta Mabhats N: sub-judul dan daftar unit (id, halaman, L, tebakan jenis, jumlah ayat, paragraf riwayat, `!kr` = catatan kritis wajib).
3. Per unit: `python3 ambil.py NN-UUU --banding` → matan polos dengan `[n]` di tempat hasyiyah, isi hasyiyah, ayat dalam matan beserta rujukannya, dan bab padanan di al-Itqan/al-Burhan.
4. Ambil isi bab padanan **sepotong-sepotong**: `python3 cari.py itqan --baris A..B` (maks 400 baris). Cari frasa: `python3 cari.py burhan "النسخ"`. Ayat untuk penjelasan: `python3 cari.py ayat 2:106`.
5. Tulis `syarah/NN/NN-UUU.json` (§4). Sekali per mabhats: `syarah/NN/mabhats.json`.
6. `python3 cek_mutu.py NN-UUU` (atau rentang `NN-UUU..NN-VVV`) → harus `TOTAL ISSUES: 0`.
7. `python3 build.py N` → tanpa GALAT.
8. Perbarui `PROGRES.md`: unit selesai, posisi terakhir, istilah baku baru, tokoh baru, hal yang ditunda. Commit dan push.
9. Laporkan singkat ke Udox: unit yang selesai, ukuran file, hal yang perlu keputusannya.

Target per chat: kira-kira 3–5 unit (unit Manahil rata-rata ±6.000 huruf). Akhir mabhats: `python3 cek_mutu.py N --lengkap`.

## 4. Format file

### `syarah/NN/NN-UUU.json`
```json
{
  "id": "05-002",
  "title": "Faedah Mengetahui Asbabun Nuzul",
  "jn": "bayan",
  "mt": "<p>…opsional: matan berharakat Opsi B…</p>",
  "tr": "<p class=\"sh\">…terjemah sub-judul…</p><p>…terjemah utuh, <sup class=\"fn\">1</sup> di tempat yang sama…</p>",
  "rk": "<ol class=\"rk\"><li>…</li></ol>",
  "mf": "<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>…</table>", "mfn": 6,
  "tk": [{"r": "<span class=\"ai\" lang=\"ar\">آخِرُ آيَةٍ نَزَلَتْ آيَةُ الرِّبَا</span>", "s": "al-Bukhari no. 4544, dari Ibnu 'Abbas", "d": "sh"}],
  "ex": "<h4>1. …</h4><p>…</p>",
  "kr": "<p>…catatan kritis dan konteks…</p>",
  "is": "<p>…pelajaran dan pengajaran…</p><div class=\"cards\">…</div>",
  "nt": "<section class=\"nb nb-k\">…</section>",
  "catatan": "bebas, tidak ditampilkan"
}
```

| Isian | Tampil sebagai | Isi |
|---|---|---|
| `title` | judul bagian | 2–9 kata, tema bagian |
| `jn` | label jenis | timpa tebakan bila keliru: `ta'rif` / `khilaf` / `tarikh` / `syubhat` / `bayan` (§5). Jangan menurunkan jenis demi menghindari ambang. |
| `mt` | matan | **opsional**. Bila ditulis: **harakat Opsi B**. Hadits, atsar, syair, istilah kunci, dan lafaz yang rawan salah baca diberi harakat. Ayat sudah berharakat di sumber. Prosa az-Zarqani tetap gundul. Paragraf panjang (> ±700 huruf) boleh dipecah `</p><p>`. Penanda `<sup class="fn">`, `<span class="q">`, dan `<p class="sh">` wajib tetap. Kata tidak boleh berubah. |
| `tr` | Terjemah | **utuh** (≥ 95% panjang matan), natural, **jumlah `<p>` 1-ke-1 dengan matan**. Sub-judul matan `<p class="sh">` dipasangkan dengan `<p class="sh">` di tr. Penanda `<sup class="fn">n</sup>` di tempat yang sama. Ayat ditulis miring dengan rujukan (*QS. 2:281*). |
| `rk` | Ringkasan Inti | 3–6 butir benang merah |
| `mf` + `mfn` | Kosakata | tabel 3 kolom (§9), istilah 'ulumul Qur'an/ushul/kalam/qira'at; default tertutup |
| `tk` | Takhrij Riwayat | daftar riwayat (hadits/atsar) di matan yang **sudah diperiksa**: `r` potongan riwayat (Arab ≤ 15 kata dalam `<span class="ai" lang="ar">`, atau ringkasan Indonesia), `s` sumber + nomor + perawi sahabat, `d` derajat (§6). Jumlah minimal = setengah jumlah paragraf riwayat dari `ambil.py` (dibulatkan ke atas). |
| `ex` | Penjelasan | `<h4>1. …</h4>` bernomor: alur argumen, komponen wajib jenis (§5–6), perbandingan dengan al-Itqan/al-Burhan, visual SVG kreatif (§10). **Bukan parafrase matan.** |
| `kr` | Catatan Kritis dan Konteks | **wajib ≥ 300 huruf bila `ambil.py` menandai `!kr`** (§11). Selain itu opsional. Pakai `.kr-box` bila perlu. |
| `is` | Pelajaran dan Pengajaran | faedah yang bisa diamalkan, dan **cara mengajarkannya** (analogi, contoh kelas, kesalahan siswa yang lazim). `.cards` / `.kasus`. |
| `nt` | Miskonsepsi | `<section class="nb nb-k">` berisi `.kr` (Keliru / Yang benar) |

### `syarah/NN/mabhats.json`
```json
{
  "kn": 5,
  "id": "Asbabun Nuzul",
  "intro": "<p>…apa yang dibahas, kenapa penting, posisinya dalam 'ulumul Qur'an, rujuk silang ke mabhats lain…</p><div class=\"peta\">…</div>",
  "viz": "<figure class=\"viz\"><p class=\"vt\">…</p><svg data-bentuk=\"…\" …>…</svg><figcaption>…</figcaption></figure>",
  "banding": "<p>…sepakat/berbeda/menambah dibanding al-Itqan dan al-Burhan…</p><figure class=\"dalil\">…</figure>",
  "ks": "<ol class=\"ksl\"><li>…</li></ol>",
  "ls": "<ol class=\"ls\"><li><p>…soal…</p><details><summary>Kunci</summary><p>…</p></details></li></ol>",
  "hd": {"0": "Makna Sebab Turunnya Ayat", "1": "2. Faedah Mengetahui Asbabun Nuzul"},
  "catatan": ""
}
```
- `intro` ≥ 1.200 huruf, ditutup `<div class="peta">` dengan `<div class="cNs"><b>…</b><small>…</small></div>`.
- `viz`: satu visual rangkuman seluruh mabhats (SVG, §10).
- `banding` ≥ 800 huruf dengan minimal 1 kutipan dari tiap kitab pembanding yang punya padanan (lihat `ambil.py … --banding`). Mabhats 0 tidak punya `banding`.
- `ks`: 4–8 butir. `ls`: minimal 5 soal (campuran pilihan ganda, isian singkat, uraian), masing-masing dengan `<details><summary>Kunci</summary>…</details>`.
- `hd`: terjemah **semua** sub-judul (indeks dari `ambil.py N`). Mabhats 0 cukup `intro`, `ks`, `hd`.

### `syarah/buku.json` (sekali)
`{"pengantar": "<p>…</p>", "peta": "<figure class=\"viz\">…<svg data-bentuk=\"…\">…</svg>…</figure>"}`. Isi pengantar (≥ 2.500 huruf): biografi az-Zarqani, kedudukan *Manahil* di antara kitab 'ulumul Qur'an, lima *muhawalat* (tujuan) beliau di *tashdir*, cara membaca buku digital ini.

### `syarah/tokoh.json`
```json
{"Ibnu 'Abbas": {"ar": "عبد الله بن عباس", "w": "w. 68 H", "ket": "<p>Sahabat dan sepupu Nabi ﷺ, …≥ 60 huruf…</p>"}}
```
Di teks: `<b class="tkh" data-t="Ibnu 'Abbas">Ibnu 'Abbas</b>` → popup. Tokoh diberi tanda ini pada **penyebutan pertama di setiap bagian**. Kunci = ejaan baku Indonesia. Daftar tokoh yang sudah ada tercatat di `PROGRES.md`.

## 5. Kedalaman: proporsional, menurut jenis (tanpa tier)

**L** = panjang matan unit (huruf, terlihat di `ambil.py`). Angka pasti ada di `AMBANG` (`cek_mutu.py`).

| Jenis | Ciri | Fokus | `ex` minimal | Wajib tambahan |
|---|---|---|---|---|
| **ta'rif** | definisi lughatan/ishthilahan, makna istilah | bedah qayd, contoh masuk/keluar | 0,9 × L (min 2.400) | `.qayd`; tabel bila L ≥ 1.500; SVG bila L ≥ 2.500; `.cards` di `is` |
| **khilaf** | deretan pendapat ulama | peta pendapat, dalil, tarjih | 1,0 × L (min 2.600) | **selalu** `.tbl.cmp` + `.tarjih`; SVG bila L ≥ 3.000 |
| **tarikh** | sejarah (nuzul, jam'ul Qur'an, rasm, mufassir) | linimasa, tokoh, riwayat inti | 0,8 × L (min 2.200) | SVG bila L ≥ 1.200; tabel bila L ≥ 3.500 |
| **syubhat** | syubhat dan bantahan | kartu syubhat per syubhat | 1,0 × L (min 2.600) | **satu `.syubhat` per sub-judul "شبهة" di matan** (min 1); ≥ 2 `.kr` di `nt`; SVG bila L ≥ 3.500 |
| **bayan** | uraian, kaidah, faedah, pembagian | kaidah, contoh ayat, penerapan | 0,85 × L (min 2.300) | SVG & tabel bila L ≥ 3.000/3.500; `.cards` di `is` |

Ketentuan umum:
- `<h4>` bernomor: 3 + L/1.800–2.000.
- Kosakata `max(4, L/800)` baris (maks 12).
- `is` ≥ 10–12% L.
- Unit dengan L ≥ 4.000 di mabhats yang punya padanan: **≥ 1 kutipan** al-Itqan/al-Burhan.
- Unit apa pun yang matannya memuat sub-judul "شبهة" wajib kartu syubhat, apa pun jenisnya.
- Matan yang menyusun qiyas ("قياسا استثنائيا", "ننظم … قياسا") wajib `.qiyas`.
- Di Mabhats 14, setiap sub-judul "الآية …" wajib satu kartu `.naskh`.

## 6. Komponen wajib (HTML persis)

**Bedah qayd (ta'rif)**
```html
<div class="qayd"><p class="qd-def" lang="ar">رَفْعُ الْحُكْمِ الشَّرْعِيِّ بِدَلِيلٍ شَرْعِيٍّ</p><ol>
<li><b lang="ar">رَفْعُ</b> … <span class="pill p-good">memasukkan</span> … <span class="pill p-bad">mengeluarkan</span> …</li></ol></div>
```
**Tarjih (khilaf)**: `<div class="tarjih"><b>Tarjih az-Zarqani</b><p>…</p></div>`, didahului tabel `<div class="tbl cmp"><table><tr><th>Pendapat</th><th>Tokoh</th><th>Dalil</th><th>Catatan</th></tr>…</table></div>`.

**Kartu syubhat** (tutup **persis** dengan `</div><!--/syubhat-->`)
```html
<div class="syubhat"><p class="sy-q">…bunyi syubhat…</p><p class="sy-src">Diusung: …</p>
<ol class="sy-a"><li>…jawaban az-Zarqani langkah 1…</li><li>…</li></ol>
<p class="sy-k">…penguatan dari ulama lain / al-Itqan / al-Burhan…</p>
<p class="sy-ajar">…cara menjelaskannya ke siswa, dengan analogi sederhana…</p></div><!--/syubhat-->
```
**Diagram qiyas**
```html
<div class="qiyas"><div><small>Muqaddimah</small>Seandainya …, niscaya …</div><div><small>Istitsna'</small>Tetapi … tidak …</div>
<div class="q-x">↓</div><div class="q-n"><small>Natijah</small>Maka …</div></div>
```
**Kartu naskh (Mabhats 14)**
```html
<div class="naskh"><div class="nk-h"><span>Ayat ke-…: …</span><span class="pill p-good">muhkam menurut az-Zarqani</span></div>
<div class="nk-g"><div><small>Diklaim mansukh</small><span class="ay" data-r="2:180">﴿…﴾</span></div><div><small>Diklaim nasikh</small><span class="ay" data-r="4:11">﴿…﴾</span></div></div>
<p>…alasan az-Zarqani dan pendapat lain…</p></div>
```
**Ayat di syarah**: selalu disalin (utuh atau penggalan berurutan) dari `python3 cari.py ayat s:a`:
`<span class="ay" data-r="2:281">﴿…﴾</span>`. Ayat panjang (**≥ 5 kata Arab**) **wajib diletakkan di baris tersendiri**: `<p class="ayb"><span class="ay" data-r="…">﴿…﴾</span></p>` (jangan digabung inline di tengah paragraf Indonesia). `cek_mutu` mencocokkan teksnya dengan `sumber/quran.json` dan menolak ayat tanpa `data-r` maupun ayat panjang yang masih inline.

**Takhrij riwayat (`tk`)**: kode derajat `sh` shahih · `hs` hasan · `df` dha'if · `mw` maudhu' · `la` tidak ditemukan asalnya · `mq` mauquf (ucapan sahabat) · `mqt` maqthu' (ucapan tabi'in) · `tq` hanya menyebut sumber. **Jangan mengarang derajat.** Dasarnya penilaian ulama hadits yang dikenal: al-Bukhari/Muslim (shahih), at-Tirmidzi, al-Hakim dengan catatan adz-Dzahabi, Ibnu Hajar, as-Suyuthi dalam *Lubab an-Nuqul*, al-Albani. Bila tidak yakin, pakai `tq` dan jelaskan di `kr`. Az-Zarqani sendiri kadang menilai riwayat. Bila penilaiannya berbeda dengan ulama hadits, sebutkan keduanya.

## 7. Rujukan dan aturan nukilan

- **Pembanding utama** (ada di `sumber/`, boleh dikutip berbahasa Arab):
  - *al-Itqan fi 'Ulum al-Qur'an*, as-Suyuthi (w. 911 H), tahqiq Muhammad Abu al-Fadhl Ibrahim, al-Hai'ah al-Mishriyyah 1394 H, 4 jilid.
  - *al-Burhan fi 'Ulum al-Qur'an*, az-Zarkasyi (w. 794 H), tahqiq Muhammad Abu al-Fadhl Ibrahim, al-Halabi 1376 H, 4 jilid.
  - Keduanya dari korpus OpenITI (teks Syamilah).
- **Kotak kutipan Arab (`figure.dalil`) hanya dari al-Itqan atau al-Burhan.** Salin dari keluaran `cari.py … --baris`, bukan dari ingatan. Uji dulu dengan `cari.py cek itqan "…"`. Halaman `<cite>` dari penanda `‹akhir hlm. j/h›` (±1 diterima). Format cite: `al-Itqan fi 'Ulum al-Qur'an, 1/107` atau `al-Burhan fi 'Ulum al-Qur'an, 1/22`.
- **Dilarang mengutip pengantar dan catatan muhaqqiq modern** (Abu al-Fadhl Ibrahim). Bagian itu masih berhak cipta. Alat sudah mengecualikan baris pengantar.
- Ejaan boleh dirapikan (hamzah, ya/alif maqshurah, ta marbuthah). `cek_mutu` menerima kutipan bila ≥ 90% katanya cocok berurutan.
- **Rujukan lain** (tidak ada di `sumber/`): *Mabahits fi 'Ulum al-Qur'an* (al-Qaththan), *at-Tibyan* (ash-Shabuni), *Lubab an-Nuqul* (as-Suyuthi), *an-Nasikh wa al-Mansukh* (an-Nahhas), *al-Ibanah* (Makki), *an-Nasyr* (Ibnul Jazari), *at-Tafsir wa al-Mufassirun* (adz-Dzahabi), kitab hadits. Ditulis sebagai **parafrase Indonesia dengan atribusi**, tanpa kutipan Arab dan tanpa nomor halaman.
- Az-Zarqani banyak menukil as-Suyuthi. Bila az-Zarqani mengutip al-Itqan, tunjukkan teks aslinya di al-Itqan bila berguna (misalnya ada tambahan atau perbedaan redaksi).

## 8. Gaya bahasa

- Bahasa Indonesia baku yang **natural, hangat, mengalir**, seperti guru yang menerangkan di kelas. Bukan terjemahan kaku, bukan makalah jurnal.
- **Dilarang jargon akademis Barat** (*epistemologis, ontologis, eksistensial, pedagogis, retoris, dialektis, hermeneutik, diskursus, paradigma, konstruksi*, dll.; `cek_mutu` memeriksanya). Istilah Arab dipakai dengan arti sederhananya langsung.
- **Dilarang menyebut kata "unit" maupun kode internal (`05-002`)** di teks pembaca (`title`, `tr`, `rk`, `mf`, `ex`, `kr`, `is`, `nt`, SVG). Pakai **"bahasan"**, **"bagian"**, atau **"mabhats ketiga"**.
- Ejaan baku: **Al-Qur'an** (bukan Alquran/Al-Quran), **taubat**, *'ulumul Qur'an*, *asbabun nuzul*, *makki-madani*, *naskh*, *qira'at*, *rasm Utsmani*, *i'jaz*.
- Transliterasi miring `<em>`: *'ain* = ', *hamzah* = ', *al-* bersambung (*az-Zarqani*, *as-Suyuthi*), tanpa titik/garis diakritik. Nama lazim pakai ejaan Indonesia.
- Arab di prosa: `<span lang="ar">…</span>`. Lafaz yang dibahas: `<span class="ai" lang="ar">`.
- ﷺ untuk Nabi. *radhiyallahu 'anhu/'anha/'anhuma* ditulis lengkap di terjemah. *rahimahullah* untuk ulama.
- Hormat kepada az-Zarqani tetapi jujur: pendapat yang lemah atau usang dikoreksi dengan santun beserta alasannya.

## 9. Katalog komponen (CSS ada di `style.css`)

Semua komponen Ihya berlaku: `.viz`, `.flow` (dibatasi, §10), `.fork`, `.ladder`, `.tbl` / `.tbl cmp`, kosakata, `.irab`, `.faidah`, `.kisah`, `.kasus`, `.cards`, `.kr-box`, `.nb-k` / `.kr`, `.peta`, `.ksl`, `.pill`. Ditambah komponen khusus Manahil di §6.

**Kosakata (`mf`)**: persis 3 kolom, **tanpa** `<thead>`/`<tbody>`.
```html
<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>
<tr><td><span class="lf">النَّسْخُ</span><span class="sr">نَسَخَ – يَنْسَخُ – نَسْخًا</span></td><td>penghapusan hukum</td><td>…≥ 40 huruf…</td></tr></table>
```
Kolom 1: lafaz berharakat dan `.sr` (tashrif atau mufrad/jamak) di ≥ 80% baris. Kolom 2: arti ringkas. Kolom 3: rata-rata ≥ 75 huruf.

**Kotak kutipan pembanding**
```html
<figure class="dalil"><p class="dq" lang="ar">…teks dari cari.py…</p><figcaption>"…terjemah…"</figcaption><cite>al-Itqan fi 'Ulum al-Qur'an, 1/107</cite></figure>
```
**Miskonsepsi (`nt`)**
```html
<section class="nb nb-k"><h5>Kekeliruan yang sering terjadi</h5>
<div class="kr"><div class="k-x"><span class="tag">Keliru</span><p>…</p></div><div class="k-b"><span class="tag">Yang benar</span><p>…</p></div></div></section>
```

## 10. SVG harus kreatif, bukan flowchart melulu

**Prinsip**: bentuk visual mengikuti **makna** bahasannya. Linimasa nuzul berbentuk gelombang atau garis waktu. Tarjih berbentuk timbangan. Tingkatan berbentuk tangga atau piramida. Syubhat dan jawabannya berbentuk perisai. Peta wilayah turunnya ayat berbentuk peta. Kotak-kotak bersambung panah adalah pilihan terakhir.

Setiap `<svg>` **wajib** punya `data-bentuk` dari KATALOG:

| `data-bentuk` | Cocok untuk | Gagasan bentuk |
|---|---|---|
| `timeline` | urutan peristiwa, periode | garis waktu lurus/melengkung, titik peristiwa, label tahun |
| `gelombang` | tanjim (turun berangsur 23 tahun), fase dakwah | kurva naik-turun, puncak = peristiwa |
| `peta` | Makkah–Madinah, safari/hadhari, sebaran mushaf Utsmani | garis pantai/wilayah sederhana, titik kota, rute |
| `pohon` | pembagian (jenis naskh, macam tafsir) | batang–cabang–daun melengkung (bukan kotak berjajar) |
| `sungai` | sanad qira'at, jalur periwayatan | aliran bercabang dari mata air ke muara |
| `timbangan` | tarjih, pro-kontra | mizan dua piring, lengan miring ke pendapat kuat |
| `perisai` | syubhat dan bantahan | panah syubhat menghantam perisai berisi jawaban |
| `lingkaran` | lapisan (konsentris), cakupan | lingkaran bertumpuk dari inti ke luar |
| `radial` | satu pusat banyak cabang (faedah, wujuh i'jaz) | roda/bunga, kelopak = butir |
| `venn` | irisan dua istilah (naskh vs takhshish, tafsir vs ta'wil) | dua/tiga lingkaran beririsan |
| `spektrum` | rentang pendapat dari longgar ke ketat | garis gradasi dengan penanda posisi ulama |
| `tangga` | jenjang, tahapan (tadrij khamr) | anak tangga naik |
| `piramida` | hierarki, prioritas | segitiga berlapis |
| `gunung` | puncak capaian, kesulitan bertingkat | siluet gunung, jalur mendaki |
| `jembatan` | penghubung dua hal (jam' Abu Bakar → Utsman) | lengkung jembatan antar-tepi |
| `siklus` | proses berulang | lingkaran panah melengkung |
| `mushaf` | rasm, tata tulis, mushaf Utsmani | lembar/gulungan naskah dengan contoh tulisan |
| `simpul` | jejaring konsep yang saling terkait | simpul-simpul lingkaran bertaut garis lengkung |
| `matriks` | perbandingan dua sumbu (makki/madani × ciri) | kisi 2×2 atau 3×3 |
| `kartu` | profil tokoh/kitab berjajar | kartu dengan ikon/inisial melingkar |
| `alur` | proses sebab-akibat yang memang linear | **dibatasi**: ≤ 20% visual satu mabhats |

Aturan yang diperiksa `cek_mutu`:
1. `data-bentuk` wajib dan harus ada di KATALOG.
2. Setiap SVG memuat minimal satu `circle`/`ellipse`/`path`/`polygon`. SVG yang ≥ 75% bentuknya `rect` (≥ 4 rect) ditolak sebagai "kotak monoton", kecuali `matriks`/`kartu`.
3. Dalam satu mabhats (urutan unit lalu `mabhats.json`): bentuk yang sama **tidak boleh berturut-turut**. `alur` (termasuk `.flow` HTML) ≤ 20%. Satu bentuk ≤ 35% (bila ≥ 6 visual).
4. Hanya kelas resmi `sv-*`: kotak `sv-box sv-acc sv-q sv-gold sv-bad`; teks `sv-t sv-s sv-n sv-ar sv-cn`, warna teks `sv-acc-t sv-q-t sv-gold-t sv-bad-t`; garis `sv-ln`. Panah `<polygon fill="var(--ink-3)">`. **Tanpa `#hex`.** Tanpa teks keluar kotak/lingkaran atau saling tumpuk.
5. Teks Arab di SVG pakai `sv-ar` dan tetap pendek.

Kerangka:
```html
<figure class="viz"><p class="vt">Judul visual</p>
<svg viewBox="0 0 560 260" data-bentuk="timbangan" role="img" aria-label="…">…</svg>
<figcaption>keterangan singkat</figcaption></figure>
```
Tip: gunakan `path` dengan kurva `Q`/`C` untuk lengan, aliran, gelombang. Gunakan `transform="rotate(…)"` untuk timbangan miring. Beri ruang napas (margin ≥ 12 px). Uji di mode gelap (warna lewat kelas, bukan hex).

## 11. Catatan kritis (`kr`) yang wajib

`ambil.py` menandai `!kr` bila matan memuat kata kunci berikut (daftar `KRITIS_RX` di `alat.py`). `kr` lalu wajib ≥ 300 huruf:
- **Sains usang** (mabhats 3, wahyu dari sisi ilmu): "akal batin", spiritisme/pemanggilan arwah, hipnotis. Teori ini populer di era 1940-an. Jelaskan konteks zamannya, tunjukkan bahwa sains modern tidak lagi memakainya, dan tegaskan bahwa iman kepada wahyu tidak bergantung padanya.
- **Akidah** (kalam nafsi, ayat sifat, istiwa', ta'wil/tafwidh; M01, M15): az-Zarqani berpendekatan Asy'ari. Sajikan pendapat beliau apa adanya, lalu catat singkat dan netral pandangan Atsari/Salafi, tanpa memvonis.
- **Data yang bergeser**: terjemah Al-Qur'an (M13; praktik dan fatwa sesudah 1948, terjemah Kemenag), i'jaz ilmi (M01, M17), orientalis yang disebut (perkembangan kajian sesudahnya).
- Bila riwayat yang dipakai az-Zarqani lemah, catat di sini secara proporsional.

## 12. Sebelum menutup chat

- [ ] `python3 cek_mutu.py <unit/rentang>` → `TOTAL ISSUES: 0`
- [ ] `python3 build.py N` tanpa GALAT
- [ ] `PROGRES.md` diperbarui (unit selesai, posisi, istilah baku, tokoh, keputusan baru)
- [ ] `git add -A && git commit && git push`
- [ ] Lapor ke Udox

## 13. Keputusan (DIKUNCI v1.0, 2026-12-04)

1. Sumber matan: export Syamilah cet. ke-3 Isa al-Babi al-Halabi (dari Udox, 2026-12-03). Hasyiyah az-Zarqani tampil sebagai popup.
2. Unit: sub-bagian digabung sampai ±5.000 huruf (maks ±9.000) → 213 unit + muqaddimah.
3. Harakat Opsi B (sebagian), seperti Ihya.
4. Jenis: ta'rif / khilaf / tarikh / syubhat / bayan. Tanpa tier A/B/C.
5. Pembanding yang boleh dikutip Arab: al-Itqan dan al-Burhan saja.
6. Ayat di syarah: rasm Utsmani dari `sumber/quran.json`, wajib `data-r`; ayat panjang (≥ 5 kata Arab) wajib di baris tersendiri `<p class="ayb">`.
7. SVG kreatif dengan katalog bentuk dan aturan keragaman (§10).
8. Tema: **Nila Azhar + Tembaga** (`--accent:#22407A`, `--gold:#9A5B22`), terang dan gelap.
9. 2 jilid HTML mengikuti 2 juz cetakan (estimasi 4–6 MB/jilid saat penuh, aman di bawah 10 MB). Sub daftar isi yang hanya memuat 1 bahasan tampil langsung tanpa sub-grup lipat.
