# MODUL 9 – UNIFIKASI DAN RESOLUSI

**Kasus: Perbaikan Drainase**

---

# TUGAS A – ANALISIS RANTAI UNIFIKASI

## 1. Sajikan Rule

Rule yang digunakan dalam analisis rantai unifikasi diambil dari Knowledge Base pada kasus perbaikan drainase.

**Rule 4 – Menentukan Rute Alternatif Layak**

```prolog
rute_alternatif_layak(Y) :-
    lalu_lintas(Y, fast),
    jenis_jalan(Y, besar),
    kondisi_jalan(Y, baik).
```

**Rule 5 – Menentukan Prioritas Pengalihan**

```prolog
prioritas_pengalihan(X, Y) :-
    butuh_pengalihan_rute(X),
    memiliki_alternatif(X, Y),
    rute_alternatif_layak(Y).
```

## 2. Identifikasi Unifikasi

Proses unifikasi dilakukan melalui dua langkah yang saling berhubungan, yaitu pencocokan Goal dengan Head Rule dan pencocokan kondisi Body Rule dengan fakta dalam Knowledge Base.

### Langkah 1 – Unifikasi Goal

Goal yang diuji:

```prolog
?- rute_alternatif_layak(Y).
```

Goal tersebut dicocokkan dengan Head Rule 4:

```prolog
rute_alternatif_layak(Y)
```

Keduanya memiliki nama predikat dan jumlah argumen yang sama. Oleh karena itu, proses unifikasi antara Goal dan Head Rule 4 berhasil.

**MGU awal:**

θ₁ = { }

Selanjutnya, Prolog memeriksa kondisi pada Body Rule 4:

```prolog
lalu_lintas(Y, fast),
jenis_jalan(Y, besar),
kondisi_jalan(Y, baik).
```

Berdasarkan fakta dalam Knowledge Base, ditemukan fakta yang sesuai:

```prolog
lalu_lintas(garis_7, fast).
jenis_jalan(garis_7, besar).
kondisi_jalan(garis_7, baik).
```

Ketiga fakta tersebut memenuhi seluruh kondisi pada Body Rule 4. Oleh karena itu, variabel Y disubstitusikan menjadi `garis_7`.

**MGU setelah pencocokan Body:**

θ₂ = {Y/garis_7}

Hasil pengujian:

```prolog
Y = garis_7.
```

Dengan demikian, `garis_7` terbukti sebagai rute alternatif yang layak.

### Langkah 2 – Unifikasi Body

Goal yang diuji:

```prolog
?- prioritas_pengalihan(garis_8, garis_7).
```

Goal tersebut dicocokkan dengan Head Rule 5:

```prolog
prioritas_pengalihan(X, Y)
```

Prolog melakukan substitusi variabel sebagai berikut:
- X disubstitusikan menjadi `garis_8`.
- Y disubstitusikan menjadi `garis_7`.

**MGU:**

θ₃ = {X/garis_8, Y/garis_7}

Selanjutnya, Prolog memeriksa seluruh kondisi pada Body Rule 5:

```prolog
butuh_pengalihan_rute(X),
memiliki_alternatif(X, Y),
rute_alternatif_layak(Y).
```

Setelah substitusi dilakukan, kondisi yang diperiksa menjadi:

1. `butuh_pengalihan_rute(garis_8)` bernilai benar karena dapat dibuktikan melalui Rule 1, Rule 2, dan Rule 3.
2. `memiliki_alternatif(garis_8, garis_7)` bernilai benar karena terdapat fakta pada Knowledge Base.
3. `rute_alternatif_layak(garis_7)` bernilai benar karena telah dibuktikan pada Langkah 1.

Karena seluruh kondisi pada Body Rule 5 terpenuhi, Goal berhasil dibuktikan.

Hasil pengujian:

```prolog
true.
```

Dengan demikian, `garis_7` merupakan rute alternatif prioritas untuk `garis_8`.

