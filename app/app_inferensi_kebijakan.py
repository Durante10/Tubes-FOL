# =================================================================
# FILE: app_inferensi_kebijakan.py
# Aplikasi GUI Streamlit — Tugas Besar EAS (FOL & PySwip)
# Topik   : Analisis Inferensi Kebijakan Isu Perbaikan Drainase Kota Cimahi
# Kasus   : case_06_perbaikan_drainase.yaml (Optimasi Rute Menuju POLBAN)
# =================================================================
#
# Cara Menjalankan:
# 1. Pastikan SWI-Prolog sudah terinstal dan terdaftar di PATH sistem.
# 2. Instal dependensi: pip install -r requirements.txt
# 3. Jalankan dari root Tubes-FOL:
#       streamlit run app/app_inferensi_kebijakan.py
#    (Atau jika file berada satu folder dengan prolog_kb.pl:)
#       streamlit run app_inferensi_kebijakan.py
#
# Arsitektur Aplikasi:
# - Seluruh Facts (30) dan Rules (8) disimpan terpisah di prolog_kb.pl.
# - Python hanya bertugas sebagai antarmuka pengguna (Streamlit) dan
#   penghubung query ke mesin inferensi SWI-Prolog melalui PySwip.
# - State mesin Prolog dan hasil uji disimpan pada st.session_state agar
#   tetap konsisten di setiap rerun Streamlit tanpa variabel global liar.

from pathlib import Path
from typing import Any
import streamlit as st
from pyswip import Prolog


# -----------------------------------------------------------------
# 1. KONFIGURASI PATH & INISIALISASI KNOWLEDGE BASE (PROLOG)
# -----------------------------------------------------------------
def resolve_kb_path() -> Path:
    """Mencari lokasi file prolog_kb.pl di struktur repo atau folder sejajar."""
    current_dir = Path(__file__).resolve().parent
    # Prioritas 1: File sejajar (cocok untuk folder submisi flat EAS).
    local_kb = current_dir / "prolog_kb.pl"
    if local_kb.exists():
        return local_kb
    # Prioritas 2: Struktur repository Tubes-FOL (kb/prolog_kb.pl).
    repo_kb = current_dir.parent / "kb" / "prolog_kb.pl"
    if repo_kb.exists():
        return repo_kb
    return local_kb


def init_prolog_engine(kb_path: Path) -> Prolog:
    """Menginisialisasi instance SWI-Prolog dan memuat file Knowledge Base."""
    engine = Prolog()
    # Format POSIX (forward slash) lebih aman untuk SWI-Prolog di Windows.
    engine.consult(kb_path.as_posix())
    return engine


# -----------------------------------------------------------------
# 2. DATA REFERENSI RINGKASAN 8 RULES & 8 QUERY WAJIB (EAS)
# -----------------------------------------------------------------
# Daftar ringkas 8 Rules yang dimuat dari prolog_kb.pl untuk ditampilkan
# secara informatif di halaman utama aplikasi sesuai spesifikasi EAS.
RULES_SUMMARY: list[dict[str, str]] = [
    {
        "Rule": "Rule 1",
        "Head": "akses_terputus(X)",
        "Kondisi (Body)": "perbaikan_drainase(X), kondisi_jalan(X, impassable)",
        "Peran": "Langkah 1 rantai (P1 → P2): akses terputus akibat galian",
    },
    {
        "Rule": "Rule 2",
        "Head": "hambatan_kritis(X)",
        "Kondisi (Body)": "akses_terputus(X), ruas_utama(X)",
        "Peran": "Langkah 2 rantai (P2 → P3): dampak pada jalur utama POLBAN",
    },
    {
        "Rule": "Rule 3",
        "Head": "butuh_pengalihan_rute(X)",
        "Kondisi (Body)": "hambatan_kritis(X), lalu_lintas(X, impassable)",
        "Peran": "Langkah 3 rantai (P3 → P4): kewajiban pengalihan rute",
    },
    {
        "Rule": "Rule 4",
        "Head": "rute_alternatif_layak(Y)",
        "Kondisi (Body)": "lalu_lintas(Y, fast), jenis_jalan(Y, besar), kondisi_jalan(Y, baik)",
        "Peran": "Filter kelayakan kualitas ruas alternatif",
    },
    {
        "Rule": "Rule 5",
        "Head": "prioritas_pengalihan(X, Y)",
        "Kondisi (Body)": "butuh_pengalihan_rute(X), memiliki_alternatif(X, Y), rute_alternatif_layak(Y)",
        "Peran": "Kombinasi Rule 3 & 4 untuk prioritas kebijakan pengalihan",
    },
    {
        "Rule": "Rule 6",
        "Head": "terhubung_berurutan(X, Y)",
        "Kondisi (Body)": "ruas_jalan(X, rute(_, N), _, _), ruas_jalan(Y, rute(N, _), _, _), X \\= Y",
        "Peran": "Relasi keterhubungan node berurutan pada graf YAML",
    },
    {
        "Rule": "Rule 7",
        "Head": "rute_lebih_cepat(X, Y)",
        "Kondisi (Body)": "ruas_jalan(X, _, _, bobot(Bx)), ruas_jalan(Y, _, _, bobot(By)), X \\= Y, Bx < By",
        "Peran": "Perbandingan kuantitatif bobot waktu tempuh antar ruas",
    },
    {
        "Rule": "Rule 8",
        "Head": "rekomendasi_alih_rute(X, Y)",
        "Kondisi (Body)": "perbaikan_drainase(X), kondisi_jalan(X, impassable), rute_lebih_cepat(Y, X)",
        "Peran": "Rekomendasi seluruh ruas lebih cepat dibanding ruas terdampak",
    },
]

