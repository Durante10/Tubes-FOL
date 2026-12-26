% =================================================================
% FILE: prolog_kb.pl
% Knowledge Base Logika Orde Pertama (FOL) — Modul 8 Tugas B
% Kasus    : case_06_perbaikan_drainase.yaml
% Tema     : Optimasi Rute Perjalanan Menuju Polban Berdasarkan
%            Kondisi Jalan dan Perbaikan Drainase Kota Cimahi
% =================================================================
%
% Konstanta Ruas Jalan (Sinkron dengan Modul 7 & case_06 YAML):
% - garis_1  : rumah mail -> pertigaan gang awi (895 m, Moderate, Sedang, Sedang)
% - garis_3  : pertigaan gang awi -> tembusan gang awi (425 m, Moderate, Gang, Baik)
% - garis_7  : tembusan gang awi -> bunderan pemkot (231 m, Fast, Besar, Baik)
% - garis_8  : pertigaan pemkot-ciawitali -> bunderan pemkot (615 m, Impassable - galian drainase)
% - garis_18 : bunderan pemkot -> pertigaan cihanjuang-nur (631 m, Congested, Besar, Baik)
% - garis_22 : pertigaan sariwangi-gumil -> gerbang polban 2 (2610 m, Fast, Besar, Sedang)

% -----------------------------------------------------------------
% 1. DEFINISI FACTS (6 Predikat Dasar, 6 Konstanta, 24 Facts)
% -----------------------------------------------------------------

% Predikat 1: Ruas jalan yang sedang mengalami perbaikan drainase
perbaikan_drainase(garis_8).

% Predikat 2: Kondisi fisik ruas jalan (road_condition di YAML)
kondisi_jalan(garis_8, impassable).
kondisi_jalan(garis_18, baik).
kondisi_jalan(garis_1, sedang).
kondisi_jalan(garis_3, baik).
kondisi_jalan(garis_7, baik).
kondisi_jalan(garis_22, sedang).

% Predikat 3: Kondisi lalu lintas ruas jalan (traffic di YAML)
lalu_lintas(garis_8, impassable).
lalu_lintas(garis_18, congested).
lalu_lintas(garis_1, moderate).
lalu_lintas(garis_3, moderate).
lalu_lintas(garis_7, fast).
lalu_lintas(garis_22, fast).

% Predikat 4: Klasifikasi jenis jalan (road_type di YAML)
jenis_jalan(garis_8, impassable).
jenis_jalan(garis_18, besar).
jenis_jalan(garis_1, sedang).
jenis_jalan(garis_3, gang).
jenis_jalan(garis_7, besar).
jenis_jalan(garis_22, besar).

% Predikat 5: Ruas jalur utama menuju Polban
ruas_utama(garis_8).
ruas_utama(garis_18).
ruas_utama(garis_22).

% Predikat 6: Relasi pengalihan ke ruas alternatif di graf YAML
% Garis 8 (node 2 -> node 5: bunderan pemkot) dialihkan lewat Garis 7 (node 4 -> node 5)
memiliki_alternatif(garis_8, garis_7).
% Garis 18 (node 5 -> node 9) memiliki alternatif arah akhir melalui Garis 22
memiliki_alternatif(garis_18, garis_22).

% -----------------------------------------------------------------
% 2. DEFINISI RULES (5 Rules FOL, masing-masing >= 2 predikat body)
%    Rule 1 -> Rule 2 -> Rule 3 membentuk Rantai Inferensi 3 Langkah
% -----------------------------------------------------------------

% Rule 1 (Langkah 1: P1 -> P2):
% Jika ruas X mengalami perbaikan drainase DAN kondisi jalannya impassable,
% maka akses ruas X terputus.
akses_terputus(X) :-
    perbaikan_drainase(X),
    kondisi_jalan(X, impassable).

% Rule 2 (Langkah 2: P2 -> P3):
% Jika akses ruas X terputus DAN X merupakan ruas utama menuju Polban,
% maka ruas X mengalami hambatan kritis.
hambatan_kritis(X) :-
    akses_terputus(X),
    ruas_utama(X).

% Rule 3 (Langkah 3: P3 -> P4):
% Jika ruas X mengalami hambatan kritis DAN lalu lintasnya impassable,
% maka ruas X wajib dilakukan pengalihan rute.
butuh_pengalihan_rute(X) :-
    hambatan_kritis(X),
    lalu_lintas(X, impassable).

% Rule 4 (Evaluasi Kelayakan Jalur Alternatif):
% Ruas Y layak menjadi rute alternatif cepat jika lalu lintasnya fast,
% jenis jalannya besar, DAN kondisi jalannya baik.
rute_alternatif_layak(Y) :-
    lalu_lintas(Y, fast),
    jenis_jalan(Y, besar),
    kondisi_jalan(Y, baik).

% Rule 5 (Prioritas Kebijakan Pengalihan Rute — Kombinasi Rule 3 & Rule 4):
% Pengalihan dari ruas X ke Y menjadi prioritas kebijakan jika X butuh
% pengalihan rute, X memiliki alternatif Y, DAN Y merupakan rute alternatif layak.
prioritas_pengalihan(X, Y) :-
    butuh_pengalihan_rute(X),
    memiliki_alternatif(X, Y),
    rute_alternatif_layak(Y).
