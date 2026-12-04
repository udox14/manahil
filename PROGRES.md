# PROGRES Syarah *Manahil al-'Irfan*

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-04 16:34 WIB_

- Unit berterjemah: **25 / 213** · bersyarah: **25**
- Hasyiyah az-Zarqani: 99 · takhrij riwayat tercatat: 55
- File syarah unit per mabhats: M00: 2, M01: 5, M02: 3, M03: 13, M05: 1, M14: 1
<!-- OTOMATIS:SELESAI -->

## Langkah berikutnya

1. **Tahap 0 selesai** (`PANDUAN.md` dikunci v1.0, `syarah/buku.json` tuntas, perbaikan baris ayat `<p class="ayb">` & daftar isi tunggal di `template.html`/`style.css`, kalibrasi `cek_mutu.py`).
2. **Tahap 1 selesai (2026-12-04):** Jilid 1 — Mabhats 0, 1, 2, dan 3 (23 bahasan + 4 `mabhats.json`) seluruhnya lulus `cek_mutu.py N --lengkap` (`TOTAL ISSUES: 0`) dan `build.py 0 1 2 3` (`dist/Manahil-01-Juz-1.html`, 2,56 MB).
3. **Tahap 2 (berikutnya, pakai subagents paralel):** Jilid 1 — Mabhats 4, 5, dan 6 (sisa 23 bahasan: M04 3 bahasan, M05 7 bahasan selain `05-002`, M06 13 bahasan + 3 `mabhats.json`).
4. **Tahap 3–4 (Jilid 1):** M07–M08 (35 bahasan), M09–M11 (29 bahasan).
5. **Tahap 5–8 (Jilid 2):** M12 (23 bahasan), M13–M14 (sisa 35 bahasan), M15–M16 (15 bahasan), M17 (28 bahasan) + audit akhir 2 jilid.

## Keputusan yang sudah diambil

