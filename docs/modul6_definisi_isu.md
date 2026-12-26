# Modul 6 – Definisi Isu dan Pemodelan Logika Proposisi

## 1. Definisi Isu

### Topik
**Optimasi Rute Perjalanan Menuju POLBAN Berdasarkan Kondisi Jalan dan Perbaikan Drainase Kota Cimahi**

### Latar Belakang

Menjelang musim penghujan tahun 2026, Pemerintah Kota Cimahi melaksanakan proyek perbaikan drainase di 10 titik yang tersebar di 3 kecamatan dengan total anggaran Rp6 miliar dari APBD 2026. Pelaksanaan perbaikan di sejumlah ruas jalan tersebut dapat menimbulkan permasalahan bagi pengguna jalan, salah satunya berupa potensi meningkatnya waktu tempuh perjalanan akibat perubahan kondisi akses jalan.

Berdasarkan analisis fishbone, peningkatan waktu tempuh dipengaruhi oleh lima faktor utama, yaitu:

1. **Perbaikan Drainase**, yang dapat menyebabkan penyempitan ruang jalan hingga akses jalan tidak dapat dilewati sementara waktu.
2. **Infrastruktur Jalan**, meliputi jenis, lebar, dan kondisi fisik jalan yang memengaruhi ruang gerak kendaraan.
3. **Kondisi Lalu Lintas**, seperti kondisi lancar, sedang (*moderate*), macet (*congested*), hingga tidak dapat dilewati (*impassable*) akibat perbedaan kepadatan kendaraan.
4. **Jarak dan Kecepatan**, karena setiap ruas jalan memiliki jarak dan kecepatan kendaraan yang berbeda sehingga waktu tempuh juga bervariasi.
5. **Karakteristik Rute**, karena terdapat beberapa jalur alternatif dengan karakteristik dan jarak yang berbeda-beda.

Oleh karena itu, diperlukan analisis terhadap kondisi jalan dan jalur alternatif untuk membantu menentukan rute perjalanan menuju POLBAN yang lebih sesuai.

## 2. Sepuluh Fakta Akar Masalah

Berdasarkan analisis fishbone, diperoleh sepuluh fakta akar masalah berikut:

1. Terdapat lokasi ruas jalan yang sedang mengalami perbaikan drainase.
2. Ruang jalan menyempit akibat pengerjaan perbaikan drainase.
3. Beberapa akses jalan tidak dapat dilewati sementara waktu (*impassable*).
4. Jenis jalan yang dilalui berbeda-beda (besar, sedang, kecil, dan gang).
5. Lebar jalan memengaruhi ruang gerak kendaraan.
6. Kondisi fisik tiap ruas jalan berbeda-beda.
7. Kepadatan kendaraan di setiap ruas jalan berbeda-beda.
8. Terjadi kondisi lalu lintas macet (*congested*) pada ruas jalan terdampak.
9. Terjadi kondisi lalu lintas sedang/padat merayap (*moderate*) pada ruas jalan sekitar.
10. Terdapat beberapa alternatif jalur perjalanan dengan jarak yang berbeda-beda.

## 3. Implementasi Facts dalam Prolog

Sepuluh fakta tersebut direpresentasikan ke dalam bentuk fakta Prolog menggunakan `prolog.assertz()` melalui library `pyswip`.

| No. | Fact Prolog |
|---|---|
| 1 | `ruas_jalan_diperbaiki` |
| 2 | `ruang_jalan_menyempit` |
| 3 | `akses_jalan_tidak_dapat_dilewati` |
| 4 | `jenis_jalan_berbeda` |
| 5 | `lebar_jalan_memengaruhi_ruang_gerak` |
| 6 | `kondisi_jalan_berbeda` |
| 7 | `kepadatan_kendaraan_berbeda` |
| 8 | `lalu_lintas_congested` |
| 9 | `lalu_lintas_moderate` |
| 10 | `jarak_alternatif_rute_berbeda` |

