# Task04: Inferensi - Optimasi Rute Menuju Polban
from pyswip import Prolog

prolog = Prolog()

# --- 10 Facts ---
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
    "jarak_alternatif_rute_berbeda",
]
for f in facts:
    prolog.assertz(f)

# --- 3 Rules (Revisi) ---
prolog.assertz("kecepatan_kendaraan_menurun :- lalu_lintas_congested, kepadatan_kendaraan_berbeda, ruang_jalan_menyempit")
prolog.assertz("perlu_pengalihan_rute :- akses_jalan_tidak_dapat_dilewati, jarak_alternatif_rute_berbeda")
prolog.assertz("peningkatan_waktu_tempuh :- ruas_jalan_diperbaiki, kecepatan_kendaraan_menurun, lebar_jalan_memengaruhi_ruang_gerak")

# --- 3 Query Inferensi ---
queries = [
    ("Query 1: Apakah kecepatan kendaraan menurun?", "kecepatan_kendaraan_menurun"),
    ("Query 2: Apakah perlu dilakukan pengalihan rute?", "perlu_pengalihan_rute"),
    ("Query 3: Apakah waktu tempuh menuju Polban berpotensi meningkat?", "peningkatan_waktu_tempuh"),
]

for judul, q in queries:
    hasil = bool(list(prolog.query(q)))
    print(judul)
    print(f"  ?- {q}.")
    print(f"  Hasil: {'TRUE' if hasil else 'FALSE'}\n")

# --- Query tambahan (pembuktian negatif) ---
# Hapus satu fact lalu uji ulang Rule 1
prolog.retract("lalu_lintas_congested")
hasil = bool(list(prolog.query("kecepatan_kendaraan_menurun")))
print("Query Uji: kecepatan_kendaraan_menurun setelah fact 'lalu_lintas_congested' dihapus")
print(f"  Hasil: {'TRUE' if hasil else 'FALSE'}")
