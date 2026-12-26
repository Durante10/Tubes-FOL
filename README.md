# Tubes-FOL — Optimasi Rute Menuju Polban (Perbaikan Drainase Kota Cimahi)

Repository praktikum **Matematika Diskrit Lanjut — First-Order Logic (Modul 6–9)** berbasis kasus **`case_06_perbaikan_drainase.yaml`** (Proyek Perbaikan Drainase Kota Cimahi menuju Polban).

## Anggota Kelompok (2C-D4)
- **069** — Farrel Syauqy A. *(Modul 7: FOL, Struktur & Evaluasi Model)*
- **079** — M. Zaky Al Askary *(Modul 8 Tugas B: Knowledge Base Prolog & Aplikasi Streamlit)*
- **087** — Septian Fakhrul H. *(Modul 8 Tugas A: Kasus Hoax & Laporan Analisis Kebijakan)*
- **090** — Syaqila Dwina P. *(Modul 9: Analisis Unifikasi MGU & Pembuktian Resolusi)*

## Struktur Proyek

```text
Tubes-FOL/
├── app/
│   └── app_inferensi_streamlit.py   # GUI Streamlit Modul 8 Tugas B (079 - Zaky)
├── kb/
│   ├── prolog_kb.pl                 # Knowledge Base FOL Modul 8 (079 - Zaky)
│   └── kasus_hoax.pl                # Knowledge Base Modul 8 Tugas A (087 - Septian)
├── modules/
│   ├── modul6_proposisi/main.py     # Modul 6: Logika Proposisi (Selesai)
│   └── modul7_fol/main.py           # Modul 7: Predikat n-ary, Struktur & Rules (069 - Farrel)
├── docs/
│   ├── modul6_definisi_isu.md
│   ├── modul7_evaluasi_model.md     # Tugas C HOTS Modul 7 (069 - Farrel)
│   ├── modul8_analisis_kebijakan.md # Formulasi FOL & Analisis Modul 8 (087 - Septian)
│   ├── modul9_unifikasi_resolusi.md # Unifikasi & Resolusi Modul 9 (090 - Syaqila)
│   └── assets/screenshots/          # Screenshot hasil pengujian Streamlit
└── requirements.txt
```

## Cara Menjalankan

1. Pastikan **SWI-Prolog** sudah terinstal dan masuk ke `PATH`.
2. Instal dependensi Python:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan masing-masing modul dari root `Tubes-FOL/`:
   - **Modul 6:** `python modules/modul6_proposisi/main.py`
   - **Modul 7:** `python modules/modul7_fol/main.py`
   - **Modul 8 (Streamlit GUI):** `streamlit run app/app_inferensi_streamlit.py`

## Konstanta & Rules Acuan Bersama (Sinkron Modul 7–9)
- **Konstanta (`case_06_perbaikan_drainase.yaml`):** `garis_1`, `garis_3`, `garis_7`, `garis_8`, `garis_18`, `garis_22`.
- **Rantai Inferensi 3 Langkah (`kb/prolog_kb.pl`):**
  1. `akses_terputus(X) :- perbaikan_drainase(X), kondisi_jalan(X, impassable).`
  2. `hambatan_kritis(X) :- akses_terputus(X), ruas_utama(X).`
  3. `butuh_pengalihan_rute(X) :- hambatan_kritis(X), lalu_lintas(X, impassable).`
- **Rules Tambahan Kebijakan Pengalihan:**
  4. `rute_alternatif_layak(Y) :- lalu_lintas(Y, fast), jenis_jalan(Y, besar), kondisi_jalan(Y, baik).`
  5. `prioritas_pengalihan(X, Y) :- butuh_pengalihan_rute(X), memiliki_alternatif(X, Y), rute_alternatif_layak(Y).`