# Daftar 8 Query wajib yang harus dapat diuji langsung melalui tombol GUI.
# Setiap item memuat label, ekspresi query Prolog, serta deskripsi tujuan uji.
INFERENSI_LIST: list[dict[str, str]] = [
    {
        "nama": "Query 1: Akses Jalan Terputus (Rule 1 — Modus Ponens)",
        "query": "akses_terputus(X)",
        "deskripsi": "Menguji ruas jalan yang aksesnya terputus akibat perbaikan drainase dan kondisi impassable.",
    },
    {
        "nama": "Query 2: Hambatan Kritis Jalur Utama (Rule 2 — Rantai 2 Langkah)",
        "query": "hambatan_kritis(X)",
        "deskripsi": "Menguji ruas utama menuju POLBAN yang mengalami hambatan kritis (Hypothetical Syllogism 2 langkah).",
    },
    {
        "nama": "Query 3: Kebutuhan Pengalihan Rute (Rule 3 — Rantai 3 Langkah)",
        "query": "butuh_pengalihan_rute(X)",
        "deskripsi": "Menguji rantai inferensi 3 langkah: perbaikan_drainase → akses_terputus → hambatan_kritis → butuh_pengalihan_rute.",
    },
    {
        "nama": "Query 4: Prioritas Kebijakan Pengalihan (Rule 4 & 5 — Kombinasi)",
        "query": "prioritas_pengalihan(X, Y)",
        "deskripsi": "Menguji pasangan ruas terdampak (X) dan ruas alternatif paling layak (Y) sebagai prioritas kebijakan.",
    },
    {
        "nama": "Query 5: Keterhubungan Berurutan Ruas Graf (Rule 6 — Relasi Node)",
        "query": "terhubung_berurutan(X, Y)",
        "deskripsi": "Menemukan seluruh pasangan ruas (X, Y) yang node tujuan X bersambung dengan node asal Y di graf YAML.",
    },
    {
        "nama": "Query 6: Perbandingan Waktu Tempuh (Rule 7 — Aritmetika Bobot)",
        "query": "rute_lebih_cepat(X, garis_1)",
        "deskripsi": "Mencari seluruh ruas (X) yang memiliki bobot waktu tempuh lebih cepat dari garis_1 (3.58 menit).",
    },
    {
        "nama": "Query 7: Rekomendasi Pengalihan Berbasis Bobot (Rule 8 — Chaining)",
        "query": "rekomendasi_alih_rute(garis_8, Y)",
        "deskripsi": "Mencari seluruh ruas alternatif (Y) yang lebih cepat daripada ruas terdampak perbaikan drainase garis_8.",
    },
    {
        "nama": "Query 8: Uji Fakta Negatif / Closed World Assumption (Expected TIDAK VALID)",
        "query": "perbaikan_drainase(garis_22)",
        "deskripsi": "Memverifikasi bahwa garis_22 tidak tercatat mengalami perbaikan drainase sehingga harus menghasilkan TIDAK VALID.",
    },
]

