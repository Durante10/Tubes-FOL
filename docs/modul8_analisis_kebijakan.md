# Modul 8 — Analisis Validitas Kebijakan Proyek (Inferensi FOL & Streamlit)

**Topik Tugas Besar:** Optimasi Rute Perjalanan Menuju POLBAN Berdasarkan Kondisi Jalan dan Perbaikan Drainase Kota Cimahi  
**Sumber Data Graf:** `case_06_perbaikan_drainase.yaml`  
**Penyusun:**
- **079 – M. Zaky Al Askary:** Tugas B — Knowledge Base (`kb/prolog_kb.pl`), Aplikasi Streamlit (`app/app_inferensi_streamlit.py`), 3 Screenshot Wajib, Lesson Learnt, & Tugas Baca Mandiri.
- **087 – Septian Fakhrul H.:** Tugas A — Kasus Hoax Pemilu (`kb/kasus_hoax.pl`), Formulasi FOL Tugas B, Tabel Struktur Argumen, & Analisis Rantai Penalaran 5 Inferensi.

---

## Tugas A: Validitas Kebijakan Pemberantasan Hoax (Rantai Inferensi 3 Langkah)

**Argumen:** Akun1 yang menyebarkan hoax pasti akan sulit diberantas.

#### Formulasi FOL

| Premis | Pernyataan | Notasi FOL |
| :--- | :--- | :--- |
| Premis 1 | Setiap akun yang anonim akan sulit dilacak | ∀ x (Anonim(x) → SulitDilacak(x)) |
| Premis 2 | Setiap akun yang menyebarkan hoax terbukti anonim | ∀ x (MenyebarkanHoax(x) → Anonim(x)) |
| Premis 3 | Setiap akun yang sulit dilacak akan sulit diberantas | ∀ x (SulitDilacak(x) → SulitDiberantas(x)) |
| Fakta spesifik | Akun1 menyebarkan hoax | MenyebarkanHoax(akun1) |
| Kesimpulan | Akun1 sulit diberantas | SulitDiberantas(akun1) |

Fakta `menyebarkan_hoax(akun1)` diambil dari frasa "Akun1 yang menyebarkan hoax" pada kesimpulan argumen.

#### Implementasi Prolog (`kb/kasus_hoax.pl`)

```prolog
% Modul 8 Tugas A - Validitas Kebijakan Pemberantasan Hoax Pemilu

% Premis 1: setiap akun yang anonim akan sulit dilacak
sulit_dilacak(X) :- anonim(X).

% Premis 2: setiap akun yang menyebarkan hoax terbukti anonim
anonim(X) :- menyebarkan_hoax(X).

% Premis 3: setiap akun yang sulit dilacak akan sulit diberantas
sulit_diberantas(X) :- sulit_dilacak(X).

% Fakta spesifik
akun(akun1).
menyebarkan_hoax(akun1).
```

#### Program PySwip (`kasus_hoax.py`)

```python
from pathlib import Path
from pyswip import Prolog

prolog = Prolog()
prolog.consult((Path(__file__).parent / "kasus_hoax.pl").as_posix())

for q in ["menyebarkan_hoax(akun1)", "anonim(akun1)", "sulit_dilacak(akun1)",
          "sulit_diberantas(akun1)", "sulit_diberantas(akun2)"]:
    print(f"?- {q}.  ->  {bool(list(prolog.query(q)))}")
```

#### Hasil Inferensi

```text
?- menyebarkan_hoax(akun1).  ->  True
?- anonim(akun1).  ->  True
?- sulit_dilacak(akun1).  ->  True
?- sulit_diberantas(akun1).  ->  True
?- sulit_diberantas(akun2).  ->  False
```


#### Analisis Rantai Penalaran

| Langkah | Diketahui | Aturan Inferensi | Diperoleh |
| :-: | :--- | :--- | :--- |
| 1 | Premis 2 dan MenyebarkanHoax(akun1) | Instansiasi Universal, Modus Ponens | Anonim(akun1) |
| 2 | Premis 1 dan hasil langkah 1 | Instansiasi Universal, Modus Ponens | SulitDilacak(akun1) |
| 3 | Premis 3 dan hasil langkah 2 | Instansiasi Universal, Modus Ponens | SulitDiberantas(akun1) |

Secara *Hypothetical Syllogism*, Premis 2, 1, dan 3 dapat dirangkai menjadi ∀ x (MenyebarkanHoax(x) → SulitDiberantas(x)).

