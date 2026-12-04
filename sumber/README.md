# Sumber

| File | Isi | Asal |
|---|---|---|
| `manahil.txt` | Matan *Manahil al-'Irfan* + hasyiyah az-Zarqani, penanda halaman `(j/h)` (menutup halaman), cet. ke-3 Isa al-Babi al-Halabi, 2 juz | export al-Maktabah asy-Syamilah (.doc dari Udox, dikonversi UTF-8) |
| `itqan.txt` | *al-Itqan fi 'Ulum al-Qur'an*, as-Suyuthi, tahqiq Abu al-Fadhl Ibrahim, 1394 H, 4 jilid. Judul bab `### |`, penanda `PageVxxPyyy` (menutup halaman) | OpenITI `0911Suyuti.Itqan.Shamela0011728-ara1` |
| `burhan.txt` | *al-Burhan fi 'Ulum al-Qur'an*, az-Zarkasyi, tahqiq Abu al-Fadhl Ibrahim, al-Halabi 1376 H, 4 jilid | OpenITI `0794BadrDinZarkashi.BurhanFiCulumQuran.Shamela0011436-ara1` |
| `quran.json` | Teks Al-Qur'an rasm Utsmani (QuranEnc) + terjemah Kemenag per ayat, nama surah | paket npm `quran-json` 3.1.2 (CC BY-SA 4.0) |
| `banding-peta.json` | peta mabhats → bab (naw') padanan di al-Itqan & al-Burhan (nomor baris 0-based) | disusun manual 2026-12-04 |
| `parse.py` | membangun `../data.json` dari `manahil.txt` + `koreksi.json`, menulis `laporan-parse.txt` | |
| `koreksi.json` | koreksi manual: `bukan_judul`, `judul`, `pecah_sebelum`, `gabung_sebelum` | |
| `laporan-parse.txt` | hasil parse terakhir: jumlah unit per mabhats, hasyiyah yang ditempel di akhir paragraf | |

Pengantar muhaqqiq modern di al-Itqan (baris < 177) dan al-Burhan (baris < 312) **tidak diindeks dan tidak boleh dikutip** karena masih berhak cipta.

Menjalankan ulang (hanya bila sumber/koreksi berubah):
```
python3 sumber/parse.py        # menolak bila unit yang sudah disyarah bergeser; --paksa hanya atas izin Udox
python3 build.py --cek
```
Lisensi korpus OpenITI: CC BY-NC-SA 4.0 (teks asalnya dari al-Maktabah asy-Syamilah).