- 2026-12-03: Kitab dipilih **Manahil al-'Irfan** (az-Zarqani, w. 1367 H, public domain di Indonesia sejak 2018), menggantikan rencana At-Tibyan (ash-Shabuni, masih berhak cipta).
- 2026-12-03: Sumber matan = export Syamilah dari Udox (cet. ke-3 Isa al-Babi al-Halabi, 2 juz, berhasyiyah az-Zarqani).
- 2026-12-04: Pipeline mengikuti Ihya (kerangka → `ambil.py` → syarah per file → `cek_mutu.py` → `build.py`), disesuaikan: jenis ta'rif/khilaf/tarikh/syubhat/bayan; komponen wajib qayd/tarjih/syubhat/qiyas/naskh; pembanding al-Itqan & al-Burhan (OpenITI); ayat rasm Utsmani tervalidasi; popup hasyiyah & tokoh; latihan soal per mabhats.
- 2026-12-04: **SVG harus kreatif, jangan flowchart melulu** (permintaan Udox): katalog `data-bentuk`, larangan kotak monoton, `alur` ≤ 20% per mabhats, bentuk tidak boleh berturut-turut sama.
- 2026-12-04: Tema **Nila Azhar + Tembaga**; 2 jilid HTML mengikuti 2 juz.
- 2026-12-04: Pada sampel `05-002`, `jn` ditetapkan `bayan` (menaikkan dari tebakan `tarikh`) karena isinya menguraikan 7 faedah dan kaidah penerapan asbabun nuzul. Pada `14-005`, Syubhat Ketiga (yang di matan terdiri dari dua cabang besar: hukum *muthlaq* dan tiga kemustahilan hukum berteks abadi) dipecah menjadi dua kartu `.syubhat` agar terstruktur rapi sekaligus memenuhi 4 kartu `.syubhat`.
- 2026-12-04: **Tahap 0 dikunci (v1.0)** atas persetujuan Udox: (a) kutipan ayat panjang (≥ 5 kata Arab) di penjelasan wajib baris tersendiri `<p class="ayb">` (ditegakkan di `cek_mutu.py` `[AYAT INLINE]`, `PANDUAN.md`, dan `AGENTS.md`); (b) sub daftar isi yang hanya memuat 1 bahasan tampil langsung tanpa sub-grup lipat (`template.html` + `style.css`); (c) regex `nsy` di `cek_mutu.py` tidak lagi menghitung judul pengantar jamak `شبهات` ketika sudah ada sub-judul syubhat bernomor; (d) `syarah/buku.json` selesai (`TOTAL ISSUES: 0`); (e) produksi penuh Tahap 1–8 memakai subagents paralel.
- 2026-12-04: **Tahap 1 (M00–M03) tuntas**: menaikkan jenis `01-003` ke `ta'rif` (bedah definisi ushuliyyin & nama diri) serta `03-010`, `03-011`, `03-012` ke `syubhat` (memuat syubhat bernomor 1–9). Dua tokoh bernama as-Sakhawi dibedakan tegas kuncinya di `syarah/tokoh.json`: `as-Sakhawi` (Syamsuddin, w. 902 H, ahli hadits) dan `'Alamuddin as-Sakhawi` (w. 643 H, ahli qira'at & 'ulumul Qur'an). Catatan kritis sains usang era 1940-an (akal batin, spiritisme, hipnosis magnetis) di `03-008` telah ditulis adil dan ilmiah sesuai PANDUAN §11.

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
| التصدير / محاولات | kata pengantar (*tashdir*) / tujuan penyusunan (*muhawalat*) | M00 |
| المعنى الإضافي / المعنى المدون | makna *idhafi* (gabungan kata) / makna *mudawwan* (disiplin terbukukan) | M01–M02 |
| الكلام النفسي / الكلام اللفظي | *kalam nafsi* / *kalam lafzhi* | M01, M03 (catat netral Asy'ari vs Atsari) |
| الإعجاز العلمي | *i'jaz 'ilmi* (kemukjizatan ilmiah) | M01 |
| التدوين / التمهيد | pembukuan (*tadwin*) / perintisan (*tamhid*) | M02 |
| السليقة / المشافهة | naluri bahasa alami (*saliqah*) / pengajaran lisan langsung (*musyafahah*) | M02–M03 |
| التنزلات الثلاثة | tiga tahapan turunnya Al-Qur'an (*at-tanazzulat ats-tsalatsah*) | M03 |
| بيت العزة / اللوح المحفوظ | Baitul 'Izzah / Lauh Mahfuzh | M03 |
| إمكان الوحي / وقوع الوحي | kemungkinan wahyu (*imkan al-wahy*) / keterjadian wahyu (*wuqu' al-wahy*) | M03 |
| صلصلة الجرس | gemerincing lonceng (*shalshalatul jaras*) | M03 |
| سنة الله العادية / المستحيل العقلي | hukum kebiasaan alam (*sunnatullah al-'adiyyah*) / kemustahilan akal (*al-mustahil al-'aqli*) | M03 |
| المناسبة / التوقيفي | *munasabah* (keserasian ayat-surah) / *tauqifi* (ketetapan wahyu) | M03 |

## Tokoh yang sudah ada di `syarah/tokoh.json`

152 tokoh: `'Abdul Hakim as-Siyalkuti`, `'Abdullah bin az-Zubair`, `'Abdurrahman bin Zaid bin Aslam`, `Abu 'Ubaid al-Qasim bin Sallam`, `Abu al-'Ala' al-Ma'arri`, `Abu al-Aswad ad-Du'ali`, `Abu Bakar an-Naisaburi`, `Abu Bakar ash-Shiddiq`, `Abu Bakr Ibnul 'Arabi`, `Abu Dawud`, `Abu Hanifah`, `Abu Hurairah`, `Abu Musa al-Asy'ari`, `Abu Muslim al-Isfahani`, `Abu Sa'id al-Khudri`, `Abu Syamah`, `Abu Syuhbah`, `adh-Dhahhak`, `Ahmad bin Hanbal`, `'Aisyah`, `al-Asy'ari`, `al-Baihaqi`, `al-Baqillani`, `al-Bukhari`, `al-Bushiri`, `al-Farra'`, `al-Ghazali`, `al-Hakim`, `al-Halimi`, `al-Haralli`, `al-Hariri`, `al-Harits al-Muhasibi`, `al-Harits bin Hisyam`, `al-Hasan al-Bashri`, `al-Hufi`, `al-Kafiyaji`, `al-Khaththabi`, `al-Lihyani`, `al-Maraghi`, `al-Maturidi`, `al-Mawardi`, `al-Mughirah bin Syu'bah`, `al-Mutanabbi`, `al-Qurthubi`, `al-Quthb ar-Razi`, `al-Udfuwi`, `al-Wahidi`, `al-Walid bin al-Mughirah`, `'Alamuddin as-Sakhawi`, `Alfred de Musset`, `'Ali bin Abi Thalib`, `'Ali bin al-Madini`, `Aloys Sprenger`, `an-Nasa'i`, `an-Nawawi`, `an-Nawwas bin Sam'an`, `Anas bin Malik`, `as-Sakhawi`, `as-Sijistani`, `as-Subki`, `as-Suhaili`, `as-Suyuthi`, `asy-Sya'bi`, `asy-Syafi'i`, `asy-Syathibi`, `at-Taftazani`, `at-Tirmidzi`, `ath-Thabarani`, `ath-Thabari`, `ath-Thibi`, `'Atha' bin Abi Rabah`, `Aus bin ash-Shamit`, `az-Zajjaj`, `az-Zarkasyi`, `az-Zarqani`, `az-Zuhri`, `Burhanuddin al-Biqa'i`, `David Hume`, `Ernest Renan`, `Fakhruddin ar-Razi`, `Franz Mesmer`, `Frederic Myers`, `George Bernard Shaw`, `Gustave Le Bon`, `Harun ar-Rasyid`, `Hassan bin 'Athiyyah`, `Henri Milne-Edwards`, `Ibnu 'Abbas`, `Ibnu 'Athiyyah`, `Ibnu 'Umar`, `Ibnu Abi al-Fadhl al-Mursi`, `Ibnu Abi Hatim`, `Ibnu al-Anbari`, `Ibnu al-Marzuban`, `Ibnu Daqiq al-'Id`, `Ibnu Furak`, `Ibnu Hajar al-'Asqalani`, `Ibnu Ishaq`, `Ibnu Katsir`, `Ibnu Katsir al-Makki`, `Ibnu Khaldun`, `Ibnu Mardawaih`, `Ibnu Mas'ud`, `Ibnu Taimiyah`, `Ibnul Hajib`, `Ibnul Jauzi`, `'Ikrimah`, `Imam al-Haramain`, `'Izzuddin bin 'Abdussalam`, `Jalaluddin al-Bulqini`, `Khaulah binti Tsa'labah`, `Mahmud Abu Daqiqah`, `Makki bin Abi Thalib`, `Malik`, `Manna' al-Qaththan`, `Marwan bin al-Hakam`, `Mu'awiyah bin Abi Sufyan`, `Muhammad 'Abdullah Darraz`, `Muhammad 'Ali Salamah`, `Muhammad al-Khudhari Bik`, `Muhammad Farid Wajdi`, `Mujahid`, `Muqatil bin Hayyan`, `Mushthafa Shabri`, `Mushthafa Shadiq ar-Rafi'i`, `Muslim`, `Plato`, `Qatadah`, `Rasyid Ridha`, `Rukanah bin 'Abdi Yazid`, `Sa'id bin Jubair`, `Shubhi ash-Shalih`, `Sufyan bin 'Uyainah`, `Sully Prudhomme`, `Syaidzalah`, `Syu'bah bin al-Hajjaj`, `Thahir al-Jaza'iri`, `Thanthawi Jauhari`, `Theodor Nöldeke`, `Ubay bin Ka'b`, `'Umar bin Abi Rabi'ah`, `'Umar bin al-Khaththab`, `Ummu Salamah`, `'Urwah bin az-Zubair`, `'Utsman bin 'Affan`, `'Utsman bin Abi al-'Ash`, `W. Montgomery Watt`, `Waki' bin al-Jarrah`, `Waliyuddin al-Mallawi`, `Ya'la bin Umayyah`, `Zaid bin Aslam`, `Zaid bin Tsabit`.

## Ditunda / catatan

- 8 hasyiyah yang angka rujukannya tidak ditemukan di teks ditempel di akhir paragraf halamannya (lihat `sumber/laporan-parse.txt`). Bila saat menggarap terlihat posisi yang benar, pindahkan lewat `mt`.
- Deteksi sub-judul masih heuristik. Bila ada sub-judul palsu atau terlewat, catat di `sumber/koreksi.json` **sebelum** unit di sekitarnya disyarah.
- Indeks tokoh/ayat di pembaca: belum dibuat (opsional, nanti).
- Bahan kalibrasi & catatan salah cetak matan cetakan Syamilah yang ditemukan (seluruhnya dijaga tetap di `data.json`, diluruskan maknanya di `tr`, dan dijelaskan di `kr`):
  - `00-001` (`ودنيا وآخره!`, `النحل` menempel di teks); `00-002` (`الكتب` untuk `الكتاب`, gabung `المؤلف بسم الله الرحمن الرحيم`).
  - `01-001` (`ذهبت` semestinya `ذهب`); `01-004` (`في قانونه التأويل`, `لا يعمله إلا الله`); `01-005` (`سمي هذا العلم القرآن` gugur kata `علوم`).
  - `02-001` (`رحمة العلوم` semestinya `زحمة العلوم`); `02-002` (tahun wafat al-Hufi tercetak `330 هـ` padahal 430 H, as-Suhaili tercetak `بالسبيلي`, as-Sakhawi `641 هـ` vs 643 H, al-Kafiyaji `873 هـ` vs 879 H).
  - `03-005` (`حكامأ`, `إبعاد أعدائه` semestinya `إيعاد`); `03-006` (kekhilafan hitung cepat ayat an-Nur 24:11–26 & al-Mujadilah 58:1–4); `03-007` (`ولا يجد في شكا`); `03-008` (angka tahun kosong `حول سنة هـ`, `اكسيكلوب` = *Xylocopa*); `03-011` (`للذي تدعونه`).
  - `05-002` (`العلم بالمسبب يورث العلم بالسبب` terbalik); `14-005` (`ع قلا`, `أوتغالفوا`, `إلىالقول`, `إلىالتناقض`).