# Tabel referensi konstanta ruas jalan yang bersumber dari case_06_perbaikan_drainase.yaml.
RUAS_LEGEND: list[dict[str, Any]] = [
    {"ID Ruas": "garis_1", "Segmen Jalan (YAML)": "rumah mail → pertigaan gang awi", "Jarak (m)": 895.0, "Bobot (mnt)": 3.58, "Traffic": "Moderate", "Jenis": "Sedang", "Kondisi": "Sedang"},
    {"ID Ruas": "garis_3", "Segmen Jalan (YAML)": "pertigaan gang awi → tembusan gang awi", "Jarak (m)": 425.0, "Bobot (mnt)": 2.18, "Traffic": "Moderate", "Jenis": "Gang", "Kondisi": "Baik"},
    {"ID Ruas": "garis_7", "Segmen Jalan (YAML)": "tembusan gang awi → bunderan pemkot", "Jarak (m)": 231.0, "Bobot (mnt)": 0.41, "Traffic": "Fast", "Jenis": "Besar", "Kondisi": "Baik"},
    {"ID Ruas": "garis_8", "Segmen Jalan (YAML)": "pertigaan pemkot-ciawitali → bunderan pemkot", "Jarak (m)": 615.0, "Bobot (mnt)": 999999.0, "Traffic": "Impassable", "Jenis": "Impassable", "Kondisi": "Impassable"},
    {"ID Ruas": "garis_18", "Segmen Jalan (YAML)": "bunderan pemkot → pertigaan cihanjuang-nur", "Jarak (m)": 631.0, "Bobot (mnt)": 2.11, "Traffic": "Congested", "Jenis": "Besar", "Kondisi": "Baik"},
    {"ID Ruas": "garis_22", "Segmen Jalan (YAML)": "pertigaan sariwangi-gumil → gerbang polban 2", "Jarak (m)": 2610.0, "Bobot (mnt)": 5.95, "Traffic": "Fast", "Jenis": "Besar", "Kondisi": "Sedang"},
]


# -----------------------------------------------------------------
# 3. FUNGSI EKSEKUSI QUERY PROLOG & PEMFORMATAN OUTPUT
# -----------------------------------------------------------------
def run_prolog_query(engine: Prolog, raw_query: str) -> tuple[bool, str, str]:
    """
    Menjalankan query Prolog ke SWI-Prolog dan memformat hasilnya secara rapi.

    Mengembalikan tuple: (is_valid, status_label, detail_message).
    """
    # Bersihkan spasi berlebih dan titik di akhir agar konsisten di pyswip.
    cleaned = raw_query.strip().rstrip(".")
    if not cleaned:
        return False, "TIDAK VALID", "Query kosong. Silakan masukkan ekspresi Prolog terlebih dahulu."

    try:
        results = list(engine.query(cleaned))
        # List kosong berarti gagal dibuktikan (False / Closed World Assumption).
        if not results:
            return False, "TIDAK VALID", "Fakta/aturan tidak dapat dibuktikan dari Knowledge Base (False)."

        # Kumpulkan binding variabel unik agar tidak terjadi duplikasi tampilan.
        bindings: list[str] = []
        seen: set[str] = set()
        for item in results:
            if isinstance(item, dict) and item:
                pair_str = ", ".join(f"{k} = {v}" for k, v in item.items())
                if pair_str not in seen:
                    seen.add(pair_str)
                    bindings.append(pair_str)

        # Jika query memakai variabel bebas (mis. X, Y), tampilkan seluruh binding.
        if bindings:
            formatted = " | ".join(bindings)
            return True, "VALID", f"Binding variabel: {formatted}"

        # Jika query berupa ground query tanpa variabel (hasil: [{}]).
        return True, "VALID", "Proposisi terbukti benar (True)."
    except Exception as exc:
        # Tangkap error sintaks Prolog supaya GUI tetap aman dan informatif.
        return False, "TIDAK VALID", f"Kesalahan sintaks Prolog: {exc}"


# -----------------------------------------------------------------
# 4. KOMPONEN RENDER ANTARMUKA STREAMLIT (PEMISAHAN TANGGUNG JAWAB)
# -----------------------------------------------------------------
def render_kb_column(kb_path: Path) -> None:
    """Menampilkan informasi Knowledge Base, tabel ruas YAML, dan kode .pl."""
    st.header("Knowledge Base (KB)")
    st.markdown(f"Sumber Knowledge Base: `{kb_path.name}` (**30 Facts**, **8 Rules**, **9 Predikat aritas > 1**).")

    # Tabel referensi ruas jalan agar pengguna mudah memahami arti konstanta garis_X.
    with st.expander("Referensi Konstanta Ruas Jalan (Case 06 YAML)", expanded=False):
        st.dataframe(RUAS_LEGEND, width="stretch", hide_index=True)

    # Tampilkan isi mentah file prolog_kb.pl dengan syntax highlighting Prolog.
    st.subheader("Struktur Prolog (.pl)")
    try:
        kb_content = kb_path.read_text(encoding="utf-8")
        st.code(kb_content, language="prolog")
    except FileNotFoundError:
        st.warning(f"File `{kb_path}` tidak ditemukan.")


