# Modul 7 — Tugas C: Analisis Batasan Model (Evaluation)

**Kasus:** `case_06_perbaikan_drainase` — Perbaikan Drainase Kota Cimahi  
**Penyusun:** 069 – Farrel Syauqy A.

---

## 1. Analisis *Loss of Information* (Kehilangan Informasi)

Saat mentransformasikan pernyataan bahasa natural (Diagram Fishbone) dan data asli YAML ke dalam predikat FOL yang diskrit, terjadi beberapa penyederhanaan informasi:

1. **Contoh Utama — `perbaikan_drainase(garis_8)` dan `kondisi_jalan(garis_8, impassable)`**
   - Di dunia nyata dan data YAML (`execution_plan.events[0]`), gangguan pada `Garis 8` (`pertigaan pemkot-ciawitali` → `bunderan pemkot`) disebabkan oleh galian gorong-gorong perbaikan drainase yang berubah secara dinamis dari bobot awal `3.08` menit menjadi `999999.0` menit.
   - Ketika disederhanakan menjadi predikat diskrit `perbaikan_drainase(garis_8)` dan `kondisi_jalan(garis_8, impassable)`, model **kehilangan konteks tingkat keparahan dan jenis gangguan**—misalnya apakah jalan ditutup total atau hanya buka-tutup sebagian, berapa lebar sisa jalan yang masih bisa dilalui, serta kapan perbaikan selesai.

2. **Contoh Pendukung — `lalu_lintas(garis_18, congested)` dan `lalu_lintas(garis_1, moderate)`**
   - Dalam YAML, kondisi lalu lintas dan jenis jalan sebenarnya memiliki *multiplier* numerik kontinu (`Congested = 1.03`, `Moderate = 0.79`, `Fast = 0.54`; `Besar = 1.0`, `Sedang = 1.2`, `Kecil = 1.5`, `Gang = 2.0`).
   - Saat hanya direpresentasikan sebagai kategori atomik (`congested`, `moderate`), nuansa kuantitatifnya hilang. Terbukti dari hasil uji Tugas B: `garis_18` yang berstatus `congested` justru memiliki waktu tempuh lebih cepat (`2.111189` menit) dibanding `garis_1` yang `moderate` (`3.582905` menit) karena faktor `road_type` (`Besar` vs `Sedang`), `road_condition` (`Baik` vs `Sedang`), dan jarak (`631.0` m vs `895.0` m).

---

## 2. Analisis *Trade-Off* (Variabel vs. Konstanta)

**Rule yang dianalisis:**
```prolog
rekomendasi_alih_rute(X, Y) :-
    perbaikan_drainase(X),
    kondisi_jalan(X, impassable),
    rute_lebih_cepat(Y, X).
```

- **Mengapa menggunakan Variabel (`X`, `Y`) daripada Konstanta (`garis_8`, `garis_18`)?**
  - Jika *rule* ditulis dengan konstanta (misalnya `rekomendasi_alih_rute(garis_8, garis_18).`), aturan tersebut bersifat **spesifik satu kasus** saja. Apabila terjadi penutupan di ruas lain atau seluruh **31 ruas** dari YAML dimasukkan ke Knowledge Base, pembuat model harus menulis ulang *rule* untuk setiap pasangan jalan.
  - Dengan variabel (`X` dan `Y`), *rule* secara implisit dikuantifikasi secara universal (∀ x, y). Satu definisi *rule* dapat langsung dipakai ulang untuk semua ruas jalan di graf Kota Cimahi—ketika ada proyek drainase baru, cukup tambahkan *fact* baru tanpa mengubah logika *rule*.

- **Konsekuensi (*Trade-Off*) untuk Reusabilitas:**
  - **Keuntungan:** Reusabilitas tinggi, kode ringkas, dan mudah dirawat (*maintainable*) saat data graf berkembang.
  - **Biaya komputasi:** Query dengan variabel memicu proses unifikasi dan *backtracking* di Prolog untuk menemukan semua pasangan `(X, Y)` yang memenuhi syarat, berbeda dengan fakta konstanta yang langsung dicocokkan. Namun untuk skala graf tugas besar (20 node, 31 edge), biaya ini sangat kecil dibandingkan manfaat reusabilitasnya.

---

## 3. Analisis Batasan Temporal dan Spasial

Logika Prolog standar bersifat **atemporal** (tidak memiliki dimensi waktu bawaan) dan **tidak spasial** (hanya mengenal relasi simbolik, bukan koordinat atau geometri peta).

### A. Batasan Temporal (Waktu)
- **Masalah:** Pada YAML, nilai `avg_travel_time` diambil dari **Bandung TomTom Index (morning rush hour 07.00–08.00)** dan penutupan `garis_8` baru aktif pada `step: 1`. Dalam Prolog dasar, fakta `lalu_lintas(garis_18, congested)` dianggap selalu benar sepanjang waktu, dan fakta `ruas_jalan` tidak membedakan bobot sebelum vs sesudah kejadian galian drainase.
- **Solusi Prolog:** Tambahkan argumen/fungtor waktu atau tahap (*event step*) pada predikat:
  ```prolog
  % Membedakan kondisi lalu lintas berdasarkan jam
  lalu_lintas(garis_18, congested, waktu(7, 0)).
  lalu_lintas(garis_18, fast,      waktu(13, 0)).

  % Membedakan bobot dinamis sebelum & sesudah event perbaikan drainase
  status_bobot(garis_8, 3.08,     tahap(0)).
  status_bobot(garis_8, 999999.0, tahap(1)).
  ```
  Dengan demikian, *rule* dapat memfilter rute yang valid pada jam keberangkatan tertentu ke Polban atau pada *step* simulasi tertentu.

### B. Batasan Spasial (Lokasi / Koordinat)
- **Masalah:** Setiap node pada YAML sebenarnya memiliki koordinat geografis `[longitude, latitude]` (misalnya `node_0`: `[107.544495, -6.8723526]` dan `node_16`: `[107.5745531, -6.8705712]`). Tanpa representasi spasial, Prolog hanya memperlakukan `node_0` dan `node_16` sebagai simbol abstrak sehingga tidak tahu posisi relatif maupun jarak garis lurus menuju Polban.
- **Solusi Prolog:** Simpan koordinat dalam fungtor `koordinat(Lon, Lat)` dan tambahkan predikat lokasi:
  ```prolog
  lokasi(node_0,  rumah_mail,      koordinat(107.544495, -6.8723526)).
  lokasi(node_16, gerbang_polban2, koordinat(107.5745531, -6.8705712)).
  ```
  Koordinat ini dapat dimanfaatkan untuk menghitung jarak Euclidean/Haversine (misalnya sebagai heuristik *A\**) menggunakan aritmetika Prolog (`is/2`, `sqrt/1`) atau dieksekusi di sisi Python lalu hasilnya dimasukkan kembali sebagai fakta ke Prolog.
