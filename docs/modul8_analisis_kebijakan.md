# Modul 8 — Analisis Validitas Kebijakan Proyek (Inferensi FOL & Streamlit)

**Topik Tugas Besar:** Optimasi Rute Perjalanan Menuju POLBAN Berdasarkan Kondisi Jalan dan Perbaikan Drainase Kota Cimahi  
**Sumber Data Graf:** `case_06_perbaikan_drainase.yaml`  
**Penyusun:**
- **079 – M. Zaky Al Askary:** Tugas B — Knowledge Base (`kb/prolog_kb.pl`), Aplikasi Streamlit (`app/app_inferensi_streamlit.py`), 3 Screenshot Wajib, Lesson Learnt, & Tugas Baca Mandiri.
- **087 – Septian Fakhrul H.:** Tugas A — Kasus Hoax Pemilu (`kb/kasus_hoax.pl`), Formulasi FOL Tugas B, Tabel Struktur Argumen, & Analisis Rantai Penalaran 5 Inferensi.

---

## Tugas A: Validitas Kebijakan Pemberantasan Hoax (Rantai Inferensi 3 Langkah)

> **[BAGIAN SEPTIAN — 087]**  
> *Silakan lengkapi bagian ini dari `kb/kasus_hoax.pl`.*

- **Formulasi FOL (Premis 1, 2, 3):** *(diisi Septian)*
- **Implementasi Prolog (`kb/kasus_hoax.pl` / PySwip):** *(diisi Septian)*
- **Hasil Query `?- sulit_diberantas(akun1).`:** *(diisi Septian)*
- **Analisis Rantai Penalaran & Aturan Inferensi:** *(diisi Septian)*
- **Lesson Learnt Tugas A:** *(diisi Septian)*

---

## Tugas B: Validitas Kebijakan Tugas Besar (Rantai Inferensi 3 Langkah)

**Topik Tugas Besar:** Optimasi Rute Perjalanan Menuju POLBAN Berdasarkan Kondisi Jalan dan Perbaikan Drainase Kota Cimahi (`case_06_perbaikan_drainase.yaml`).

### Tahap 1: Brainstorming & Pembangunan Knowledge Base (`kb/prolog_kb.pl`)

Selaras dengan konstanta dan predikat pada **Modul 7** (`modules/modul7_fol/main.py`) serta data graf **`case_06_perbaikan_drainase.yaml`**:

1. **Predikat Dasar (6 Predikat Dasar + 5 Predikat Inferensi):**
   - `perbaikan_drainase(X)` — Ruas jalan `X` terdampak proyek galian perbaikan drainase.
   - `kondisi_jalan(X, Kondisi)` — Kondisi fisik jalan (`impassable`, `sedang`, `baik`).
   - `lalu_lintas(X, Level)` — Kondisi lalu lintas (`impassable`, `congested`, `moderate`, `fast`).
   - `jenis_jalan(X, Jenis)` — Klasifikasi jenis jalan (`impassable`, `besar`, `sedang`, `gang`).
   - `ruas_utama(X)` — Ruas `X` merupakan ruas jalur utama menuju POLBAN.
   - `memiliki_alternatif(X, Y)` — Ruas `X` dapat dialihkan menuju ruas alternatif `Y`.

2. **Konstanta Ruas Jalan (6 Konstanta dari `case_06_perbaikan_drainase.yaml`):**

| Konstanta | Segmen Jalan (Node) | Jarak | Traffic | Jenis | Kondisi | Bobot |
| :--- | :--- | :---: | :--- | :--- | :--- | :---: |
| `garis_1` | `rumah mail` → `pertigaan gang awi` (`node_0` → `node_1`) | 895 m | `moderate` | `sedang` | `sedang` | 3.58 mnt |
| `garis_3` | `pertigaan gang awi` → `tembusan gang awi` (`node_1` → `node_4`) | 425 m | `moderate` | `gang` | `baik` | 2.18 mnt |
| `garis_7` | `tembusan gang awi` → `bunderan pemkot` (`node_4` → `node_5`) | 231 m | `fast` | `besar` | `baik` | 0.41 mnt |
| `garis_8` | `pertigaan pemkot-ciawitali` → `bunderan pemkot` (`node_2` → `node_5`) | 615 m | `impassable` | `impassable` | `impassable` | 999999.0 |
| `garis_18` | `bunderan pemkot` → `pertigaan cihanjuang-nur` (`node_5` → `node_9`) | 631 m | `congested` | `besar` | `baik` | 2.11 mnt |
| `garis_22` | `pertigaan sariwangi-gumil` → `gerbang polban 2` (`node_11` → `node_16`) | 2610 m | `fast` | `besar` | `sedang` | 5.95 mnt |

