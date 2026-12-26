# Untuk menjalankan aplikasi ini:
# 1. Pastikan SWI-Prolog, pyswip, dan Streamlit terinstal.
# 2. Pastikan file 'kb/prolog_kb.pl' tersedia di repo Tubes-FOL.
# 3. Jalankan di terminal dari folder Tubes-FOL:
#       streamlit run app/app_inferensi_streamlit.py

from pathlib import Path
import streamlit as st
from pyswip import Prolog

# Resolve path KB agar bekerja baik dijalankan dari root Tubes-FOL maupun folder app/
BASE_DIR = Path(__file__).resolve().parent.parent
KB_PATH = BASE_DIR / "kb" / "prolog_kb.pl"
if not KB_PATH.exists():
    KB_PATH = Path(__file__).resolve().parent / "prolog_kb.pl"

# --- 1. SETUP DAN INISIALISASI PROLOG ---
if "prolog" not in st.session_state:
    try:
        prolog = Prolog()
        # SWI-Prolog di Windows lebih aman menerima path berformat POSIX (forward slash)
        prolog.consult(KB_PATH.as_posix())
        st.session_state.prolog = prolog
        st.session_state.kb_loaded = True
    except Exception as e:
        st.error(
            f"Gagal memuat SWI-Prolog atau file '{KB_PATH}'. "
            "Pastikan SWI-Prolog terinstal dan file KB ada."
        )
        st.error(f"Error detail: {e}")
        st.stop()

prolog = st.session_state.prolog

# --- 2. DEFINISI 5 INFERENSI / QUERY ---
inferensi_list = [
    {
        "nama": "Inferensi 1: Akses Jalan Terputus (Rule 1 — Modus Ponens + Konjungsi)",
        "query": "akses_terputus(X)",
        "deskripsi": (
            "Uji Rule 1. Ruas jalan mana yang aksesnya terputus akibat "
            "perbaikan drainase dan kondisi impassable?"
        ),
    },
    {
        "nama": "Inferensi 2: Hambatan Kritis Jalur Utama (Rule 2 — Rantai 2 Langkah)",
        "query": "hambatan_kritis(X)",
        "deskripsi": (
            "Uji Rule 2 (Hypothetical Syllogism 2 langkah). Ruas utama mana "
            "menuju Polban yang mengalami hambatan kritis?"
        ),
    },
    {
        "nama": "Inferensi 3: Kebutuhan Pengalihan Rute (Rule 3 — Rantai 3 Langkah)",
        "query": "butuh_pengalihan_rute(X)",
        "deskripsi": (
            "Uji Rantai Inferensi 3 Langkah (perbaikan_drainase -> akses_terputus "
            "-> hambatan_kritis -> butuh_pengalihan_rute). Ruas mana yang wajib dialihkan?"
        ),
    },
    {
        "nama": "Inferensi 4: Prioritas Kebijakan Pengalihan (Rule 4 & 5 — Kombinasi Rule)",
        "query": "prioritas_pengalihan(X, Y)",
        "deskripsi": (
            "Uji Kombinasi Rule 3, 4, dan 5. Ruas terhambat (X) mana yang "
            "diprioritaskan dialihkan ke ruas alternatif layak (Y)?"
        ),
    },
    {
        "nama": "Inferensi 5: Uji Fakta Negatif (Expected False)",
        "query": "perbaikan_drainase(garis_22)",
        "deskripsi": (
            "Uji fakta yang diharapkan False: Apakah garis_22 (pertigaan "
            "sariwangi-gumil -> gerbang polban 2) sedang mengalami perbaikan drainase?"
        ),
    },
]

RUAS_LEGEND = [
    {"ID Ruas": "garis_1", "Segmen Jalan (YAML)": "rumah mail -> pertigaan gang awi", "Lalu Lintas": "Moderate", "Jenis": "Sedang", "Kondisi": "Sedang"},
    {"ID Ruas": "garis_3", "Segmen Jalan (YAML)": "pertigaan gang awi -> tembusan gang awi", "Lalu Lintas": "Moderate", "Jenis": "Gang", "Kondisi": "Baik"},
    {"ID Ruas": "garis_7", "Segmen Jalan (YAML)": "tembusan gang awi -> bunderan pemkot", "Lalu Lintas": "Fast", "Jenis": "Besar", "Kondisi": "Baik"},
    {"ID Ruas": "garis_8", "Segmen Jalan (YAML)": "pertigaan pemkot-ciawitali -> bunderan pemkot", "Lalu Lintas": "Impassable", "Jenis": "Impassable", "Kondisi": "Impassable (Drainase)"},
    {"ID Ruas": "garis_18", "Segmen Jalan (YAML)": "bunderan pemkot -> pertigaan cihanjuang-nur", "Lalu Lintas": "Congested", "Jenis": "Besar", "Kondisi": "Baik"},
    {"ID Ruas": "garis_22", "Segmen Jalan (YAML)": "pertigaan sariwangi-gumil -> gerbang polban 2", "Lalu Lintas": "Fast", "Jenis": "Besar", "Kondisi": "Sedang"},
]


