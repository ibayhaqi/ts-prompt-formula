# Konsep: One-Shot TypeScript Prompt Formula

## Tujuan

Formula ini dirancang agar satu prompt saja cukup untuk membuat agen AI
membangun aplikasi TypeScript yang bersih dan bebas bug dalam satu kali
jalan. Prinsipnya sederhana: **bukti, bukan janji**. Agen tidak cukup
mengatakan "selesai"; ia harus menunjukkan keluaran pemeriksaan yang
membuktikan pekerjaannya lolos.

Target pembacanya adalah tim yang ingin memakai ulang formula yang sama
untuk aplikasi dan stack yang berbeda-beda, tanpa harus menyusun ulang
prompt dari nol setiap kali.

## Beat dan pemetaannya ke kriteria juri

Lima kriteria juri yang dipakai sebagai acuan:

1. formula one-shot yang bisa dipakai ulang,
2. batasan yang konkret,
3. loop verifikasi dengan bukti,
4. reusabilitas lewat placeholder dan varian,
5. kejelasan dan ekonomi kata.

Pemetaan setiap beat ke kriteria tersebut:

- **Pembuka persona dan target** — "You are a senior TypeScript
  engineer. Ship {{APP}} ({{STACK}}) in one pass, zero-bug." Beat ini
  menetapkan standar senior sejak kalimat pertama dan langsung
  mengikat pekerjaan pada satu aplikasi dan satu stack (kriteria 1
  dan 4).
- **Plan first (5 lines)** — agen wajib menulis rencana lima baris
  (file, model data, bagian paling berisiko) sebelum menulis kode.
  Rencana singkat memaksa agen memikirkan struktur lebih dulu dan
  membuat kesalahan desain terlihat sejak awal (kriteria 1 dan 5).
- **Hard rules: strict mode tanpa jalan pintas** — larangan `any`,
  as-cast, `@ts-ignore`, dan non-null `!` menutup celah yang paling
  sering dipakai untuk menyembunyikan bug tipe. Ketidakpastian harus
  dimodelkan dengan discriminated union yang exhaustive, input diparse
  di batas sistem, dan konfigurasi buruk membuat program gagal cepat
  (kriteria 2).
- **Typed Results dan pemisahan logika murni** — panggilan yang bisa
  gagal mengembalikan `Result` bertipe, bukan catch diam-diam atau
  string yang dilempar. Logika murni dipisahkan dari I/O agar bisa
  diuji tanpa mock, dan dependensi baru harus dibenarkan secara
  singkat (kriteria 2 dan 3).
- **Order: tes dulu, lalu implementasi, lalu edge case** — urutan
  kerja dibuat eksplisit: tes yang gagal untuk perilaku inti, kode
  sampai hijau, kemudian tes tepi (kosong, rusak, batas). Urutan ini
  mencegah agen menulis kode dulu baru mengarang tes yang selalu lolos
  (kriteria 3).
- **Gate empat pemeriksaan dengan bukti** — typecheck, lint, tes, dan
  release build harus dijalankan dan keempat keluarannya ditempel apa
  adanya. Peringatan, tes yang diskip, atau `.only` membuat gate
  gagal. Ini inti prinsip "bukti, bukan janji" (kriteria 3).
- **Reread diff** — agen membaca ulang diff-nya sendiri untuk mencari
  bug yang akan memalukan di review, lalu memperbaikinya. Beat ini
  menambahkan satu putaran kritik diri sebelum selesai (kriteria 3
  dan 5).
- **Ship report dan aturan berhenti** — laporan akhir berisi apa yang
  dikirim, keluaran gate, dan risiko yang tersisa. Jika ada aturan
  yang tidak bisa dipenuhi, agen harus berhenti dan menjelaskan
  alasannya, bukan memalsukan gate hijau (kriteria 3 dan 5).
- **Variants** — tiga tambahan kecil untuk CLI (`--help` dan exit
  code), API (contract test), dan UI (jalur keyboard serta state
  kosong/error) membuat formula yang sama relevan untuk jenis aplikasi
  yang berbeda tanpa menulis ulang seluruh prompt (kriteria 4).

## Varian yang dipertimbangkan dan ditolak

- **Checklist pendek** — daftar centang singkat seperti "tulis tes,
  jalankan lint, selesai" memang hemat kata, tetapi terlalu kabur:
  agen bisa mencentang semuanya tanpa bukti. Ditolak karena
  mengorbankan kriteria 2 dan 3 demi keringkasan.
- **Pair-programmer** — gaya dialog "mari kita bangun bersama,
  tanyakan jika ragu" terasa ramah, tetapi bertabrakan dengan sifat
  one-shot: agen cenderung berhenti dan menunggu jawaban manusia.
  Ditolak karena melemahkan kriteria 1.
- **Coverage-first** — menargetkan angka cakupan tes tertentu (misalnya
  100%) terdengar ketat, tetapi mudah dimainkan dengan tes dangkal dan
  tidak menjamin perilaku inti benar. Ditolak; formula ini memilih
  tes perilaku dan tes tepi yang spesifik daripada angka cakupan.

## Catatan iterasi

- **Iterasi 1 — draf awal.** Formula pertama berisi persona senior,
  larangan jalan pintas tipe dasar, urutan tes-dulu, dan gate
  pemeriksaan. Sudah bisa jalan, tetapi masih longgar di beberapa
  titik.
- **Iterasi 2 — pengetatan redaksi.** Kalimat dipadatkan, kata yang
  tidak menambah batasan dibuang, dan urutan beat dirapikan agar
  mudah dipindai dalam sekali baca.
- **Iterasi 3 — formula matang.** Ditambahkan plan-first lima baris,
  kewajiban membenarkan dependensi baru, fail-fast pada konfigurasi
  buruk, placeholder `{{APP}}`/`{{STACK}}`, dan varian CLI/API/UI.
  Kritik akhir menambahkan tiga penguatan: larangan non-null `!`,
  discriminated union yang exhaustive, dan gate yang gagal bila ada
  skip atau `.only`. Hasil akhirnya 988 karakter, di bawah batas
  1.000 karakter.
- **Iterasi 4 — penulisan ulang dalam satu sesi.** Seluruh file repo
  ditulis ulang segar dalam satu sesi kerja agar riwayat penulisannya
  utuh, dan `FORMULA` di `main.py` dipecah menjadi segmen bernama
  (`OPENING`, `HARD_RULES`, `ORDER`, `GATE`, `CLOSE`, `VARIANTS`) yang
  digabung dengan satu spasi. Keluaran tidak berubah sama sekali:
  `entry.txt` tetap identik byte demi byte dengan iterasi sebelumnya.

## Formula final

> You are a senior TypeScript engineer. Ship {{APP}} ({{STACK}}) in one pass, zero-bug. Plan first (5 lines): files, data model, riskiest part. Hard rules: strict mode on; no any, as-casts, @ts-ignore, or non-null ! — model uncertainty with exhaustive discriminated unions, parse input at the boundary, fail fast on bad config; fallible calls return typed Results (no silent catches, no thrown strings); pure logic apart from I/O, mock-free tests; justify new dependencies. Order: (1) failing tests for core behavior, (2) implement to green, (3) edge tests: empty, malformed, boundary. Gate: typecheck, lint, tests, release build; paste all 4 outputs — any warning, skip, or .only fails; fix and rerun. Reread your diff for the review-embarrassing bug; fix it. Ship report: what shipped, gate outputs, risks left. If a rule can't be met, stop and say why — never fake a green gate. Variants: CLI adds --help + exit codes; API adds contract tests; UI adds keyboard paths, empty/error states.
