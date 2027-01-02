% =================================================================
% FILE: prolog_kb.pl
% Knowledge Base Logika Orde Pertama (FOL) — Kompilasi EAS
% Kasus    : case_06_perbaikan_drainase.yaml
% Tema     : Analisis Inferensi Kebijakan Isu Perbaikan Drainase
%            Kota Cimahi (Optimasi Rute Perjalanan Menuju POLBAN)
% Kelompok : 069 (Farrel), 079 (Zaky), 087 (Septian), 090 (Syaqila)
% =================================================================
%
% Ringkasan Kuantitatif Knowledge Base (Standar EAS):
% - Predikat Fakta  : 7 predikat (5 di antaranya ber-aritas > 1)
% - Predikat Rules  : 8 predikat (4 di antaranya ber-aritas > 1)
% - Total Predikat  : 15 predikat unik (9 predikat ber-aritas > 1)
% - Total Facts     : 30 facts (data asli case_06_perbaikan_drainase.yaml)
% - Total Rules     : 8 rules (memuat 1 Rantai Inferensi 3 Langkah)
%
% Daftar Konstanta Ruas Jalan (dari case_06_perbaikan_drainase.yaml):
% - garis_1  : rumah mail -> pertigaan gang awi
%              (node_0 -> node_1, 895.0 m, Moderate, Sedang, Sedang, 3.58 mnt)
% - garis_3  : pertigaan gang awi -> tembusan gang awi
%              (node_1 -> node_4, 425.0 m, Moderate, Gang, Baik, 2.18 mnt)
% - garis_7  : tembusan gang awi -> bunderan pemkot
%              (node_4 -> node_5, 231.0 m, Fast, Besar, Baik, 0.41 mnt)
% - garis_8  : pertigaan pemkot-ciawitali -> bunderan pemkot
%              (node_2 -> node_5, 615.0 m, Impassable - galian drainase, 999999.0)
% - garis_18 : bunderan pemkot -> pertigaan cihanjuang-nur
%              (node_5 -> node_9, 631.0 m, Congested, Besar, Baik, 2.11 mnt)
% - garis_22 : pertigaan sariwangi-gumil -> gerbang polban 2
%              (node_11 -> node_16, 2610.0 m, Fast, Besar, Sedang, 5.95 mnt)
%
% Konvensi Penamaan:
% - Predikat & konstanta ditulis huruf kecil dengan underscore (snake_case).
% - Variabel ditulis diawali huruf kapital (X, Y, NodeTengah, Bx, By).
% - Seluruh fakta & rule dipisahkan di file .pl (tidak dicampur ke Python).

% =================================================================
% 1. DEFINISI FACTS (7 Predikat Dasar, 6 Konstanta, 30 Facts)
% =================================================================

% --- Predikat 1 (aritas 1): perbaikan_drainase/1 ---
% Menyatakan ruas jalan yang sedang mengalami proyek galian drainase.
perbaikan_drainase(garis_8).

% --- Predikat 2 (aritas 2): kondisi_jalan/2 ---
% Menyatakan kondisi fisik permukaan jalan berdasarkan field road_condition YAML.
kondisi_jalan(garis_8, impassable).
kondisi_jalan(garis_18, baik).
kondisi_jalan(garis_1, sedang).
kondisi_jalan(garis_3, baik).
kondisi_jalan(garis_7, baik).
kondisi_jalan(garis_22, sedang).

% --- Predikat 3 (aritas 2): lalu_lintas/2 ---
% Menyatakan tingkat kelancaran lalu lintas berdasarkan field traffic YAML.
lalu_lintas(garis_8, impassable).
lalu_lintas(garis_18, congested).
lalu_lintas(garis_1, moderate).
lalu_lintas(garis_3, moderate).
lalu_lintas(garis_7, fast).
lalu_lintas(garis_22, fast).

% --- Predikat 4 (aritas 2): jenis_jalan/2 ---
% Menyatakan klasifikasi lebar/kelas jalan berdasarkan field road_type YAML.
jenis_jalan(garis_8, impassable).
jenis_jalan(garis_18, besar).
jenis_jalan(garis_1, sedang).
jenis_jalan(garis_3, gang).
jenis_jalan(garis_7, besar).
jenis_jalan(garis_22, besar).

% --- Predikat 5 (aritas 1): ruas_utama/1 ---
% Menyatakan ruas yang tergolong jalur utama menuju Gerbang POLBAN 2.
ruas_utama(garis_8).
ruas_utama(garis_18).
ruas_utama(garis_22).

% --- Predikat 6 (aritas 2): memiliki_alternatif/2 ---
% Menyatakan pasangan ruas terdampak (X) dan kandidat ruas alternatif (Y).
% Garis 8 (node_2 -> node_5) dialihkan menuju Bunderan Pemkot via Garis 7 (node_4 -> node_5).
memiliki_alternatif(garis_8, garis_7).
% Garis 18 (node_5 -> node_9) memiliki ruas alternatif arah akhir melalui Garis 22.
memiliki_alternatif(garis_18, garis_22).

% --- Predikat 7 (aritas 4): ruas_jalan/4 ---
% Menyimpan struktur kuantitatif graf berbobot dari case_06_perbaikan_drainase.yaml.
% Format: ruas_jalan(EdgeId, rute(NodeAsal, NodeTujuan), jarak(Meter), bobot(Menit)).
% Bobot garis_8 sebelum galian adalah 3.08 menit; setelah event menjadi 999999.0 menit.
ruas_jalan(garis_1,  rute(node_0,  node_1),  jarak(895.0),  bobot(3.582905)).
ruas_jalan(garis_3,  rute(node_1,  node_4),  jarak(425.0),  bobot(2.181256)).
ruas_jalan(garis_7,  rute(node_4,  node_5),  jarak(231.0),  bobot(0.405197)).
ruas_jalan(garis_8,  rute(node_2,  node_5),  jarak(615.0),  bobot(999999.0)).
ruas_jalan(garis_18, rute(node_5,  node_9),  jarak(631.0),  bobot(2.111189)).
ruas_jalan(garis_22, rute(node_11, node_16), jarak(2610.0), bobot(5.951661)).