Prolog bekerja secara *backward chaining*: `sulit_diberantas(akun1)` → `sulit_dilacak(akun1)` → `anonim(akun1)` → `menyebarkan_hoax(akun1)`, yang cocok dengan fakta. Substitusinya `{X / akun1}`. Jadi kesimpulan argumen ini **valid**. Valid berarti kesimpulan mengikuti premis, sedangkan kebenaran premisnya di dunia nyata (misalnya apakah semua penyebar hoax pasti anonim) masih perlu dibuktikan dengan data.

#### Lesson Learnt Tugas A

Argumen kebijakan dapat dipecah menjadi rule dan fakta sehingga setiap langkah penalarannya bisa diperiksa. Urutan penulisan premis tidak menentukan urutan inferensi: Premis 2 justru dipakai pertama. `akun2` menghasilkan `False` karena tidak ada faktanya (*closed world assumption*), bukan karena terbukti tidak menyebarkan hoax.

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

#### Formulasi FOL 5 Rules

| Rule | Formulasi FOL |
| :--- | :--- |
| 1. Akses terputus | ∀ x ((PerbaikanDrainase(x) ∧ KondisiJalan(x, impassable)) → AksesTerputus(x)) |
| 2. Hambatan kritis | ∀ x ((AksesTerputus(x) ∧ RuasUtama(x)) → HambatanKritis(x)) |
| 3. Butuh pengalihan | ∀ x ((HambatanKritis(x) ∧ LaluLintas(x, impassable)) → ButuhPengalihanRute(x)) |
| 4. Alternatif layak | ∀ y ((LaluLintas(y, fast) ∧ JenisJalan(y, besar) ∧ KondisiJalan(y, baik)) → RuteAlternatifLayak(y)) |
| 5. Prioritas pengalihan | ∀ x ∀ y ((ButuhPengalihanRute(x) ∧ MemilikiAlternatif(x, y) ∧ RuteAlternatifLayak(y)) → PrioritasPengalihan(x, y)) |

#### Struktur Argumen (`P1 → P2 → P3 → P4`)

Keterangan: P1 = PerbaikanDrainase, P2 = AksesTerputus, P3 = HambatanKritis, P4 = ButuhPengalihanRute, k = `garis_8`.

| Premis | Notasi Formal | Deskripsi |
| :--- | :--- | :--- |
| Premis 1 (Rule) | (P1(x) ∧ KondisiJalan(x, impassable)) → P2(x) | Ruas dengan proyek drainase yang tidak bisa dilewati berarti aksesnya terputus |
| Premis 2 (Rule) | (P2(x) ∧ RuasUtama(x)) → P3(x) | Akses terputus pada ruas utama menjadi hambatan kritis |
| Premis 3 (Rule) | (P3(x) ∧ LaluLintas(x, impassable)) → P4(x) | Hambatan kritis dengan lalu lintas impassable membutuhkan pengalihan |
| Fakta Spesifik | P1(k), KondisiJalan(k, impassable), RuasUtama(k), LaluLintas(k, impassable) | Fakta tentang `garis_8` |
| Kesimpulan Logis | P4(k) | `garis_8` membutuhkan pengalihan rute |

---

### Tahap 3: Analisis 5 Inferensi

Berikut ringkasan hasil pengujian 5 query inferensi + 1 query kustom yang sudah tervalidasi di PySwip & Streamlit:

| No | Nama Inferensi | Query Prolog | Hasil Uji | Jenis Inferensi & Rantai Penalaran |
| :-: | :--- | :--- | :--- | :--- |
| 1 | Akses Jalan Terputus | `akses_terputus(X)` | `VALID. Hasil: X = garis_8` | Modus Ponens (dengan konjungsi) |
| 2 | Hambatan Kritis Jalur Utama | `hambatan_kritis(X)` | `VALID. Hasil: X = garis_8` | Hypothetical Syllogism 2 langkah |
| 3 | Kebutuhan Pengalihan Rute | `butuh_pengalihan_rute(X)` | `VALID. Hasil: X = garis_8` | Hypothetical Syllogism 3 langkah |
| 4 | Prioritas Kebijakan Pengalihan | `prioritas_pengalihan(X, Y)` | `VALID. Hasil: X = garis_8, Y = garis_7` | Gabungan: rantai 3 langkah dan konjungsi |
| 5 | Uji Fakta Negatif | `perbaikan_drainase(garis_22)` | `TIDAK VALID / TIDAK DITEMUKAN (False)` | Pencocokan fakta gagal (*closed world assumption*) |
| Kustom | Validasi Spesifik `garis_8` | `butuh_pengalihan_rute(garis_8)` | `VALID. Proposisi terbukti benar (True)` | Hypothetical Syllogism 3 langkah (*ground query*) |

#### Rincian Rantai Penalaran

