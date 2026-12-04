# PROGRES Syarah *Manahil al-'Irfan*

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-04 15:08 WIB_

- Unit berterjemah: **2 / 213** · bersyarah: **2**
- Hasyiyah az-Zarqani: 99 · takhrij riwayat tercatat: 6
- File syarah unit per mabhats: M05: 1, M14: 1
<!-- OTOMATIS:SELESAI -->

## Langkah berikutnya

1. **Sampel pertama** (selesai, menunggu tinjauan Udox): `05-002` (faedah asbabun nuzul, `jn=bayan`, visual `radial`) dan `14-005` (syubhat pengingkar naskh secara akal, `jn=syubhat`, 4 kartu `.syubhat`, visual `perisai`), plus `syarah/tokoh.json` awal (21 tokoh). Setelah Udox setuju: kalibrasi `AMBANG` dan regex pendukung, kunci PANDUAN.
2. Sesudah sampel disetujui: `syarah/buku.json` (pengantar buku + peta 17 mabhats), lalu kerjakan berurutan dari Mabhats 0.

## Keputusan yang sudah diambil

- 2026-12-03: Kitab dipilih **Manahil al-'Irfan** (az-Zarqani, w. 1367 H, public domain di Indonesia sejak 2018), menggantikan rencana At-Tibyan (ash-Shabuni, masih berhak cipta).
- 2026-12-03: Sumber matan = export Syamilah dari Udox (cet. ke-3 Isa al-Babi al-Halabi, 2 juz, berhasyiyah az-Zarqani).
- 2026-12-04: Pipeline mengikuti Ihya (kerangka → `ambil.py` → syarah per file → `cek_mutu.py` → `build.py`), disesuaikan: jenis ta'rif/khilaf/tarikh/syubhat/bayan; komponen wajib qayd/tarjih/syubhat/qiyas/naskh; pembanding al-Itqan & al-Burhan (OpenITI); ayat rasm Utsmani tervalidasi; popup hasyiyah & tokoh; latihan soal per mabhats.
- 2026-12-04: **SVG harus kreatif, jangan flowchart melulu** (permintaan Udox): katalog `data-bentuk`, larangan kotak monoton, `alur` ≤ 20% per mabhats, bentuk tidak boleh berturut-turut sama.
- 2026-12-04: Tema sementara **Nila Azhar + Tembaga**; 2 jilid HTML mengikuti 2 juz.
- 2026-12-04: Pada sampel `05-002`, `jn` ditetapkan `bayan` (menaikkan dari tebakan `tarikh`) karena isinya menguraikan 7 faedah dan kaidah penerapan asbabun nuzul. Pada `14-005`, Syubhat Ketiga (yang di matan terdiri dari dua cabang besar: hukum *muthlaq* dan tiga kemustahilan hukum berteks abadi) dipecah menjadi dua kartu `.syubhat` agar terstruktur rapi sekaligus memenuhi 4 kartu `.syubhat`.

## Istilah baku

Isi saat istilah pertama kali diterjemahkan, lalu dipakai konsisten.

| Arab | Baku dalam terjemah | Catatan |
|---|---|---|
| علوم القرآن | 'ulumul Qur'an (ilmu-ilmu Al-Qur'an) | |
| أسباب النزول | asbabun nuzul (sebab-sebab turunnya ayat) | |
| المكي والمدني | makki dan madani | |
| النسخ / الناسخ / المنسوخ | naskh / nasikh / mansukh | |
| المحكم والمتشابه | muhkam dan mutasyabih | |
| الأحرف السبعة | tujuh huruf (*al-ahruf as-sab'ah*) | jangan diterjemahkan "tujuh dialek" sebelum pendapat dipilih |
| الرسم العثماني | rasm Utsmani | |
| التنجيم | turun berangsur-angsur (*tanjim*) | |
| الشبهة | syubhat (keraguan yang dilontarkan) | |
| الحصر | pembatasan (*hashr*) | |
| التخصيص / المخصِّص | pengkhususan (*takhshish*) / dalil pengkhusus (*mukhasshish*) | |
| البداء | *bada'* (baru mengetahui belakangan / berubah pikiran) | |
| العبث | kesia-siaan (*'abats*) | |
| الترديد الناقص | pemilahan kemungkinan yang pincang (*tardid naqish*) | |
| تحصيل الحاصل | *tahshilul hashil* (menghasilkan hal yang sudah terwujud) | |
| استصحاب الأصل | berpegang pada hukum asal (*istishhabul ashl*) | |
| سمعاً / عقلاً | secara dalil wahyu (*sam'an*) / secara akal (*'aqlan*) | |

## Tokoh yang sudah ada di `syarah/tokoh.json`

21 tokoh: `Abu Hanifah`, `Abu Muslim al-Isfahani`, `'Aisyah`, `al-Baqillani`, `al-Bukhari`, `al-Ghazali`, `al-Wahidi`, `as-Subki`, `as-Suyuthi`, `asy-Syafi'i`, `az-Zarkasyi`, `az-Zarqani`, `Ibnu 'Abbas`, `Ibnu Daqiq al-'Id`, `Ibnu Taimiyah`, `Ibnu 'Umar`, `Imam al-Haramain`, `Malik`, `Marwan bin al-Hakam`, `Muslim`, `'Urwah bin az-Zubair`.

## Ditunda / catatan

- 8 hasyiyah yang angka rujukannya tidak ditemukan di teks ditempel di akhir paragraf halamannya (lihat `sumber/laporan-parse.txt`). Bila saat menggarap terlihat posisi yang benar, pindahkan lewat `mt`.
- Deteksi sub-judul masih heuristik. Bila ada sub-judul palsu atau terlewat, catat di `sumber/koreksi.json` **sebelum** unit di sekitarnya disyarah.
- Indeks tokoh/ayat di pembaca: belum dibuat (opsional, nanti).
- Bahan kalibrasi dari sampel pertama: (1) regex `nsy` di `cek_mutu.py` ikut menghitung judul pengantar `<p class="sh">شبهات المنكرين للنسخ ودفعها</p>` di `14-005` sebagai 1 syubhat tambahan (total 4, padahal sub-judul bernomor di matan ada 3); (2) teks ayat rasm Utsmani penuh (mis. QS. 5:3) dan kotak kutipan Arab ikut terhitung dalam panjang prosa `ex`; (3) salah cetak kecil di matan sumber `05-002` (kutipan Ibnu Taimiyah terbalik: `العلم بالمسبب يورث العلم بالسبب`) dan `14-005` (`ع قلا`, `أوتغالفوا`, `إلىالقول`, `إلىالتناقض`) dicatat untuk pertimbangan `sumber/koreksi.json` bila diinginkan sebelum produksi penuh.