3. **Knowledge Base Lengkap (`kb/prolog_kb.pl` — 24 Facts & 5 Rules):**

```prolog
% =================================================================
% FILE: prolog_kb.pl
% Knowledge Base Logika Orde Pertama (FOL) — Modul 8 Tugas B
% Kasus    : case_06_perbaikan_drainase.yaml
% Tema     : Optimasi Rute Perjalanan Menuju Polban Berdasarkan
%            Kondisi Jalan dan Perbaikan Drainase Kota Cimahi
% =================================================================

% -----------------------------------------------------------------
% 1. DEFINISI FACTS (6 Predikat Dasar, 6 Konstanta, 24 Facts)
% -----------------------------------------------------------------

perbaikan_drainase(garis_8).

kondisi_jalan(garis_8, impassable).
kondisi_jalan(garis_18, baik).
kondisi_jalan(garis_1, sedang).
kondisi_jalan(garis_3, baik).
kondisi_jalan(garis_7, baik).
kondisi_jalan(garis_22, sedang).

lalu_lintas(garis_8, impassable).
lalu_lintas(garis_18, congested).
lalu_lintas(garis_1, moderate).
lalu_lintas(garis_3, moderate).
lalu_lintas(garis_7, fast).
lalu_lintas(garis_22, fast).

jenis_jalan(garis_8, impassable).
jenis_jalan(garis_18, besar).
jenis_jalan(garis_1, sedang).
jenis_jalan(garis_3, gang).
jenis_jalan(garis_7, besar).
jenis_jalan(garis_22, besar).

ruas_utama(garis_8).
ruas_utama(garis_18).
ruas_utama(garis_22).

memiliki_alternatif(garis_8, garis_7).
memiliki_alternatif(garis_18, garis_22).

% -----------------------------------------------------------------
% 2. DEFINISI RULES (5 Rules FOL, masing-masing >= 2 predikat body)
%    Rule 1 -> Rule 2 -> Rule 3 membentuk Rantai Inferensi 3 Langkah
% -----------------------------------------------------------------

% Rule 1 (Langkah 1: P1 -> P2)
akses_terputus(X) :-
    perbaikan_drainase(X),
    kondisi_jalan(X, impassable).

% Rule 2 (Langkah 2: P2 -> P3)
hambatan_kritis(X) :-
    akses_terputus(X),
    ruas_utama(X).

% Rule 3 (Langkah 3: P3 -> P4)
butuh_pengalihan_rute(X) :-
    hambatan_kritis(X),
    lalu_lintas(X, impassable).

% Rule 4 (Evaluasi Kelayakan Jalur Alternatif)
rute_alternatif_layak(Y) :-
    lalu_lintas(Y, fast),
    jenis_jalan(Y, besar),
    kondisi_jalan(Y, baik).

% Rule 5 (Prioritas Kebijakan Pengalihan Rute — Kombinasi Rule 3 & Rule 4)
prioritas_pengalihan(X, Y) :-
    butuh_pengalihan_rute(X),
    memiliki_alternatif(X, Y),
    rute_alternatif_layak(Y).
```

---

### Tahap 2: Formulasi FOL & Struktur Argumen (Rantai Inferensi 3 Langkah)

> **[BAGIAN SEPTIAN — 087]**  
> *Silakan lengkapi narasi Formulasi FOL untuk 5 Rules di atas ($\forall, \to, \land$) dan tabel Struktur Argumen `P1 → P2 → P3 → P4` dengan fakta spesifik `garis_8`.*

