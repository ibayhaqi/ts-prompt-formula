# Konsep: Formula Prompt One-Shot TypeScript

## Tujuan

Satu formula prompt yang dapat dipakai ulang: developer menyerahkannya ke agen
coding AI untuk mengirim aplikasi TypeScript yang bersih dan tanpa bug dalam
satu kali jalan ("one shot"), lengkap dengan bukti bahwa semuanya benar-benar
hijau — bukan sekadar klaim.

## Setiap beat dan alasannya (dipetakan ke kriteria juri)

Juri menilai formula secara berpasangan pada lima hal: (1) kualitas formula
yang dapat dipakai ulang, (2) batasan rekayasa yang konkret, (3) loop
verifikasi dengan bukti sebelum disebut terkirim, (4) reusabilitas lewat
placeholder/parameter/varian, (5) kejelasan dan ekonomi kata.

1. **Peran senior engineer + placeholder `{{APP}}` dan `{{STACK}}`** —
   Menetapkan standar kerja sejak kalimat pertama dan membuat formula dapat
   dipakai ulang untuk aplikasi dan stack apa pun tanpa menulis ulang.
   (Kriteria 1 dan 4.)
2. **Strict mode, nol `any`, nol as-cast, nol `@ts-ignore`** — Menutup semua
   jalan pintas yang biasanya dipakai agen untuk "membuat compiler diam".
   Ketidakpastian dimodelkan dengan discriminated union, dan input eksternal
   diparsing di boundary — jadi tipe di dalam program selalu dapat dipercaya.
   (Kriteria 2.)
3. **Setiap panggilan yang bisa gagal mengembalikan `Result` bertipe** —
   Error handling eksplisit: tidak ada catch diam-diam, tidak ada string yang
   dilempar. Kegagalan menjadi bagian dari tipe, bukan kejutan runtime.
   (Kriteria 2.)
4. **Logika murni terpisah dari I/O** — Membuat inti program dapat diuji
   tanpa mock, sehingga tes benar-benar menguji perilaku, bukan plumbing.
   (Kriteria 2.)
5. **Urutan bangun: tes gagal dulu → implementasi → tes edge-case** —
   Tests-first memaksa agen memahami perilaku sebelum menulis kode, dan
   edge-case (kosong, rusak, batas) menutup kelas bug yang paling sering
   lolos. (Kriteria 2 dan 3.)
6. **Ship gate empat gerbang dengan output ditempel** — Typecheck, lint,
   tes, dan production build harus bersih; warning dihitung gagal. Agen
   wajib menempel output aslinya, jadi "sudah hijau" harus dibuktikan, bukan
   dinyatakan. (Kriteria 3 — ini inti loop verifikasinya.)
7. **Pass baca-ulang diff** — Agen meninjau diff-nya sendiri mencari bug yang
   memalukan di review, lalu memperbaikinya. Ini menangkap kesalahan yang
   tidak tertangkap gate otomatis. (Kriteria 3.)
8. **Ship report** — Laporan akhir: apa yang dibangun, empat output gate, dan
   risiko yang tidak bisa dihilangkan. Membuat hasil kerja dapat diaudit.
   (Kriteria 3 dan 5.)
9. **Aturan berhenti-dan-jelaskan** — Jika batasan tidak bisa dipenuhi, agen
   berhenti dan menyebut alasannya persis; dilarang memalsukan gate hijau.
   Ini menjaga kejujuran seluruh loop. (Kriteria 1 dan 3.)

## Varian kandidat yang dipertimbangkan

- **Varian "checklist pendek"** — Daftar bullet singkat tanpa peran dan
  tanpa ship report. Ditolak: ekonomis, tetapi kehilangan loop verifikasi
  dan bukti yang menjadi pembeda utama.
- **Varian "pair-programmer"** — Agen diminta bertanya sebelum menulis kode.
  Ditolak: bertentangan dengan tujuan one-shot; formula harus selesai dalam
  satu pass.
- **Varian "coverage-first"** — Menuntut angka cakupan tes tertentu.
  Ditolak: angka cakupan mudah dimainkan (tes dangkal) dan tidak menjamin
  perilaku benar; urutan tests-first + edge-case lebih kuat.
- **Varian terpilih** — Peran + batasan keras + urutan bangun + gate berbukti
  + self-review + ship report + aturan berhenti. Setiap kalimat membawa satu
  mekanisme; tidak ada hiasan.

## Catatan iterasi

- Iterasi 1: draf awal (985 karakter) dengan seluruh beat di atas.
- Iterasi 2: pengetatan kata (964 karakter) — pembuka dipadatkan menjadi
  perintah langsung ("Ship … in one pass, zero bugs"), "Non-negotiables"
  menjadi "Hard rules", gate kini eksplisit "fix and rerun", dan laporan
  akhir meminta "every risk you could not remove". Tidak ada beat yang
  dibuang; formula lebih tajam dibaca sekali jalan (kriteria 5).