% =================================================================
% 2. DEFINISI RULES (8 Rules FOL dengan Variabel Universal)
%    Rule 1 -> Rule 2 -> Rule 3 membentuk Rantai Inferensi 3 Langkah
%    Rule 4 & Rule 5 membentuk Evaluasi Prioritas Kebijakan
%    Rule 6 - Rule 8 diintegrasikan dari Modul 7 (Relasi Graf & Bobot)
% =================================================================

% --- Rule 1 (Langkah 1 Rantai: P1 -> P2) ---
% FOL: forall X ((perbaikan_drainase(X) ^ kondisi_jalan(X, impassable)) -> akses_terputus(X))
% Jika ruas X mengalami perbaikan drainase DAN kondisi jalannya impassable,
% maka akses ruas X dinyatakan terputus.
akses_terputus(X) :-
    perbaikan_drainase(X),
    kondisi_jalan(X, impassable).

% --- Rule 2 (Langkah 2 Rantai: P2 -> P3) ---
% FOL: forall X ((akses_terputus(X) ^ ruas_utama(X)) -> hambatan_kritis(X))
% Jika akses ruas X terputus DAN X merupakan ruas utama menuju POLBAN,
% maka ruas X menimbulkan hambatan kritis.
hambatan_kritis(X) :-
    akses_terputus(X),
    ruas_utama(X).

% --- Rule 3 (Langkah 3 Rantai: P3 -> P4) ---
% FOL: forall X ((hambatan_kritis(X) ^ lalu_lintas(X, impassable)) -> butuh_pengalihan_rute(X))
% Jika ruas X mengalami hambatan kritis DAN arus lalu lintasnya impassable,
% maka ruas X wajib dilakukan pengalihan rute.
butuh_pengalihan_rute(X) :-
    hambatan_kritis(X),
    lalu_lintas(X, impassable).

% --- Rule 4 (Evaluasi Kelayakan Jalur Alternatif) ---
% FOL: forall Y ((lalu_lintas(Y, fast) ^ jenis_jalan(Y, besar) ^ kondisi_jalan(Y, baik)) -> rute_alternatif_layak(Y))
% Ruas Y layak dijadikan rute alternatif utama apabila lalu lintasnya fast,
% jenis jalannya besar, DAN kondisi fisiknya baik.
rute_alternatif_layak(Y) :-
    lalu_lintas(Y, fast),
    jenis_jalan(Y, besar),
    kondisi_jalan(Y, baik).

% --- Rule 5 (Prioritas Kebijakan Pengalihan Rute — Kombinasi Rule 3 & 4) ---
% FOL: forall X forall Y ((butuh_pengalihan_rute(X) ^ memiliki_alternatif(X, Y) ^ rute_alternatif_layak(Y)) -> prioritas_pengalihan(X, Y))
% Pengalihan dari ruas X ke Y menjadi prioritas kebijakan jika X butuh pengalihan,
% memiliki relasi alternatif ke Y, DAN Y terverifikasi layak.
prioritas_pengalihan(X, Y) :-
    butuh_pengalihan_rute(X),
    memiliki_alternatif(X, Y),
    rute_alternatif_layak(Y).

% --- Rule 6 (Relasi Keterhubungan Berurutan Antar Ruas di Graf) ---
% FOL: forall X forall Y forall N ((tujuan(X, N) ^ asal(Y, N) ^ X != Y) -> terhubung_berurutan(X, Y))
% Dua ruas X dan Y terhubung berurutan apabila node tujuan X sama dengan
% node asal Y, dengan syarat X bukan ruas yang sama dengan Y.
terhubung_berurutan(X, Y) :-
    ruas_jalan(X, rute(_, NodeTengah), _, _),
    ruas_jalan(Y, rute(NodeTengah, _), _, _),
    X \= Y.

% --- Rule 7 (Perbandingan Kuantitatif Waktu Tempuh Antar Ruas) ---
% FOL: forall X forall Y forall Bx forall By ((bobot(X, Bx) ^ bobot(Y, By) ^ X != Y ^ Bx < By) -> rute_lebih_cepat(X, Y))
% Ruas X lebih cepat daripada ruas Y apabila bobot waktu tempuh X (Bx)
% lebih kecil dibandingkan bobot waktu tempuh Y (By).
rute_lebih_cepat(X, Y) :-
    ruas_jalan(X, _, _, bobot(Bx)),
    ruas_jalan(Y, _, _, bobot(By)),
    X \= Y,
    Bx < By.

% --- Rule 8 (Rekomendasi Pengalihan Rute Berbasis Bobot Waktu Tempuh) ---
% FOL: forall X forall Y ((perbaikan_drainase(X) ^ kondisi_jalan(X, impassable) ^ rute_lebih_cepat(Y, X)) -> rekomendasi_alih_rute(X, Y))
% Jika ruas X terdampak perbaikan drainase dan berstatus impassable, maka
% seluruh ruas Y dengan bobot waktu tempuh lebih cepat direkomendasikan sebagai opsi pengalihan.
rekomendasi_alih_rute(X, Y) :-
    perbaikan_drainase(X),
    kondisi_jalan(X, impassable),
    rute_lebih_cepat(Y, X).