## 3. Premis dan Konsekuensi Inferensi Rantai 2 Langkah

Inferensi dilakukan melalui dua langkah menggunakan Rule 4 dan Rule 5.

**Langkah 1 – Menentukan Rute Alternatif Layak**

Premis:
- `lalu_lintas(garis_7, fast)`
- `jenis_jalan(garis_7, besar)`
- `kondisi_jalan(garis_7, baik)`

Konsekuensi:

```prolog
rute_alternatif_layak(garis_7).
```

**Langkah 2 – Menentukan Prioritas Pengalihan**

Premis:
- `butuh_pengalihan_rute(garis_8)`
- `memiliki_alternatif(garis_8, garis_7)`
- `rute_alternatif_layak(garis_7)`

Konsekuensi:

```prolog
prioritas_pengalihan(garis_8, garis_7).
```

Berdasarkan kedua langkah tersebut, dapat disimpulkan bahwa `garis_7` merupakan rute alternatif yang layak dan menjadi prioritas pengalihan bagi `garis_8`.

## 4. Hasil Implementasi

Implementasi dilakukan menggunakan SWI-Prolog melalui Visual Studio Code dengan menjalankan file `modul9_tugas_a.pl`.

Hasil pengujian menunjukkan bahwa:

1. Query `rute_alternatif_layak(Y)` menghasilkan `Y = garis_7`.
2. Query `butuh_pengalihan_rute(garis_8)` menghasilkan `true`.
3. Query `memiliki_alternatif(garis_8, garis_7)` menghasilkan `true`.
4. Query `prioritas_pengalihan(garis_8, garis_7)` menghasilkan `true`.

Hasil tersebut membuktikan bahwa Rule 4 dan Rule 5 dapat menghasilkan kesimpulan sesuai dengan fakta dan aturan pada Knowledge Base.

**Screenshot hasil implementasi:**

[Masukkan screenshot hasil pengujian SWI-Prolog di sini.]

## 5. Lesson Learnt

Melalui tugas ini, saya memahami bagaimana proses unifikasi bekerja dalam Prolog untuk membuktikan suatu kesimpulan melalui beberapa rule yang saling berhubungan. Pada kasus perbaikan drainase, proses dimulai dengan menentukan `garis_7` sebagai rute alternatif yang layak berdasarkan kondisi jalan, jenis jalan, dan lalu lintasnya. Selanjutnya, hasil tersebut digunakan untuk membuktikan bahwa `garis_7` menjadi prioritas pengalihan dari `garis_8`. Saya juga memahami bahwa MGU digunakan untuk menunjukkan substitusi variabel yang membuat Goal dapat dicocokkan dengan Head Rule. Dari implementasi menggunakan SWI-Prolog, saya dapat melihat secara langsung bahwa fakta dan rule bekerja bersama untuk menghasilkan sebuah kesimpulan.

---

# TUGAS B – PEMBUKTIAN RESOLUSI

## 1. Konversi ke Clausal Form (CNF)

Clausal Form merupakan bentuk logika yang digunakan sebagai dasar dalam proses resolusi. Konversi dilakukan dengan mengubah setiap rule Prolog menjadi bentuk klausa menggunakan operator OR (∨) dan negasi (¬).

Bentuk implikasi:

P → Q

dapat diubah menjadi:

¬P ∨ Q

Berdasarkan Knowledge Base pada kasus perbaikan drainase, diperoleh konversi Rule 1 sampai Rule 5 sebagai berikut.

**Rule 1 – Akses Terputus**

```text
¬perbaikan_drainase(X)
∨ ¬kondisi_jalan(X, impassable)
∨ akses_terputus(X)
```

**Rule 2 – Hambatan Kritis**

```text
¬akses_terputus(X)
∨ ¬ruas_utama(X)
∨ hambatan_kritis(X)
```

**Rule 3 – Kebutuhan Pengalihan Rute**