def run_query(query: str) -> tuple[bool, str]:
    """Menjalankan query Prolog dan memformat hasilnya."""
    cleaned = query.strip().rstrip(".")
    if not cleaned:
        return False, "Query kosong. Masukkan query Prolog terlebih dahulu."
    try:
        results = list(prolog.query(cleaned))
        if not results:
            return False, "Kesimpulan: TIDAK VALID / TIDAK DITEMUKAN (False)"

        # Memformat hasil jika ada variabel terikat (dict tidak kosong)
        bindings = []
        seen = set()
        for item in results:
            if isinstance(item, dict) and item:
                pair_str = ", ".join(f"{k} = {v}" for k, v in item.items())
                if pair_str not in seen:
                    seen.add(pair_str)
                    bindings.append(pair_str)

        if bindings:
            formatted = " | ".join(bindings)
            return True, f"Kesimpulan: VALID. Hasil: {formatted}"

        # Jika ground query tanpa variabel (results == [{}])
        return True, "Kesimpulan: VALID. Proposisi terbukti benar (True)."
    except Exception as e:
        return False, f"ERROR: Terjadi kesalahan sintaks Prolog: {e}"


# --- 3. TAMPILAN APLIKASI STREAMLIT ---
st.set_page_config(
    page_title="FOL KB — Optimasi Rute Polban (Drainase Cimahi)",
    page_icon="🤖",
    layout="wide",
)
st.title("🤖 Logic Programming GUI: Optimasi Rute Menuju Polban (Drainase Cimahi)")
st.markdown(
    f"Status KB: **File `{KB_PATH.name}`** berhasil dimuat "
    f"*(Kasus: `case_06_perbaikan_drainase` — Proyek Perbaikan Drainase Kota Cimahi)*."
)
st.markdown("---")

col_kb, col_query = st.columns([1.15, 1.85])

with col_kb:
    st.header("Knowledge Base (KB)")
    st.markdown(f"KB dimuat dari file eksternal `{KB_PATH.name}`")

    with st.expander("Referensi Konstanta Ruas Jalan (Case 06 YAML)", expanded=False):
        st.dataframe(RUAS_LEGEND, width="stretch", hide_index=True)

    st.subheader("Struktur Prolog (.pl)")
    try:
        kb_content = KB_PATH.read_text(encoding="utf-8")
        st.code(kb_content, language="prolog")
    except FileNotFoundError:
        st.warning(
            f"File {KB_PATH} tidak ditemukan. Mohon pastikan file KB ada di direktori yang benar."
        )

with col_query:
    st.header("Uji Inferensi Rantai Penalaran (FOL)")
    st.info("Pilih salah satu dari 5 Inferensi kebijakan pengalihan rute berikut:")

    for i, item in enumerate(inferensi_list):
        with st.expander(f"{item['nama']}", expanded=(i == 2)):
            st.markdown(f"**Tujuan:** {item['deskripsi']}")
            st.code(item["query"], language="prolog")

            if st.button(f"UJI INFERENSI {i + 1}", key=f"btn_{i}"):
                st.session_state[f"infer_res_{i}"] = run_query(item["query"])

            if f"infer_res_{i}" in st.session_state:
                is_valid, result_text = st.session_state[f"infer_res_{i}"]
                if is_valid:
                    st.success("Hasil Inferensi Ditemukan:")
                else:
                    st.warning("Hasil Inferensi:")
                st.markdown(f"**Query:** `{item['query']}`")
                st.markdown(f"**Hasil:** {result_text}")

    st.markdown("---")
    st.subheader("Uji Query Kustom")
    custom_query = st.text_input(
        "Masukkan Query Prolog Anda (cth: butuh_pengalihan_rute(garis_8) atau lalu_lintas(X, congested))",
        value="butuh_pengalihan_rute(garis_8)",
    )
    if st.button("JALANKAN QUERY KUSTOM"):
        st.session_state["custom_res"] = (custom_query, *run_query(custom_query))

    if "custom_res" in st.session_state:
        q_str, is_valid, res_text = st.session_state["custom_res"]
        if is_valid:
            st.success(f"**Query:** `{q_str}`  \n**Hasil Query Kustom:** {res_text}")
        else:
            st.warning(f"**Query:** `{q_str}`  \n**Hasil Query Kustom:** {res_text}")