---

### Tahap 3: Analisis 5 Inferensi

Berikut ringkasan hasil pengujian 5 query inferensi + 1 query kustom yang sudah tervalidasi di PySwip & Streamlit:

| No | Nama Inferensi | Query Prolog | Hasil Uji | Jenis Inferensi & Rantai Penalaran |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Akses Jalan Terputus | `akses_terputus(X)` | `VALID. Hasil: X = garis_8` | *(lengkapi analisis — Septian)* |
| 2 | Hambatan Kritis Jalur Utama | `hambatan_kritis(X)` | `VALID. Hasil: X = garis_8` | *(lengkapi analisis — Septian)* |
| 3 | Kebutuhan Pengalihan Rute | `butuh_pengalihan_rute(X)` | `VALID. Hasil: X = garis_8` | *(lengkapi analisis — Septian)* |
| 4 | Prioritas Kebijakan Pengalihan | `prioritas_pengalihan(X, Y)` | `VALID. Hasil: X = garis_8, Y = garis_7` | *(lengkapi analisis — Septian)* |
| 5 | Uji Fakta Negatif | `perbaikan_drainase(garis_22)` | `TIDAK VALID / TIDAK DITEMUKAN (False)` | *(lengkapi analisis — Septian)* |
| Kustom | Validasi Spesifik `garis_8` | `butuh_pengalihan_rute(garis_8)` | `VALID. Proposisi terbukti benar (True)` | *(opsional — Septian)* |

> **[BAGIAN SEPTIAN — 087]**  
> *Silakan jabarkan langkah rantai penalaran detail (dari fakta hingga kesimpulan) untuk setiap dari 5 inferensi di atas.*

---

### Tahap 4: Pembuatan UI Sederhana dengan Streamlit

#### 1. Instalasi dan Cara Menjalankan
```bash
pip install -r requirements.txt
streamlit run app/app_inferensi_streamlit.py
```

#### 2. Kode Program
Kode lengkap antarmuka Streamlit tersimpan di `app/app_inferensi_streamlit.py` (memuat `kb/prolog_kb.pl` via `pyswip.Prolog`, menampilkan referensi konstanta Case 06 YAML, 5 tombol pengujian inferensi, serta input *Query Kustom* dengan perbaikan pemformatan hasil *ground query* `[{}]`).

#### 3. Bukti Tangkapan Layar (3 Screenshot Wajib)

1. **Tampilan Umum Knowledge Base (`kb/prolog_kb.pl`):**  
   ![Tampilan Umum KB](assets/screenshots/01_tampilan_umum_kb.png)

2. **Bukti Pengujian Satu Inferensi Rantai 3 Langkah (`butuh_pengalihan_rute(X)`):**  
   ![Uji Rantai 3 Langkah](assets/screenshots/02_uji_rantai_3_langkah.png)

3. **Bukti Pengujian Satu Query Kustom (`butuh_pengalihan_rute(garis_8)`):**  
   ![Uji Query Kustom](assets/screenshots/03_uji_query_kustom.png)

#### 4. Lesson Learnt (Tugas B)
Melalui praktikum Modul 8 Tugas B, kami memahami bagaimana membangun *Knowledge Base* Logika Orde Pertama (FOL) dari data nyata proyek perbaikan drainase Kota Cimahi (`case_06_perbaikan_drainase.yaml`) ke dalam file eksternal `prolog_kb.pl`, lalu mengintegrasikannya ke aplikasi web interaktif menggunakan Python (`pyswip`) dan Streamlit. Dengan menyusun rantai inferensi 3 langkah (*Hypothetical Syllogism*) mulai dari `perbaikan_drainase(garis_8)` hingga `butuh_pengalihan_rute(garis_8)` dan menggabungkannya dengan aturan kelayakan rute alternatif (`prioritas_pengalihan(garis_8, garis_7)`), mesin inferensi Prolog terbukti mampu memvalidasi argumen kebijakan pengalihan rute secara otomatis dan *real-time*. Selain itu, pemisahan antara *Knowledge Base* (`.pl`) dan antarmuka pengguna (`Streamlit`) membuat sistem lebih modular, mudah diuji baik untuk kasus positif maupun negatif, serta siap dikembangkan dengan penambahan fakta ruas jalan baru tanpa mengubah logika antarmuka.

