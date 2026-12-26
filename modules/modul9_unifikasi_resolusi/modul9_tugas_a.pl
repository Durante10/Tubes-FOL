
% ==========================================
% MODUL 9 - TUGAS A
% ANALISIS RANTAI UNIFIKASI
% Kasus: Perbaikan Drainase
% ==========================================

% Memanggil Knowledge Base utama
:- consult('../../kb/prolog_kb.pl').


% ==========================================
% 1. IMPLEMENTASI UNIFIKASI RULE 4
% ==========================================

% Goal:
% ?- rute_alternatif_layak(Y).

% Rule 4 akan mencocokkan variabel Y
% dengan fakta-fakta pada Knowledge Base.

% MGU:
% {Y/garis_7}

% Hasil yang diharapkan:
% Y = garis_7.


% ==========================================
% 2. IMPLEMENTASI UNIFIKASI RULE 5
% ==========================================

% Goal:
% ?- prioritas_pengalihan(garis_8, garis_7).

% Rule 5 akan mencocokkan:
% X = garis_8
% Y = garis_7

% MGU:
% {X/garis_8, Y/garis_7}

% Hasil yang diharapkan:
% true.


% ==========================================
% 3. PENGUJIAN RANTAI INFERENSI
% ==========================================

% Pengujian 1: Memeriksa rute alternatif yang layak.
% ?- rute_alternatif_layak(Y).

% Pengujian 2: Memeriksa kebutuhan pengalihan rute.
% ?- butuh_pengalihan_rute(garis_8).

% Pengujian 3: Memeriksa hubungan jalur alternatif.
% ?- memiliki_alternatif(garis_8, garis_7).

% Pengujian 4: Membuktikan prioritas pengalihan.
% ?- prioritas_pengalihan(garis_8, garis_7).