**Inferensi 1: `akses_terputus(X)`**
FOL: ∀ x ((PerbaikanDrainase(x) ∧ KondisiJalan(x, impassable)) → AksesTerputus(x))

1. Goal cocok dengan *head* Rule 1.
2. Subgoal `perbaikan_drainase(X)` cocok dengan fakta, substitusi `{X / garis_8}`.
3. Subgoal `kondisi_jalan(garis_8, impassable)` cocok dengan fakta.
4. Kesimpulan: `akses_terputus(garis_8)`.

**Inferensi 2: `hambatan_kritis(X)`**
FOL: ∀ x ((AksesTerputus(x) ∧ RuasUtama(x)) → HambatanKritis(x))

1. Goal cocok dengan Rule 2, subgoal pertamanya `akses_terputus(X)`.
2. Rule 1 membuktikan `akses_terputus(garis_8)`.
3. `ruas_utama(garis_8)` cocok dengan fakta.
4. Kesimpulan: `hambatan_kritis(garis_8)`.

**Inferensi 3: `butuh_pengalihan_rute(X)`**
FOL: ∀ x ((HambatanKritis(x) ∧ LaluLintas(x, impassable)) → ButuhPengalihanRute(x))

1. Goal cocok dengan Rule 3, yang memanggil `hambatan_kritis(X)`.
2. Rule 2 memanggil `akses_terputus(X)`, lalu Rule 1 membuktikannya untuk `garis_8`.
3. `ruas_utama(garis_8)` benar, sehingga `hambatan_kritis(garis_8)` terbukti.
4. `lalu_lintas(garis_8, impassable)` benar.
5. Kesimpulan: `butuh_pengalihan_rute(garis_8)`.

**Inferensi 4: `prioritas_pengalihan(X, Y)`**
FOL: ∀ x ∀ y ((ButuhPengalihanRute(x) ∧ MemilikiAlternatif(x, y) ∧ RuteAlternatifLayak(y)) → PrioritasPengalihan(x, y))

1. `butuh_pengalihan_rute(X)` terbukti untuk `garis_8` (Inferensi 3).
2. `memiliki_alternatif(garis_8, Y)` menghasilkan `{Y / garis_7}`.
3. Rule 4 terpenuhi: `garis_7` berlalu lintas `fast`, berjenis `besar`, dan berkondisi `baik`.
4. Kesimpulan: `prioritas_pengalihan(garis_8, garis_7)`.

`garis_18` memiliki alternatif `garis_22`, tetapi tidak masuk hasil karena `garis_18` tidak memiliki proyek drainase. `garis_22` juga tidak lolos Rule 4 karena kondisinya `sedang`.

**Inferensi 5: `perbaikan_drainase(garis_22)`**
FOL: PerbaikanDrainase(garis22)

1. Prolog mencari fakta atau *head* rule yang cocok.
2. Satu-satunya fakta adalah `perbaikan_drainase(garis_8)`; konstanta `garis_8` dan `garis_22` tidak dapat diunifikasi.
3. Kesimpulan: `False`, artinya tidak dapat dibuktikan dari KB (*closed world assumption*).

**Catatan model:** `garis_7` hanya ruas terakhir dari jalur pengalihan. Menurut graf YAML, dari ujung `garis_8` (node 2) menuju node 4 masih harus melalui `garis_2` dan `garis_3`.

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
   - Dalam FOL, domain objek bisa sangat besar atau bahkan tak hingga (*infinite*), sehingga Tabel Kebenaran tidak mungkin mengevaluasi semua kombinasi interpretasi secara menyeluruh. Sebaliknya, Algoritma Resolusi menggunakan metode pembuktian lewat sangkalan (*proof by refutation*): formula diubah menjadi *Clausal Form*, ditambahkan negasi dari goal, lalu hanya klausa-klausa yang relevan yang digabungkan menggunakan unifikasi (MGU) hingga ditemukan kontradiksi (klausa kosong □), sehingga jauh lebih terarah dan efisien.

5. **Apa yang terjadi pada rule `prioritas(X) :- gudang(X), wajib_salur(X).` jika Prolog gagal menemukan fakta `gudang(X)`:**
   - Operator koma (`,`) pada Prolog menyatakan konjungsi (*AND*) yang dievaluasi dari kiri ke kanan. Jika subgoal pertama `gudang(X)` gagal ditemukan, evaluasi rule langsung gagal (*short-circuit*) tanpa perlu memeriksa subgoal kedua `wajib_salur(X)` untuk nilai `X` tersebut. Prolog akan melakukan *backtracking* mencari alternatif lain, dan jika tidak ada, query mengembalikan `False`.