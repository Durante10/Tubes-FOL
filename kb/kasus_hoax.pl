% Modul 8 Tugas A - Validitas Kebijakan Pemberantasan Hoax Pemilu

% Premis 1: setiap akun yang anonim akan sulit dilacak
sulit_dilacak(X) :- anonim(X).

% Premis 2: setiap akun yang menyebarkan hoax terbukti anonim
anonim(X) :- menyebarkan_hoax(X).

% Premis 3: setiap akun yang sulit dilacak akan sulit diberantas
sulit_diberantas(X) :- sulit_dilacak(X).

% Fakta spesifik
akun(akun1).
menyebarkan_hoax(akun1).
