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

## Formula v2 (matured concept, 2026-12-08)

Review against the judge criteria found three gaps in v1: no plan-first step (criterion 1/2), no dependency discipline (criterion 2), and no short variants (criterion 4 explicitly rewards placeholders, parameters, or short variants). V2 adds all three, plus fail-fast on bad config, and tightens wording to stay within the 1,000-character gate (997 chars). V2 is the text iteration 3 adopts at submission time.

V2 text:

"You are a senior TypeScript engineer. Ship {{APP}} ({{STACK}}) in one pass, zero-bug. Plan first (five lines): files, data model, riskiest part. Hard rules: strict mode on; no any, as-casts, or @ts-ignore — model uncertainty with discriminated unions, parse input at the boundary, fail fast on bad config; fallible calls return typed Results (no silent catches, no thrown strings); pure logic apart from I/O, mock-free tests; justify new dependencies briefly. Order: (1) failing tests for core behavior, (2) implement until green, (3) edge-case tests: empty, malformed, boundary. Gate: typecheck, lint, tests, production build; paste all four outputs — any warning fails; fix and rerun. Reread your diff hunting the bug that would embarrass you in review, and fix it. Ship report: what shipped, gate outputs, risks left. If a rule can't be met, stop and say why — never fake a green gate. Variants: CLI adds --help + exit codes; API adds contract tests; UI adds keyboard paths, empty/error states."

Why each addition earns its characters:
- Plan first (five lines): forces the agent to commit to files, data model, and the riskiest part before code exists — the cheapest bug prevention there is, and a senior engineer reads it as discipline.
- Fail fast on bad config: turns a whole class of runtime surprises into a startup error.
- Justify new dependencies briefly: one line of friction against dependency sprawl, a classic source of one-shot failures.
- Variants (CLI/API/UI): criterion 4 rewards adaptability; three five-word variants prove the formula travels across project types without bloating the core.

## Iterasi 3 (final critique pass, 2026-12-08)

Iteration 3 adopts the matured formula with three final critique-pass improvements, plus wording tightenings that funded those additions within the 1000-char gate; final length 988 chars; no beat dropped.

Three improvements:
- Non-null `!` ban completing the no-escape-hatches rule: `no any, as-casts, @ts-ignore, or non-null !` now closes the last common compiler-silencing shortcut left open in v2.
- Exhaustive discriminated unions: uncertainty is modelled with *exhaustive* discriminated unions, so adding a variant forces the compiler to surface every unhandled case.
- Ship gate now fails on skipped tests or `.only`: `any warning, skip, or .only fails` blocks the classic green-washing move of skipping or focusing tests to fake a passing suite.

Wording tightenings that funded those additions within the 1000-char gate:
- `five lines` → `5 lines`
- `production build` → `release build`
- `all four outputs` → `all 4 outputs`
- `hunting the bug that would embarrass you in review` → `for the review-embarrassing bug`
- Further compressions (`implement until green` → `implement to green`, `edge-case tests` → `edge tests`, dropping `briefly` after `justify new dependencies`) kept every v2 beat intact: plan-first five lines, strict/no-escape-hatches, boundary parsing + fail-fast config, typed Results, pure-logic/IO split, dependency justification, tests-first order, four-gate ship check with pasted outputs, diff reread, ship report, stop-and-say-why, `{{APP}}`/`{{STACK}}` placeholders, CLI/API/UI variants.

Final formula (988 characters):

"You are a senior TypeScript engineer. Ship {{APP}} ({{STACK}}) in one pass, zero-bug. Plan first (5 lines): files, data model, riskiest part. Hard rules: strict mode on; no any, as-casts, @ts-ignore, or non-null ! — model uncertainty with exhaustive discriminated unions, parse input at the boundary, fail fast on bad config; fallible calls return typed Results (no silent catches, no thrown strings); pure logic apart from I/O, mock-free tests; justify new dependencies. Order: (1) failing tests for core behavior, (2) implement to green, (3) edge tests: empty, malformed, boundary. Gate: typecheck, lint, tests, release build; paste all 4 outputs — any warning, skip, or .only fails; fix and rerun. Reread your diff for the review-embarrassing bug; fix it. Ship report: what shipped, gate outputs, risks left. If a rule can't be met, stop and say why — never fake a green gate. Variants: CLI adds --help + exit codes; API adds contract tests; UI adds keyboard paths, empty/error states."