```text
¬hambatan_kritis(X)
∨ ¬lalu_lintas(X, impassable)
∨ butuh_pengalihan_rute(X)
```

**Rule 4 – Rute Alternatif Layak**

```text
¬lalu_lintas(Y, fast)
∨ ¬jenis_jalan(Y, besar)
∨ ¬kondisi_jalan(Y, baik)
∨ rute_alternatif_layak(Y)
```

**Rule 5 – Prioritas Pengalihan**

```text
¬butuh_pengalihan_rute(X)
∨ ¬memiliki_alternatif(X, Y)
∨ ¬rute_alternatif_layak(Y)
∨ prioritas_pengalihan(X, Y)
```

## 2. Fakta yang Digunakan

Fakta-fakta yang relevan dari Knowledge Base adalah:

```prolog
perbaikan_drainase(garis_8).
kondisi_jalan(garis_8, impassable).
ruas_utama(garis_8).
lalu_lintas(garis_8, impassable).
memiliki_alternatif(garis_8, garis_7).
lalu_lintas(garis_7, fast).
jenis_jalan(garis_7, besar).
kondisi_jalan(garis_7, baik).
```

## 3. Pembuktian Resolusi

Pembuktian resolusi dilakukan untuk membuktikan bahwa:

```prolog
prioritas_pengalihan(garis_8, garis_7).
```

Metode yang digunakan adalah refutasi, yaitu dengan menambahkan negasi dari Goal ke dalam daftar clause, kemudian melakukan resolusi hingga menghasilkan kotak kosong (□).

### Langkah A – Menambahkan Negasi dari Goal

Goal yang ingin dibuktikan:

```text
prioritas_pengalihan(garis_8, garis_7)
```

Negasi dari Goal:

```text
¬prioritas_pengalihan(garis_8, garis_7)
```

Daftar clause yang digunakan:

| Kode | Clausal Form |
|---|---|
| C1 | ¬perbaikan_drainase(X) ∨ ¬kondisi_jalan(X, impassable) ∨ akses_terputus(X) |
| C2 | ¬akses_terputus(X) ∨ ¬ruas_utama(X) ∨ hambatan_kritis(X) |
| C3 | ¬hambatan_kritis(X) ∨ ¬lalu_lintas(X, impassable) ∨ butuh_pengalihan_rute(X) |
| C4 | ¬lalu_lintas(Y, fast) ∨ ¬jenis_jalan(Y, besar) ∨ ¬kondisi_jalan(Y, baik) ∨ rute_alternatif_layak(Y) |
| C5 | ¬butuh_pengalihan_rute(X) ∨ ¬memiliki_alternatif(X, Y) ∨ ¬rute_alternatif_layak(Y) ∨ prioritas_pengalihan(X, Y) |
| C6 | perbaikan_drainase(garis_8) |
| C7 | kondisi_jalan(garis_8, impassable) |
| C8 | ruas_utama(garis_8) |
| C9 | lalu_lintas(garis_8, impassable) |
| C10 | memiliki_alternatif(garis_8, garis_7) |
| C11 | lalu_lintas(garis_7, fast) |
| C12 | jenis_jalan(garis_7, besar) |
| C13 | kondisi_jalan(garis_7, baik) |
| C14 | ¬prioritas_pengalihan(garis_8, garis_7) |

### Langkah B – Proses Resolusi hingga Menghasilkan Kotak Kosong

Resolusi dilakukan dengan mencari dua clause yang memiliki literal berlawanan, kemudian menggabungkannya dengan menghilangkan literal yang cocok.

**1. Resolusi C5 dan C14**

Kedua clause memiliki literal yang saling berlawanan, yaitu `prioritas_pengalihan(garis_8, garis_7)` dan negasinya.

Hasil:

```text
C15:
¬butuh_pengalihan_rute(garis_8)
∨ ¬memiliki_alternatif(garis_8, garis_7)
∨ ¬rute_alternatif_layak(garis_7)
```

**2. Resolusi C15 dan C10**

