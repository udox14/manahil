# Manahil al-'Irfan fi 'Ulum al-Qur'an — buku digital beranotasi

Matan az-Zarqani (cet. al-Halabi) + hasyiyah, terjemah utuh, dan penjelasan, untuk pembaca Maktabah/Kitabuna.

Mulai di sini: **`AGENTS.md` → `PANDUAN.md` → `PROGRES.md`**.

```
python3 ambil.py --daftar          # peta seluruh kitab
python3 ambil.py 5                 # peta Mabhats 5
python3 ambil.py 05-002 --banding  # bahan satu unit
python3 cari.py ayat 2:106         # ayat rasm Utsmani + terjemah
python3 cek_mutu.py 05-002         # gerbang mutu
python3 build.py 5                 # tulis dist/*.html
```
Hanya butuh Python 3.9+ (tanpa paket tambahan).