---

## Tugas Baca dan Persiapan Mandiri (Halaman Akhir Modul 8)

*(Diselaraskan dengan jawaban persiapan materi Unifikasi & Resolusi pada Modul 9)*

1. **Perbedaan mendasar antara Term dan Predikat dalam Logika Orde Pertama (FOL):**
   - **Term** merepresentasikan objek atau entitas dalam domain pembicaraan, yang dapat berupa konstanta (misalnya `garis_8`, `bandung`), variabel (misalnya `X`, `Y`), atau fungsi (misalnya `jarak(615.0)`). Term tidak memiliki nilai kebenaran (*true/false*).
   - **Predikat** menyatakan sifat (properti) dari suatu objek atau relasi antar objek (misalnya `perbaikan_drainase(garis_8)`, `memiliki_alternatif(garis_8, garis_7)`). Predikat menghasilkan nilai kebenaran (benar atau salah) ketika argumen-argumennya (term) diisi.

2. **Contoh dua term yang tidak dapat diunifikasi dan alasannya:**
   - Contoh: `suka(ali, X)` dan `suka(budi, apel)`. Keduanya gagal diunifikasi karena meskipun nama predikat (`suka`) dan jumlah argumennya (2 argumen) sama, argumen pertama pada kedua term adalah konstanta yang berbeda (`ali` vs `budi`). Konstanta tidak dapat disubstitusi oleh konstanta lain, sehingga tidak ada substitusi (MGU) yang dapat membuat keduanya identik.

3. **Proses Prolog untuk query `?- pusat_distribusi(X).` hingga mencocokkan `X` dengan `bandung`:**
   - Prolog melakukan proses **Unifikasi** dan **Resolusi (*backward chaining*)**: pertama, goal `pusat_distribusi(X)` diunifikasi dengan *head* dari rule `pusat_distribusi(X) :- punya_gudang(X)`. Selanjutnya Prolog menelusuri *body* rule sebagai subgoal baru, yaitu `punya_gudang(X)`. Subgoal tersebut kemudian diunifikasi dengan fakta `punya_gudang(bandung).` di *Knowledge Base* sehingga menghasilkan substitusi (MGU) `{X / bandung}` dan mengembalikan hasil `X = bandung`.

4. **Mengapa Algoritma Resolusi lebih efisien dibandingkan Tabel Kebenaran untuk FOL:**
   - Dalam FOL, domain objek bisa sangat besar atau bahkan tak hingga (*infinite*), sehingga Tabel Kebenaran tidak mungkin mengevaluasi semua kombinasi interpretasi secara menyeluruh. Sebaliknya, Algoritma Resolusi menggunakan metode pembuktian lewat sangkalan (*proof by refutation*): formula diubah menjadi *Clausal Form*, ditambahkan negasi dari goal, lalu hanya klausa-klausa yang relevan yang digabungkan menggunakan unifikasi (MGU) hingga ditemukan kontradiksi (klausa kosong $\square$), sehingga jauh lebih terarah dan efisien.

5. **Apa yang terjadi pada rule `prioritas(X) :- gudang(X), wajib_salur(X).` jika Prolog gagal menemukan fakta `gudang(X)`:**
   - Operator koma (`,`) pada Prolog menyatakan konjungsi (*AND*) yang dievaluasi dari kiri ke kanan. Jika subgoal pertama `gudang(X)` gagal ditemukan, evaluasi rule langsung gagal (*short-circuit*) tanpa perlu memeriksa subgoal kedua `wajib_salur(X)` untuk nilai `X` tersebut. Prolog akan melakukan *backtracking* mencari alternatif lain, dan jika tidak ada, query mengembalikan `False`.