Literal `memiliki_alternatif(garis_8, garis_7)` dihilangkan karena terdapat pada C10 dan C15 dalam bentuk yang berlawanan.

Hasil:

```text
C16:
¬butuh_pengalihan_rute(garis_8)
∨ ¬rute_alternatif_layak(garis_7)
```

**3. Resolusi C16 dan C4**

Dilakukan substitusi Y = `garis_7`, kemudian literal `rute_alternatif_layak(garis_7)` dihilangkan.

Hasil:

```text
C17:
¬butuh_pengalihan_rute(garis_8)
∨ ¬lalu_lintas(garis_7, fast)
∨ ¬jenis_jalan(garis_7, besar)
∨ ¬kondisi_jalan(garis_7, baik)
```

**4. Resolusi C17 dan C11**

Literal `lalu_lintas(garis_7, fast)` dihilangkan.

Hasil:

```text
C18:
¬butuh_pengalihan_rute(garis_8)
∨ ¬jenis_jalan(garis_7, besar)
∨ ¬kondisi_jalan(garis_7, baik)
```

**5. Resolusi C18 dan C12**

Literal `jenis_jalan(garis_7, besar)` dihilangkan.

Hasil:

```text
C19:
¬butuh_pengalihan_rute(garis_8)
∨ ¬kondisi_jalan(garis_7, baik)
```

**6. Resolusi C19 dan C13**

Literal `kondisi_jalan(garis_7, baik)` dihilangkan.

Hasil:

```text
C20:
¬butuh_pengalihan_rute(garis_8)
```

**7. Resolusi C20 dan C3**

Dilakukan substitusi X = `garis_8`, kemudian literal `butuh_pengalihan_rute(garis_8)` dihilangkan.

Hasil:

```text
C21:
¬hambatan_kritis(garis_8)
∨ ¬lalu_lintas(garis_8, impassable)
```

**8. Resolusi C21 dan C9**

Literal `lalu_lintas(garis_8, impassable)` dihilangkan.

Hasil:

```text
C22:
¬hambatan_kritis(garis_8)
```

**9. Resolusi C22 dan C2**

Dilakukan substitusi X = `garis_8`, kemudian literal `hambatan_kritis(garis_8)` dihilangkan.

Hasil:

```text
C23:
¬akses_terputus(garis_8)
∨ ¬ruas_utama(garis_8)
```

**10. Resolusi C23 dan C8**

Literal `ruas_utama(garis_8)` dihilangkan.

Hasil:

```text
C24:
¬akses_terputus(garis_8)
```

**11. Resolusi C24 dan C1**

Dilakukan substitusi X = `garis_8`, kemudian literal `akses_terputus(garis_8)` dihilangkan.

Hasil:

```text
C25:
¬perbaikan_drainase(garis_8)
∨ ¬kondisi_jalan(garis_8, impassable)
```

**12. Resolusi C25 dan C6**

Literal `perbaikan_drainase(garis_8)` dihilangkan.

Hasil:

```text
C26:
¬kondisi_jalan(garis_8, impassable)
```

**13. Resolusi C26 dan C7**

Literal `kondisi_jalan(garis_8, impassable)` dan negasinya dihilangkan.

Hasil akhir:

```text
□
```

Kotak kosong (□) menunjukkan bahwa telah ditemukan kontradiksi antara negasi Goal dengan fakta dan rules yang terdapat dalam Knowledge Base.

## 4. Kesimpulan Pembuktian Resolusi

Berdasarkan proses resolusi, negasi dari Goal menghasilkan kotak kosong (□). Hal ini menunjukkan bahwa asumsi negasi Goal bertentangan dengan fakta dan rules dalam Knowledge Base.

Dengan demikian, Goal awal terbukti benar, yaitu `prioritas_pengalihan(garis_8, garis_7)`. Artinya, `garis_7` merupakan rute alternatif yang layak dan menjadi prioritas pengalihan bagi `garis_8`.
