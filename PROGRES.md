# PROGRES Syarah *Manahil al-'Irfan*

<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-04 20:51 WIB_

- Unit berterjemah: **131 / 494** · bersyarah: **131**
- Hasyiyah az-Zarqani: 99 · takhrij riwayat tercatat: 230
- File syarah unit per mabhats: M00: 5, M01: 10, M02: 5, M03: 29, M04: 8, M05: 17, M06: 29, M07: 26, M14: 2
<!-- OTOMATIS:SELESAI -->

## Langkah berikutnya

1. **Tahap 0 selesai** (`PANDUAN.md` dikunci v1.0, `syarah/buku.json` tuntas, perbaikan baris ayat `<p class="ayb">` & daftar isi tunggal di `template.html`/`style.css`, kalibrasi `cek_mutu.py`).
2. **Tahap 1 selesai & dipecah ulang lebih ringkas (2026-12-04):** Atas persetujuan Udox, ukuran unit di `sumber/parse.py` diperkecil (`TARGET=2200, MAXC=3600, MINTAIL=800`, total seluruh kitab kini **494 bahasan**, rata-rata 2.542 huruf / ±1,5–2 hlm cetak) agar tiap halaman nyaman dibaca tanpa menurunkan kualitas. Seluruh **49 bahasan M00–M03** (M00: 5, M01: 10, M02: 5, M03: 29 + 4 `mabhats.json`) beserta sampel M05 (`05-003`..`05-005`) dan M14 (`14-012`..`14-013`) — total **54 bahasan** — lulus `cek_mutu.py --lengkap` (`TOTAL ISSUES: 0`) dan `build.py` (`Manahil-01-Juz-1.html` 2,71 MB · `Manahil-02-Juz-2.html` 1,36 MB).
3. **Tahap 2 selesai (2026-12-04):** Seluruh Mabhats 4 (8 bahasan `04-001`..`04-008` + `syarah/04/mabhats.json`) dan Mabhats 5 (14 bahasan tersisa `05-001`..`05-002`, `05-006`..`05-017` + `syarah/05/mabhats.json`; `05-003`..`05-005` tetap utuh) — total **22 bahasan baru + 2 `mabhats.json`** — selesai lewat subagents paralel, lulus `cek_mutu.py 4 --lengkap`, `5 --lengkap`, `buku` (`TOTAL ISSUES: 0`), dan `build.py 4 5` (`Manahil-01-Juz-1.html` 3,33 MB; total proyek **76 / 494 bahasan**, **128 takhrij riwayat**, **191 tokoh**).
4. **Tahap 3 selesai (2026-12-04):** Seluruh Mabhats 6 (*Turunnya Al-Qur'an atas Tujuh Huruf*, 29 bahasan `06-001`..`06-029` + `syarah/06/mabhats.json`) selesai lewat subagents paralel, lulus `cek_mutu.py 6 --lengkap` (`TOTAL ISSUES: 0`, 0% `alur`), dan `build.py 6` (`Manahil-01-Juz-1.html` 4,17 MB; total proyek **105 / 494 bahasan**, **203 takhrij riwayat**, **225 tokoh**).
5. **Tahap 4 selesai (2026-12-04):** Seluruh Mabhats 7 (*Makki dan Madani*, 26 bahasan `07-001`..`07-026` + `syarah/07/mabhats.json`) selesai lewat subagents paralel, lulus `cek_mutu.py 7 --lengkap` (`TOTAL ISSUES: 0`, 0% `alur`), dan `build.py 7` (`Manahil-01-Juz-1.html` 4,87 MB; total proyek **131 / 494 bahasan**, **230 takhrij riwayat**, **255 tokoh**).
6. **Tahap 5 (berjalan):** Jilid 1 — Mabhats 8 (*Pengumpulan Al-Qur'an dan Sejarahnya*, 53 bahasan `08-001`..`08-053` + `syarah/08/mabhats.json`).
7. **Tahap berikutnya (Jilid 1):** M09–M10 (35), M11 (31).
8. **Jilid 2:** M12 (52), M13 (36), M14 (sisa 51), M15–M16 (35), M17 (70) + audit akhir 2 jilid.

## Keputusan yang sudah diambil

- 2026-12-03: Kitab dipilih **Manahil al-'Irfan** (az-Zarqani, w. 1367 H, public domain di Indonesia sejak 2018), menggantikan rencana At-Tibyan (ash-Shabuni, masih berhak cipta).
- 2026-12-03: Sumber matan = export Syamilah dari Udox (cet. ke-3 Isa al-Babi al-Halabi, 2 juz, berhasyiyah az-Zarqani).
- 2026-12-04: Pipeline mengikuti Ihya (kerangka → `ambil.py` → syarah per file → `cek_mutu.py` → `build.py`), disesuaikan: jenis ta'rif/khilaf/tarikh/syubhat/bayan; komponen wajib qayd/tarjih/syubhat/qiyas/naskh; pembanding al-Itqan & al-Burhan (OpenITI); ayat rasm Utsmani tervalidasi; popup hasyiyah & tokoh; latihan soal per mabhats.
- 2026-12-04: **SVG harus kreatif, jangan flowchart melulu** (permintaan Udox): katalog `data-bentuk`, larangan kotak monoton, `alur` ≤ 20% per mabhats, bentuk tidak boleh berturut-turut sama.
- 2026-12-04: Tema **Nila Azhar + Tembaga**; 2 jilid HTML mengikuti 2 juz.
- 2026-12-04: Pada sampel `05-002` (kini `05-003`..`05-005`), `jn` ditetapkan `bayan` karena isinya menguraikan 7 faedah dan kaidah penerapan asbabun nuzul. Pada sampel `14-005` (kini `14-012`..`14-013`), Syubhat Ketiga dipecah menjadi dua kartu `.syubhat` agar terstruktur rapi.
- 2026-12-04: **Tahap 0 dikunci (v1.0)** atas persetujuan Udox: (a) kutipan ayat panjang (≥ 5 kata Arab) di penjelasan wajib baris tersendiri `<p class="ayb">`; (b) sub daftar isi yang hanya memuat 1 bahasan tampil langsung tanpa sub-grup lipat; (c) regex `nsy` di `cek_mutu.py` tidak menghitung judul pengantar jamak `شبهات` ketika sudah ada sub-judul syubhat bernomor; (d) `syarah/buku.json` selesai (`TOTAL ISSUES: 0`); (e) produksi penuh memakai subagents paralel.
- 2026-12-04: **Pemecahan halaman lebih ringkas (disetujui Udox):** `sumber/parse.py` diubah dari `(5000, 9000, 1500)` menjadi `(2200, 3600, 800)` (494 unit total, rata-rata 2.542 huruf Arab). Untuk menjaga halaman tetap nyaman dibaca tanpa menurunkan kualitas, target prosa `ex` per bahasan dijaga padat dan tajam di kisaran **3.500–6.000 huruf** (tetap jauh di atas ambang `cek_mutu.py`, lengkap perbandingan al-Itqan/al-Burhan, ayat rasm Utsmani `<p class="ayb">`, SVG kreatif beragam, `kr`, `is`, dan `nt`). Dua tokoh bernama as-Sakhawi dibedakan tegas kuncinya di `syarah/tokoh.json`: `as-Sakhawi` (Syamsuddin, w. 902 H) dan `'Alamuddin as-Sakhawi` (w. 643 H). Catatan kritis sains usang era 1940-an (akal batin, spiritisme, hipnosis magnetis) tersebar adil dan ilmiah di `03-016`..`03-019`.
- 2026-12-04: Pembeda kunci tokoh senama di M06–M07: `Abu al-Fadhl ar-Razi` (w. 454 H) vs `Fakhruddin ar-Razi` (w. 606 H); `Abu al-Qasim asy-Syathibi` (imam qira'at, w. 590 H) vs `asy-Syathibi` (ushul fikih, w. 790 H); `Muhammad al-Khudhari ad-Dimyathi` (nahwu/qira'at, w. 1287 H) vs `Muhammad al-Khudhari Bik` (sejarawan, w. 1345 H); `Mahmud bin Hamzah al-Kirmani` (Tajul Qurra', w. ±505 H) vs `al-Kirmani` (pensyarah Bukhari, w. 786 H); `Abu al-Qasim an-Naisaburi` (w. 406 H) vs `Abu Bakar an-Naisaburi` (w. 324 H); `Muqatil bin Sulaiman` (w. 150 H) vs `Muqatil bin Hayyan` (w. ±150 H).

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
| المذهب المختار / وجوه الاختلاف | mazhab terpilih (*al-madzhab al-mukhtar*) / sisi-sisi perbedaan bacaan (*wujuh al-ikhtilaf*) | M06 |
| الشاهد / التلقي / المراء | bukti petunjuk (*syahid*) / penerimaan lisan langsung (*talaqqi*) / perdebatan (*mira'*) | M06 |
| العرضة الأخيرة / الإبدال / الترادف | setoran terakhir (*al-'ardhah al-akhirah*) / penggantian huruf-kata (*ibdal*) / sinonim (*taraduf*) | M06 |
| الاستقراء التام / القراءة الشاذة والمدرجة | penelusuran menyeluruh (*istiqra' tam*) / *qira'ah syadzdzah* & *mudrajah* (sisipan tafsir) | M06 |
| اختلاف التنوع / اختلاف التناقض | perbedaan keragaman (*ikhtilaf tanawwu'*) / perbedaan pertentangan (*ikhtilaf tanaqudh*) | M06 |
| السماعي / القياسي / الضوابط | metode periwayatan (*sama'i*) / metode ciri (*qiyasi*) / kaidah pembeda (*dhawabith*) | M07 |
| الإيجاز / الإطناب / رعاية حال المخاطبين | peringkasan padat (*ijaz*) / peluasan berfaedah (*ithnab*) / melayani keadaan lawan bicara | M07 |
| أقسام القرآن / المقسم به وعليه | sumpah-sumpah Al-Qur'an (*aqsam al-Qur'an*) / alat sumpah (*muqsam bih*) & isi sumpah (*muqsam 'alaih*) | M07 |
| فواتح السور / الحروف المقطعة / التنصيف | pembuka surah (*fawatihus suwar*) / huruf *muqaththa'ah* / pembagian tepat separuh (*tanshif*) | M07 |
| حساب الجمل / جدل القرآن / دلالة التمانع | *hisab al-jummal* / *jadal al-Qur'an* / *dalil at-tamanu'* | M07 |

## Tokoh yang sudah ada di `syarah/tokoh.json`

255 tokoh: `'Abdul Hakim as-Siyalkuti`, `'Abdullah bin az-Zubair`, `'Abdurrahman bin Zaid bin Aslam`, `'Abidah as-Salmani`, `Abu 'Ubaid al-Qasim bin Sallam`, `Abu al-'Ala' al-Ma'arri`, `Abu al-'Aliyah`, `Abu al-Aswad ad-Du'ali`, `Abu al-Fadhl ar-Razi`, `Abu al-Laits as-Samarqandi`, `Abu al-Qasim al-Qusyairi`, `Abu al-Qasim an-Naisaburi`, `Abu al-Qasim asy-Syathibi`, `Abu Bakar al-Wasithi`, `Abu Bakar an-Naisaburi`, `Abu Bakar ash-Shiddiq`, `Abu Bakr Ibnul 'Arabi`, `Abu Bakrah`, `Abu Dawud`, `Abu Hanifah`, `Abu Hurairah`, `Abu Ja'far an-Nahhas`, `Abu Lahab`, `Abu Maisarah 'Amr bin Syurahbil`, `Abu Musa al-Asy'ari`, `Abu Muslim al-Isfahani`, `Abu Nu'aim al-Ashbahani`, `Abu Raja' al-'Utharidi`, `Abu Sa'id al-Khudri`, `Abu Salamah bin 'Abdurrahman`, `Abu Syamah`, `Abu Syuhbah`, `Abu Tammam`, `Abu Ya'la al-Maushili`, `Abu Yasir bin Akhthab`, `adh-Dhahhak`, `adz-Dzahabi`, `Ahmad bin Hanbal`, `'Aisyah`, `al-'Izz ad-Dairini`, `al-'Umani`, `al-Abhari`, `al-Asy'ari`, `al-Baihaqi`, `al-Baqillani`, `al-Bara' bin 'Azib`, `al-Bazzar`, `al-Bukhari`, `al-Bushiri`, `al-Fairuzabadi`, `al-Farra'`, `al-Ghazali`, `al-Hakim`, `al-Halimi`, `al-Haralli`, `al-Hariri`, `al-Harits al-Muhasibi`, `al-Harits bin Hisyam`, `al-Hasan al-Bashri`, `al-Hudzali`, `al-Hufi`, `al-Ja'bari`, `al-Jahizh`, `al-Kafiyaji`, `al-Khalil bin Ahmad`, `al-Khathib al-Baghdadi`, `al-Khaththabi`, `al-Kirmani`, `al-Kisa'i`, `al-Lihyani`, `al-Maraghi`, `al-Maturidi`, `al-Mawardi`, `al-Mughirah bin Syu'bah`, `al-Mutanabbi`, `al-Qadhi 'Iyadh`, `al-Qurthubi`, `al-Quthb ar-Razi`, `al-Udfuwi`, `al-Wahidi`, `al-Walid bin al-Mughirah`, `'Alamuddin as-Sakhawi`, `Alfred de Musset`, `'Ali bin Abi Thalib`, `'Ali bin al-Madini`, `'Ali Zainul 'Abidin`, `Aloys Sprenger`, `'Amr bin al-'Ash`, `an-Nasa'i`, `an-Nawawi`, `an-Nawwas bin Sam'an`, `Anas bin Malik`, `ar-Rummani`, `as-Sakhawi`, `as-Sakkaki`, `as-Sijistani`, `as-Subki`, `as-Suddi`, `as-Suhaili`, `as-Suyuthi`, `'Ashim bin 'Adi`, `asy-Sya'bi`, `asy-Syafi'i`, `asy-Syathibi`, `at-Taftazani`, `at-Tirmidzi`, `ath-Thabarani`, `ath-Thabari`, `ath-Thahawi`, `ath-Thayalisi`, `ath-Thibi`, `'Atha' bin Abi Rabah`, `Aus bin ash-Shamit`, `Ayyub as-Sakhtiyani`, `az-Zajjaj`, `az-Zamakhsyari`, `az-Zarkasyi`, `az-Zarqani`, `az-Zuhri`, `Bilal bin Rabah`, `Burhanuddin al-Biqa'i`, `David Hume`, `Ernest Renan`, `Fakhruddin ar-Razi`, `Franz Mesmer`, `Frederic Myers`, `George Bernard Shaw`, `Gustave Le Bon`, `Hamzah bin 'Abdul Muththalib`, `Harun ar-Rasyid`, `Hassan bin 'Athiyyah`, `Henri Milne-Edwards`, `Hilal bin Umayyah`, `Hisyam bin Hakim`, `Hudzaifah bin al-Yaman`, `Huyayy bin Akhthab`, `Ibnu 'Abbas`, `Ibnu 'Abdil Barr`, `Ibnu 'Athiyyah`, `Ibnu 'Umar`, `Ibnu Abi al-Fadhl al-Mursi`, `Ibnu Abi Hatim`, `Ibnu Abi Syaibah`, `Ibnu adh-Dhurais`, `Ibnu al-Anbari`, `Ibnu al-Faras`, `Ibnu al-Marzuban`, `Ibnu an-Naqib`, `Ibnu ash-Shabbagh`, `Ibnu Daqiq al-'Id`, `Ibnu Furak`, `Ibnu Hajar al-'Asqalani`, `Ibnu Hibban`, `Ibnu Ishaq`, `Ibnu Katsir`, `Ibnu Katsir al-Makki`, `Ibnu Khalawaih`, `Ibnu Khaldun`, `Ibnu Malik`, `Ibnu Mardawaih`, `Ibnu Mas'ud`, `Ibnu Mujahid`, `Ibnu Qutaibah`, `Ibnu Sa'dan`, `Ibnu Taimiyah`, `Ibnu Ummi Maktum`, `Ibnu Wahb`, `Ibnul Hajib`, `Ibnul Hashshar`, `Ibnul Jauzi`, `Ibnul Jazari`, `Ibnul Mu'tazz`, `Ibnul Qayyim`, `Ibnush Shalah`, `'Ikrimah`, `Imam al-Haramain`, `'Izzuddin bin 'Abdussalam`, `Ja'far bin Abi Thalib`, `Jabir bin 'Abdillah`, `Jalaluddin al-Bulqini`, `Jalaluddin al-Mahalli`, `Jubair bin Muth'im`, `Jundub bin 'Abdillah`, `Ka'b bin al-Asyraf`, `Khadijah binti Khuwailid`, `Khaulah binti Tsa'labah`, `Mahmud Abu Daqiqah`, `Mahmud bin Hamzah al-Kirmani`, `Maimun bin Mihran`, `Makki bin Abi Thalib`, `Malik`, `Manna' al-Qaththan`, `Marwan bin al-Hakam`, `Mu'awiyah bin Abi Sufyan`, `Muhammad 'Abduh`, `Muhammad 'Abdullah Darraz`, `Muhammad 'Ali Salamah`, `Muhammad al-Khudhari ad-Dimyathi`, `Muhammad al-Khudhari Bik`, `Muhammad Bakhit al-Muthi'i`, `Muhammad bin Ka'b al-Qurazhi`, `Muhammad bin Sirin`, `Muhammad Farid Wajdi`, `Mujahid`, `Muqatil bin Hayyan`, `Muqatil bin Sulaiman`, `Mush'ab bin 'Umair`, `Mushthafa Shabri`, `Mushthafa Shadiq ar-Rafi'i`, `Muslim`, `Najmuddin ath-Thufi`, `Plato`, `Qasim bin Tsabit`, `Qatadah`, `Rasyid Ridha`, `Rukanah bin 'Abdi Yazid`, `Sa'd bin Abi Waqqash`, `Sa'id bin al-Musayyab`, `Sa'id bin Jubair`, `Sahl bin Sa'd`, `Samuel Manning`, `Samurah bin Jundub`, `Shafwan bin Umayyah`, `Shubhi ash-Shalih`, `Sibawaih`, `Sufyan bin 'Uyainah`, `Sulaiman bin Shurad`, `Sully Prudhomme`, `Syaidzalah`, `Syamsuddin al-Khuwayyi`, `Syu'bah bin al-Hajjaj`, `Thahir al-Jaza'iri`, `Thalhah bin Musharrif`, `Thanthawi Jauhari`, `Theodor Nöldeke`, `Tsabit bin Qais`, `Ubay bin Ka'b`, `'Umar bin Abi Rabi'ah`, `'Umar bin al-Khaththab`, `Ummu Salamah`, `'Urwah bin az-Zubair`, `'Utsman bin 'Affan`, `'Utsman bin Abi al-'Ash`, `'Utsman bin Thalhah`, `'Uwaimir al-'Ajlani`, `W. Montgomery Watt`, `Wahsyi bin Harb`, `Waki' bin al-Jarrah`, `Waliyuddin al-Mallawi`, `Waraqah bin Naufal`, `Ya'la bin Umayyah`, `Yahya bin Sallam`, `Zaid bin Arqam`, `Zaid bin Aslam`, `Zaid bin Tsabit`.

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
  - `06-002` (`أبو بكر` semestinya `أبو بكرة`, `سلمان بن صرد` semestinya `سليمان`, `قراءة سوق` semestinya `سوى`); `06-003` (`وحدتموه` semestinya `وجدتموه`); `06-004` (`أحجار المروة` semestinya `المراء`, `بحده` semestinya `نجده`); `06-005` (`العرب الذي`); `06-006` (`سياسةالقرشيين`); `06-007`/`06-012`/`06-018` (harakat `فَاسَعَوْا` semestinya `فَاسْعَوْا`); `06-008` (duplikasi dua kalimat syahid 3 & 5); `06-010` (`اللوائح` semestinya `اللوامح`, `رَبَّنَا بَاعِدْ` tercetak ulang untuk `رَبُّنَا بَعَّدَ`); `06-011` (`ننشزها بالراء` semestinya `ننشرها`, `قدرين القيامة`); `06-012` (`باللفظ` semestinya `بالنقط`); `06-013` (`إسكان` untuk harakat fathah/nashab); `06-014` (nisbat kutipan Ibnul Jazari kepada Ibnu Qutaibah); `06-016` (`وجود سبعة` semestinya `وجوه`); `06-018` (`طلحة بن مطرف` semestinya `مصرف`, `بالإبطال` semestinya `بالإبدال`); `06-022` (`النوع` semestinya `النزاع`, `نجمع` semestinya `تجمع`); `06-024` (`ثعلب` semestinya `ثعلبة`); `06-025` (`ومتشابهة` semestinya `ومتشابه`); `06-026` (`ولا يدري` semestinya `ولا أدري`, penomoran ganda `10-`); `06-029` (`أوراع` semestinya `أوزاع`, `بخط` semestinya `بحظ`).
  - `07-001` (`الدريني` semestinya `الديريني`); `07-002` (`سابقة` semestinya `سابقه`); `07-003` (`لم يأمر به` semestinya `لم يؤمر به`); `07-004` (`السورة الأخيرة` semestinya `السور`); `07-007` (`للآباد` semestinya `للآباء`); `07-008` (judul `الشبهة الأولى` menempel di ujung bait syair); `07-010` (`التفريع`/`تنويعا` semestinya `التقريع`/`تقريعا`, nisbat QS. 3:112 ke al-Baqarah); `07-011` (`فميا وقع فهي` semestinya `فيما وقع فيه`); `07-015` (`منبئة`/`وألميعة` semestinya `منبثة`/`وألمعية`); `07-017` (judul `الشبهة الرابعة` menempel, `مقتضى الحل` semestinya `الحال`, `سبق` semestinya `سيق`); `07-018` (`ولا يبق` semestinya `يبقى`); `07-020` (`كتبه`/`حكمة` semestinya `كتبة`/`حكمه`); `07-021` (`الخلفاء` semestinya `الخفاء`, gugur `لا` sebelum `ينافي`); `07-022` (ejaan Yunani `ثبو/ايوث/ثوتير`); `07-024` (`وعشرون` semestinya `وعشرين`, pengulangan `مؤخر`); `07-026` (`وتجنبهم` semestinya `وتجنيهم`).