def render_query_column(engine: Prolog) -> None:
    """Menampilkan ringkasan 8 rules, 8 tombol uji wajib, dan input query kustom."""
    # Bagian wajib sesuai spek EAS: ringkasan 8 rules yang digunakan.
    st.header("Ringkasan 8 Rules Inferensi")
    st.dataframe(RULES_SUMMARY, width="stretch", hide_index=True)

    # Bagian wajib sesuai spek EAS: 8 tombol/bagian jelas untuk 8 query wajib.
    st.header("Modul Uji Inferensi (8 Query Wajib)")
    st.info("Klik tombol pada masing-masing skenario untuk menguji validitas argumen kebijakan:")

    for idx, item in enumerate(INFERENSI_LIST):
        # Buka otomatis Query 3 (Rantai 3 Langkah) agar langsung terlihat saat demo.
        with st.expander(item["nama"], expanded=(idx == 2)):
            st.markdown(f"**Tujuan:** {item['deskripsi']}")
            st.code(item["query"], language="prolog")

            # Simpan hasil uji di st.session_state agar tidak hilang saat rerun.
            state_key = f"eas_infer_res_{idx}"
            if st.button(f"UJI QUERY {idx + 1}", key=f"eas_btn_{idx}"):
                st.session_state[state_key] = run_prolog_query(engine, item["query"])

            if state_key in st.session_state:
                is_valid, status_label, detail = st.session_state[state_key]
                message = f"**Status:** `{status_label}`  \n**Query:** `{item['query']}`  \n**Hasil:** {detail}"
                if is_valid:
                    st.success(message)
                else:
                    st.warning(message)

    # Bagian wajib sesuai spek EAS: 1 text input untuk pengujian query kustom.
    st.markdown("---")
    st.subheader("Uji Query Kustom")
    custom_query = st.text_input(
        "Masukkan Query Prolog Anda (cth: butuh_pengalihan_rute(garis_8) atau rute_lebih_cepat(X, garis_18))",
        value="butuh_pengalihan_rute(garis_8)",
    )
    if st.button("JALANKAN QUERY KUSTOM"):
        st.session_state["eas_custom_res"] = (
            custom_query,
            *run_prolog_query(engine, custom_query),
        )

    if "eas_custom_res" in st.session_state:
        q_str, is_valid, status_label, detail = st.session_state["eas_custom_res"]
        message = f"**Status:** `{status_label}`  \n**Query:** `{q_str}`  \n**Hasil:** {detail}"
        if is_valid:
            st.success(message)
        else:
            st.warning(message)


def main() -> None:
    """Titik masuk utama aplikasi Streamlit."""
    # Pengaturan konfigurasi halaman wajib dipanggil di awal.
    st.set_page_config(
        page_title="Analisis Inferensi Kebijakan Isu Perbaikan Drainase Kota Cimahi",
        page_icon="🤖",
        layout="wide",
    )

    kb_path = resolve_kb_path()

    # Inisialisasi SWI-Prolog hanya sekali per sesi melalui st.session_state.
    if "prolog_engine" not in st.session_state:
        try:
            st.session_state["prolog_engine"] = init_prolog_engine(kb_path)
            st.session_state["kb_loaded"] = True
        except Exception as exc:
            st.error(
                f"Gagal memuat SWI-Prolog atau file `{kb_path}`. "
                "Pastikan SWI-Prolog sudah terinstal dan file KB tersedia."
            )
            st.error(f"Detail error: {exc}")
            st.stop()

    engine: Prolog = st.session_state["prolog_engine"]

    # Header utama sesuai format spek EAS: "Analisis Inferensi Kebijakan Isu [Nama Isu Anda]".
    st.title("Analisis Inferensi Kebijakan Isu Perbaikan Drainase Kota Cimahi")
    st.markdown(
        f"Status KB: **File `{kb_path.name}` berhasil dimuat** "
        "*(Kasus: `case_06_perbaikan_drainase.yaml` — Optimasi Rute Perjalanan Menuju POLBAN)*."
    )
    st.markdown("---")

    # Tata letak dua kolom: kiri untuk KB, kanan untuk ringkasan 8 rules & pengujian query.
    col_kb, col_query = st.columns([1.05, 1.95])
    with col_kb:
        render_kb_column(kb_path)
    with col_query:
        render_query_column(engine)


if __name__ == "__main__":
    main()
