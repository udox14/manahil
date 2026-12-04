# PROGRES Syarah *Manahil al-'Irfan*

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-04 18:52 WIB_

- Unit berterjemah: **76 / 494** · bersyarah: **76**
- Hasyiyah az-Zarqani: 99 · takhrij riwayat tercatat: 128
- File syarah unit per mabhats: M00: 5, M01: 10, M02: 5, M03: 29, M04: 8, M05: 17, M14: 2
<!-- OTOMATIS:SELESAI -->

## Langkah berikutnya

1. **Tahap 0 selesai** (`PANDUAN.md` dikunci v1.0, `syarah/buku.json` tuntas, perbaikan baris ayat `<p class="ayb">` & daftar isi tunggal di `template.html`/`style.css`, kalibrasi `cek_mutu.py`).
2. **Tahap 1 selesai & dipecah ulang lebih ringkas (2026-12-04):** Atas persetujuan Udox, ukuran unit di `sumber/parse.py` diperkecil (`TARGET=2200, MAXC=3600, MINTAIL=800`, total seluruh kitab kini **494 bahasan**, rata-rata 2.542 huruf / ±1,5–2 hlm cetak) agar tiap halaman nyaman dibaca tanpa menurunkan kualitas. Seluruh **49 bahasan M00–M03** (M00: 5, M01: 10, M02: 5, M03: 29 + 4 `mabhats.json`) beserta sampel M05 (`05-003`..`05-005`) dan M14 (`14-012`..`14-013`) — total **54 bahasan** — lulus `cek_mutu.py --lengkap` (`TOTAL ISSUES: 0`) dan `build.py` (`Manahil-01-Juz-1.html` 2,71 MB · `Manahil-02-Juz-2.html` 1,36 MB).
3. **Tahap 2 selesai (2026-12-04):** Seluruh Mabhats 4 (8 bahasan `04-001`..`04-008` + `syarah/04/mabhats.json`) dan Mabhats 5 (14 bahasan tersisa `05-001`..`05-002`, `05-006`..`05-017` + `syarah/05/mabhats.json`; `05-003`..`05-005` tetap utuh) — total **22 bahasan baru + 2 `mabhats.json`** — selesai lewat subagents paralel, lulus `cek_mutu.py 4 --lengkap`, `5 --lengkap`, `buku` (`TOTAL ISSUES: 0`), dan `build.py 4 5` (`Manahil-01-Juz-1.html` 3,33 MB; total proyek **76 / 494 bahasan**, **128 takhrij riwayat**, **191 tokoh**).
4. **Tahap 3 (berikutnya, pakai subagents paralel):** Jilid 1 — Mabhats 6 (*Turunnya Al-Qur'an atas Tujuh Huruf*, `06-001`..`06-029` + `syarah/06/mabhats.json` = 29 bahasan).
5. **Tahap berikutnya (Jilid 1):** M07 (26), M08 (53), M09–M10 (35), M11 (31).
6. **Jilid 2:** M12 (52), M13 (36), M14 (sisa 51), M15–M16 (35), M17 (70) + audit akhir 2 jilid.

## Keputusan yang sudah diambil

- 2026-12-03: Kitab dipilih **Manahil al-'Irfan** (az-Zarqani, w. 1367 H, public domain di Indonesia sejak 2018), menggantikan rencana At-Tibyan (ash-Shabuni, masih berhak cipta).
- 2026-12-03: Sumber matan = export Syamilah dari Udox (cet. ke-3 Isa al-Babi al-Halabi, 2 juz, berhasyiyah az-Zarqani).
- 2026-12-04: Pipeline mengikuti Ihya (kerangka → `ambil.py` → syarah per file → `cek_mutu.py` → `build.py`), disesuaikan: jenis ta'rif/khilaf/tarikh/syubhat/bayan; komponen wajib qayd/tarjih/syubhat/qiyas/naskh; pembanding al-Itqan & al-Burhan (OpenITI); ayat rasm Utsmani tervalidasi; popup hasyiyah & tokoh; latihan soal per mabhats.
- 2026-12-04: **SVG harus kreatif, jangan flowchart melulu** (permintaan Udox): katalog `data-bentuk`, larangan kotak monoton, `alur` ≤ 20% per mabhats, bentuk tidak boleh berturut-turut sama.
- 2026-12-04: Tema **Nila Azhar + Tembaga**; 2 jilid HTML mengikuti 2 juz.
- 2026-12-04: Pada sampel `05-002` (kini `05-003`..`05-005`), `jn` ditetapkan `bayan` karena isinya menguraikan 7 faedah dan kaidah penerapan asbabun nuzul. Pada sampel `14-005` (kini `14-012`..`14-013`), Syubhat Ketiga dipecah menjadi dua kartu `.syubhat` agar terstruktur rapi.
- 2026-12-04: **Tahap 0 dikunci (v1.0)** atas persetujuan Udox: (a) kutipan ayat panjang (≥ 5 kata Arab) di penjelasan wajib baris tersendiri `<p class="ayb">`; (b) sub daftar isi yang hanya memuat 1 bahasan tampil langsung tanpa sub-grup lipat; (c) regex `nsy` di `cek_mutu.py` tidak menghitung judul pengantar jamak `شبهات` ketika sudah ada sub-judul syubhat bernomor; (d) `syarah/buku.json` selesai (`TOTAL ISSUES: 0`); (e) produksi penuh memakai subagents paralel.
- 2026-12-04: **Pemecahan halaman lebih ringkas (disetujui Udox):** `sumber/parse.py` diubah dari `(5000, 9000, 1500)` menjadi `(2200, 3600, 800)` (494 unit total, rata-rata 2.542 huruf Arab). Untuk menjaga halaman tetap nyaman dibaca tanpa menurunkan kualitas, target prosa `ex` per bahasan dijaga padat dan tajam di kisaran **3.500–6.000 huruf** (tetap jauh di atas ambang `cek_mutu.py`, lengkap perbandingan al-Itqan/al-Burhan, ayat rasm Utsmani `<p class="ayb">`, SVG kreatif beragam, `kr`, `is`, dan `nt`). Dua tokoh bernama as-Sakhawi dibedakan tegas kuncinya di `syarah/tokoh.json`: `as-Sakhawi` (Syamsuddin, w. 902 H) dan `'Alamuddin as-Sakhawi` (w. 643 H). Catatan kritis sains usang era 1940-an (akal batin, spiritisme, hipnosis magnetis) tersebar adil dan ilmiah di `03-016`..`03-019`.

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
| النقل والتوقيف / الترجيح والجمع | periwayatan (*naql*) & ketetapan (*tauqif*) / memilih dalil terkuat (*tarjih*) & memadukan riwayat (*jam'*) | M04 |
| الأولية المطلقة / النسبية (الإضافية) | keterdahuluan mutlak (*awwaliyah muthlaqah*) / keterdahuluan nisbi (*awwaliyah nisbiyyah/idhafiyyah*) | M04 |
| فترة الوحي / التدرج في التشريع | masa jeda wahyu (*fatratul wahy*) / pentahapan syariat (*at-tadarruj fi at-tasyri'*) | M04 |
| الكلالة / آية الدين | *kalalah* (wafat tanpa anak & ayah) / ayat utang-piutang (*ayat ad-dain*) | M04 |
| الابتداء / أيام وقوعه | turun langsung sejak awal (*ibtida'an*) / pada masa terjadinya (*ayyama wuqu'ihi*) | M05 |
| الصيغة الصريحة / المحتملة | redaksi tegas (*shighah sharih*) / redaksi berkemungkinan (*shighah muhtamilah*) | M05 |
| تعدد الأسباب / تكرار النزول | berbilangnya sebab (*ta'addud al-asbab*) / pengulangan turunnya ayat (*tikrarun nuzul*) | M05 |
| عموم اللفظ / خصوص السبب | keumuman lafaz (*'umumul lafzh*) / kekhususan sebab (*khushushus sabab*) | M05 |
| القياس الاستثنائي / الاقتراني | *qiyas istitsna'i* (penalaran bersyarat) / *qiyas iqtirani* (penalaran berangkai) | M05 |
| أسلوب الحكيم / شبيه بالسبب الخاص | *uslub al-hakim* (pengalihan jawaban bijak) / serupa sebab khusus (*syabih bis sabab al-khash*) | M05 |

## Tokoh yang sudah ada di `syarah/tokoh.json`

191 tokoh: `'Abdul Hakim as-Siyalkuti`, `'Abdullah bin az-Zubair`, `'Abdurrahman bin Zaid bin Aslam`, `'Abidah as-Salmani`, `Abu 'Ubaid al-Qasim bin Sallam`, `Abu al-'Ala' al-Ma'arri`, `Abu al-'Aliyah`, `Abu al-Aswad ad-Du'ali`, `Abu Bakar an-Naisaburi`, `Abu Bakar ash-Shiddiq`, `Abu Bakr Ibnul 'Arabi`, `Abu Dawud`, `Abu Hanifah`, `Abu Hurairah`, `Abu Maisarah 'Amr bin Syurahbil`, `Abu Musa al-Asy'ari`, `Abu Muslim al-Isfahani`, `Abu Raja' al-'Utharidi`, `Abu Sa'id al-Khudri`, `Abu Salamah bin 'Abdurrahman`, `Abu Syamah`, `Abu Syuhbah`, `adh-Dhahhak`, `adz-Dzahabi`, `Ahmad bin Hanbal`, `'Aisyah`, `al-Asy'ari`, `al-Baihaqi`, `al-Baqillani`, `al-Bara' bin 'Azib`, `al-Bazzar`, `al-Bukhari`, `al-Bushiri`, `al-Farra'`, `al-Ghazali`, `al-Hakim`, `al-Halimi`, `al-Haralli`, `al-Hariri`, `al-Harits al-Muhasibi`, `al-Harits bin Hisyam`, `al-Hasan al-Bashri`, `al-Hufi`, `al-Ja'bari`, `al-Kafiyaji`, `al-Khathib al-Baghdadi`, `al-Khaththabi`, `al-Kirmani`, `al-Lihyani`, `al-Maraghi`, `al-Maturidi`, `al-Mawardi`, `al-Mughirah bin Syu'bah`, `al-Mutanabbi`, `al-Qurthubi`, `al-Quthb ar-Razi`, `al-Udfuwi`, `al-Wahidi`, `al-Walid bin al-Mughirah`, `'Alamuddin as-Sakhawi`, `Alfred de Musset`, `'Ali bin Abi Thalib`, `'Ali bin al-Madini`, `Aloys Sprenger`, `an-Nasa'i`, `an-Nawawi`, `an-Nawwas bin Sam'an`, `Anas bin Malik`, `as-Sakhawi`, `as-Sakkaki`, `as-Sijistani`, `as-Subki`, `as-Suddi`, `as-Suhaili`, `as-Suyuthi`, `'Ashim bin 'Adi`, `asy-Sya'bi`, `asy-Syafi'i`, `asy-Syathibi`, `at-Taftazani`, `at-Tirmidzi`, `ath-Thabarani`, `ath-Thabari`, `ath-Thayalisi`, `ath-Thibi`, `'Atha' bin Abi Rabah`, `Aus bin ash-Shamit`, `az-Zajjaj`, `az-Zamakhsyari`, `az-Zarkasyi`, `az-Zarqani`, `az-Zuhri`, `Bilal bin Rabah`, `Burhanuddin al-Biqa'i`, `David Hume`, `Ernest Renan`, `Fakhruddin ar-Razi`, `Franz Mesmer`, `Frederic Myers`, `George Bernard Shaw`, `Gustave Le Bon`, `Hamzah bin 'Abdul Muththalib`, `Harun ar-Rasyid`, `Hassan bin 'Athiyyah`, `Henri Milne-Edwards`, `Hilal bin Umayyah`, `Hudzaifah bin al-Yaman`, `Ibnu 'Abbas`, `Ibnu 'Athiyyah`, `Ibnu 'Umar`, `Ibnu Abi al-Fadhl al-Mursi`, `Ibnu Abi Hatim`, `Ibnu Abi Syaibah`, `Ibnu al-Anbari`, `Ibnu al-Marzuban`, `Ibnu ash-Shabbagh`, `Ibnu Daqiq al-'Id`, `Ibnu Furak`, `Ibnu Hajar al-'Asqalani`, `Ibnu Ishaq`, `Ibnu Katsir`, `Ibnu Katsir al-Makki`, `Ibnu Khaldun`, `Ibnu Mardawaih`, `Ibnu Mas'ud`, `Ibnu Taimiyah`, `Ibnu Ummi Maktum`, `Ibnul Hajib`, `Ibnul Hashshar`, `Ibnul Jauzi`, `Ibnush Shalah`, `'Ikrimah`, `Imam al-Haramain`, `'Izzuddin bin 'Abdussalam`, `Jabir bin 'Abdillah`, `Jalaluddin al-Bulqini`, `Jalaluddin al-Mahalli`, `Jundub bin 'Abdillah`, `Ka'b bin al-Asyraf`, `Khadijah binti Khuwailid`, `Khaulah binti Tsa'labah`, `Mahmud Abu Daqiqah`, `Makki bin Abi Thalib`, `Malik`, `Manna' al-Qaththan`, `Marwan bin al-Hakam`, `Mu'awiyah bin Abi Sufyan`, `Muhammad 'Abdullah Darraz`, `Muhammad 'Ali Salamah`, `Muhammad al-Khudhari Bik`, `Muhammad bin Ka'b al-Qurazhi`, `Muhammad bin Sirin`, `Muhammad Farid Wajdi`, `Mujahid`, `Muqatil bin Hayyan`, `Mushthafa Shabri`, `Mushthafa Shadiq ar-Rafi'i`, `Muslim`, `Plato`, `Qatadah`, `Rasyid Ridha`, `Rukanah bin 'Abdi Yazid`, `Sa'id bin al-Musayyab`, `Sa'id bin Jubair`, `Sahl bin Sa'd`, `Shafwan bin Umayyah`, `Shubhi ash-Shalih`, `Sufyan bin 'Uyainah`, `Sully Prudhomme`, `Syaidzalah`, `Syu'bah bin al-Hajjaj`, `Thahir al-Jaza'iri`, `Thanthawi Jauhari`, `Theodor Nöldeke`, `Tsabit bin Qais`, `Ubay bin Ka'b`, `'Umar bin Abi Rabi'ah`, `'Umar bin al-Khaththab`, `Ummu Salamah`, `'Urwah bin az-Zubair`, `'Utsman bin 'Affan`, `'Utsman bin Abi al-'Ash`, `'Utsman bin Thalhah`, `'Uwaimir al-'Ajlani`, `W. Montgomery Watt`, `Waki' bin al-Jarrah`, `Waliyuddin al-Mallawi`, `Waraqah bin Naufal`, `Ya'la bin Umayyah`, `Zaid bin Aslam`, `Zaid bin Tsabit`.

## Ditunda / catatan

- 8 hasyiyah yang angka rujukannya tidak ditemukan di teks ditempel di akhir paragraf halamannya (lihat `sumber/laporan-parse.txt`). Bila saat menggarap terlihat posisi yang benar, pindahkan lewat `mt`.
- Deteksi sub-judul masih heuristik. Bila ada sub-judul palsu atau terlewat, catat di `sumber/koreksi.json` **sebelum** unit di sekitarnya disyarah.
- Indeks tokoh/ayat di pembaca: belum dibuat (opsional, nanti).
- Bahan kalibrasi & catatan salah cetak matan cetakan Syamilah yang ditemukan (seluruhnya dijaga tetap di `data.json`, diluruskan maknanya di `tr`, dan dijelaskan di `kr`):
  - `00-001` (`ودنيا وآخره!`, `النحل` menempel di teks); `00-002` (`الكتب` untuk `الكتاب`, gabung `المؤلف بسم الله الرحمن الرحيم`).
  - `01-001` (`ذهبت` semestinya `ذهب`); `01-004` (`في قانونه التأويل`, `لا يعمله إلا الله`); `01-005` (`سمي هذا العلم القرآن` gugur kata `علوم`).
  - `02-001` (`رحمة العلوم` semestinya `زحمة العلوم`); `02-002` (tahun wafat al-Hufi tercetak `330 هـ` padahal 430 H, as-Suhaili tercetak `بالسبيلي`, as-Sakhawi `641 هـ` vs 643 H, al-Kafiyaji `873 هـ` vs 879 H).
  - `03-005` (`حكامأ`, `إبعاد أعدائه` semestinya `إيعاد`); `03-006` (kekhilafan hitung cepat ayat an-Nur 24:11–26 & al-Mujadilah 58:1–4); `03-007` (`ولا يجد في شكا`); `03-008` (angka tahun kosong `حول سنة هـ`, `اكسيكلوب` = *Xylocopa*); `03-011` (`للذي تدعونه`).
  - `04-002` (`إقرأ` hamzah qath', `وصحح الطبراني في الكبير`); `04-003` (`عن ميسرة عمر بن شرحبيل` semestinya `أبي ميسرة عمرو`, gugur `تسمع`, `أقل عن القليل`); `04-004` (`والبيهقي عن ابن عمر` padahal di *al-Itqan* dari `'Umar`); `04-006` (pergeseran posisi hasyiyah `[3]` dikembalikan tepat ke akhir QS. 5:90 via `mt`); `04-007` (`بإقرارهم` semestinya `بإفرادهم`, `الْأِسْلامَ`).
  - `05-002` (`متحدثة عنه أن مبينة` semestinya `أو`); `05-003` (`العلم بالمسبب يورث العلم بالسبب` terbalik); `05-007` (`كلتيها` semestinya `كلتيهما`); `05-008` (`استوت في الروايتان` gugur `فيها`, `صاحبك` semestinya `صاحبتك`); `05-009` (`فمثلوا به` vs `بهم`); `05-010` (`في ظل شجرة` vs `حجرة`, angka catatan kaki mentah `1`/`2`); `05-011` (sub-judul `حكمة` semestinya `حكمه`, `للكفار` semestinya `الكفار`, `بلفظ بنعم`); `05-012` (`الآية الظهار`, nama terbalik `قيس بن ثابت` untuk kisah *zhihar* Aus bin ash-Shamit); `05-014` (`إفراد الخاص` semestinya `أفراد`); `05-017` (`بحسب` semestinya `فحسب`); `14-005` (`ع قلا`, `أوتغالفوا`, `إلىالقول`, `إلىالتناقض`).

