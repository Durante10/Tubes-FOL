"""
Modul 7 - Pemodelan Logika Orde Pertama (FOL) dari Akar Masalah
Tugas A: Transformasi Predikat dan Struktur (10 Facts)
Tugas B: Rules Inferensi Relasional (3 Rules)

Kasus   : case_06_perbaikan_drainase - Perbaikan Drainase Kota Cimahi
Penyusun: 069 - Farrel Syauqy A.
"""

from pyswip import Prolog


def build_knowledge_base(prolog: Prolog) -> None:
    """Membangun Knowledge Base (10 Facts Tugas A & 3 Rules Tugas B)."""

    # =========================================================================
    # TUGAS A.1: 5 Facts Berbasis Variabel / Predikat n-ary
    # =========================================================================
    # 1. Ruas jalan terdampak galian gorong-gorong perbaikan drainase (events[0])
    prolog.assertz("perbaikan_drainase(garis_8)")

    # 2. Akses jalan tidak dapat dilewati (Garis 8: road_condition = Impassable)
    prolog.assertz("kondisi_jalan(garis_8, impassable)")

    # 3. Lalu lintas macet/congested (Garis 18: traffic = Congested)
    prolog.assertz("lalu_lintas(garis_18, congested)")

    # 4. Lalu lintas sedang/moderate (Garis 1: traffic = Moderate)
    prolog.assertz("lalu_lintas(garis_1, moderate)")

    # 5. Klasifikasi jenis jalan berbeda (Garis 3: road_type = Gang)
    prolog.assertz("jenis_jalan(garis_3, gang)")

    # =========================================================================
    # TUGAS A.2: 5 Facts dengan Struktur / Fungtor (Data Kuantitatif YAML)
    # Format: ruas_jalan(EdgeId, rute(From, To), jarak(Meter), bobot(Menit))
    # =========================================================================
    # Garis 1  : rumah mail -> pertigaan gang awi (Moderate, Sedang, Sedang)
    prolog.assertz("ruas_jalan(garis_1, rute(node_0, node_1), jarak(895.0), bobot(3.582905))")

    # Garis 3  : pertigaan gang awi -> tembusan gang awi (Moderate, Gang, Baik)
    prolog.assertz("ruas_jalan(garis_3, rute(node_1, node_4), jarak(425.0), bobot(2.181256))")

    # Garis 8  : pertigaan pemkot-ciawitali -> bunderan pemkot
    #            Bobot awal: 3.08 menit; setelah event galian drainase: 999999.0
    prolog.assertz("ruas_jalan(garis_8, rute(node_2, node_5), jarak(615.0), bobot(999999.0))")

    # Garis 18 : bunderan pemkot -> pertigaan cihanjuang-nur (Congested, Besar, Baik)
    prolog.assertz("ruas_jalan(garis_18, rute(node_5, node_9), jarak(631.0), bobot(2.111189))")

    # Garis 22 : pertigaan sariwangi-gumil -> gerbang polban 2 (Fast, Besar, Sedang)
    prolog.assertz("ruas_jalan(garis_22, rute(node_11, node_16), jarak(2610.0), bobot(5.951661))")

    # =========================================================================
    # TUGAS B: 3 Rules Inferensi Relasional (Minimal 2 Variabel Berbeda)
    # =========================================================================
    # Rule 1: Keterhubungan berurutan antar dua ruas jalan di graf
    prolog.assertz(
        "terhubung_berurutan(X, Y) :- "
        "ruas_jalan(X, rute(_, NodeTengah), _, _), "
        "ruas_jalan(Y, rute(NodeTengah, _), _, _), "
        "X \\= Y"
    )

    # Rule 2: Perbandingan bobot waktu tempuh antar dua ruas jalan
    prolog.assertz(
        "rute_lebih_cepat(X, Y) :- "
        "ruas_jalan(X, _, _, bobot(Bx)), "
        "ruas_jalan(Y, _, _, bobot(By)), "
        "X \\= Y, "
        "Bx < By"
    )

    # Rule 3: Rekomendasi pengalihan rute akibat perbaikan drainase (chaining Rule 2)
    prolog.assertz(
        "rekomendasi_alih_rute(X, Y) :- "
        "perbaikan_drainase(X), "
        "kondisi_jalan(X, impassable), "
        "rute_lebih_cepat(Y, X)"
    )


def run_queries(prolog: Prolog) -> None:
    """Menjalankan query pengujian untuk Tugas A dan Tugas B."""

    print("=== TUGAS A.1: Query Predikat n-ary ===")
    q_drainase = [d["X"] for d in prolog.query("perbaikan_drainase(X)")]
    print(f"1. Ruas dalam perbaikan drainase : {q_drainase}")

    q_lalin = [(d["X"], d["Level"]) for d in prolog.query("lalu_lintas(X, Level)")]
    print(f"2. Status lalu lintas ruas jalan : {q_lalin}")

    print("\n=== TUGAS A.2: Query Struktur / Fungtor (Variabel Anonim _) ===")
    q_ruas = [
        (d["X"], d["J"], d["B"])
        for d in prolog.query("ruas_jalan(X, _, jarak(J), bobot(B))")
    ]
    for edge, jarak, bobot in q_ruas:
        print(f"   - {edge:<8} | jarak = {jarak:>7} m | bobot = {bobot} menit")

    print("\n=== TUGAS B: Query Rules Inferensi Relasional ===")
    q_terhubung = [(d["X"], d["Y"]) for d in prolog.query("terhubung_berurutan(X, Y)")]
    print(f"1. terhubung_berurutan(X, Y)        : {q_terhubung}")

    q_cepat = [d["X"] for d in prolog.query("rute_lebih_cepat(X, garis_1)")]
    print(f"2. rute_lebih_cepat(X, garis_1)     : {q_cepat}")

    q_alih = [d["Y"] for d in prolog.query("rekomendasi_alih_rute(garis_8, Y)")]
    print(f"3. rekomendasi_alih_rute(garis_8, Y): {q_alih}")


if __name__ == "__main__":
    engine = Prolog()
    build_knowledge_base(engine)
    run_queries(engine)