### Contoh Implementasi Python

```python
from pyswip import Prolog

prolog = Prolog()

facts = [
    "ruas_jalan_diperbaiki",
    "ruang_jalan_menyempit",
    "akses_jalan_tidak_dapat_dilewati",
    "jenis_jalan_berbeda",
    "lebar_jalan_memengaruhi_ruang_gerak",
    "kondisi_jalan_berbeda",
    "kepadatan_kendaraan_berbeda",
    "lalu_lintas_congested",
    "lalu_lintas_moderate",
    "jarak_alternatif_rute_berbeda"
]

for fact in facts:
    prolog.assertz(fact)
```

## 4. Implementasi Rules

Tiga aturan (*rules*) dibuat untuk menunjukkan hubungan implikasi antara fakta-fakta yang telah didefinisikan.

### Rule 1 – Penurunan Kecepatan Kendaraan

Jika terjadi kondisi lalu lintas macet (*congested*), kepadatan kendaraan berbeda-beda, dan ruang jalan menyempit, maka kecepatan kendaraan menurun.

```prolog
kecepatan_kendaraan_menurun :-
    lalu_lintas_congested,
    kepadatan_kendaraan_berbeda,
    ruang_jalan_menyempit.
```

### Rule 2 – Perlunya Pengalihan Rute

Jika beberapa akses jalan tidak dapat dilewati dan terdapat beberapa alternatif jalur dengan jarak berbeda, maka pengguna jalan perlu melakukan pengalihan rute.

```prolog
perlu_pengalihan_rute :-
    akses_jalan_tidak_dapat_dilewati,
    jarak_alternatif_rute_berbeda.
```

### Rule 3 – Potensi Peningkatan Waktu Tempuh

Jika terdapat ruas jalan yang diperbaiki, kecepatan kendaraan menurun, dan lebar jalan memengaruhi ruang gerak kendaraan, maka terdapat potensi peningkatan waktu tempuh menuju POLBAN.

```prolog
peningkatan_waktu_tempuh :-
    ruas_jalan_diperbaiki,
    kecepatan_kendaraan_menurun,
    lebar_jalan_memengaruhi_ruang_gerak.
```

## 5. Hasil Inferensi

Inferensi dilakukan dengan menjalankan tiga query untuk menguji kesimpulan berdasarkan fakta dan rules yang telah dimasukkan ke dalam *Knowledge Base*.

| No. | Query | Hasil |
|---|---|---|
| 1 | `kecepatan_kendaraan_menurun` | TRUE |
| 2 | `perlu_pengalihan_rute` | TRUE |
| 3 | `peningkatan_waktu_tempuh` | TRUE |

Hasil tersebut menunjukkan bahwa ketiga kesimpulan dapat dibuktikan berdasarkan fakta dan aturan yang telah didefinisikan.

### Pengujian Tambahan

Dilakukan pengujian tambahan dengan menghapus fakta `lalu_lintas_congested`, kemudian menjalankan kembali query `kecepatan_kendaraan_menurun`. Hasilnya adalah **FALSE**.

Hal ini menunjukkan bahwa ketika salah satu fakta yang menjadi syarat Rule 1 dihilangkan, kesimpulan tersebut tidak lagi dapat dibuktikan.

## 6. Kesimpulan

Berdasarkan pemodelan logika proposisi menggunakan Prolog melalui Python, permasalahan optimasi rute perjalanan menuju POLBAN dapat direpresentasikan melalui sepuluh fakta dan tiga aturan. Hasil inferensi menunjukkan bahwa kondisi jalan yang terdampak perbaikan drainase dan kepadatan lalu lintas dapat berkaitan dengan penurunan kecepatan kendaraan, kebutuhan pengalihan rute, serta potensi peningkatan waktu tempuh. Pengujian tambahan juga memperlihatkan bahwa hasil inferensi bergantung pada ketersediaan fakta yang menjadi syarat suatu aturan.