# HM05 — Siapkan dua kartu ide komparatif

## Peran
Executor / sintesis untuk bahan diskusi tim. Gunakan planner plan HM04 dan research HM03. Ini bukan keputusan atau submission.

## Tujuan
Buat versi mudah dipresentasikan dari dua kandidat: MyRepublic (hipotesis utama) dan SIMinvest (cadangan/pembanding). Pengguna menegaskan belum punya gambaran atau akses responden, tetapi ingin memilih satu ide final setelah membandingkan dua ide ini. Jangan tanya ulang; nyatakan akses responden belum diketahui.

## Input
- `.orchestration/HM03-report.md`
- `.orchestration/HM04-plan.md`
- `docs/01-PRD.md`, `docs/02-ARCHITECTURE.md`, `docs/04-SELEKSI.md`, `docs/05-BUKTI.md`, `docs/06-RENCANA-PROPOSAL.md`, `proposal/OUTLINE.md`, `docs/00-analisis-referensi.md`, P01.

## Keluaran
Tulis laporan bahasa Indonesia yang langsung bisa dipakai Aghis untuk membandingkan dan memaparkan dua ide, di `.orchestration/HM05-compare-ideas.md`.
Wajib berisi:
1. Pitch 45–60 detik per ide dengan bahasa jelas.
2. Use case, segmen (jangan klaim persona yang belum divalidasi), pemicu, langkah MBA, output terverifikasi, human handoff, alternatif non-AI.
3. Perbandingan adil: bukti brief vs eksternal vs asumsi; keunggulan, kelemahan, risiko utama, bukti yang membatalkan masing-masing.
4. KPI dengan denominator, periode, baseline yang diketahui/tidak diketahui, dan guardrail.
5. Hitungan SIMinvest dari angka P01, cek satuan dan batas plafon; jangan salah banding CAC per-user dengan biaya pesan per kohort. MyRepublic hanya rumus dan input perlu karena tak ada baseline.
6. Decision gate: pertanyaan mentor yang menentukan kelayakan Finance/API; kalau unresolved, nyatakan rekomendasi provisional MyRepublic, SIMinvest hanya jika platform & data lolos. Jangan menetapkan keputusan tim.
7. Daftar data paling berguna dari anggota (akses calon responden untuk dua segmen; label belum diketahui), mentor, brand, responden—urutkan.
8. Penjelasan singkat apa yang perlu kita minta dari Claude setelah ide dipilih (planner review -> freeze -> reviewer independen sesi baru). Jangan dispatch reviewer atau worker lain.

## Batas
- Jangan cari web tambahan, jangan pakai browser.
- Klaim eksternal HM03 belum diverifikasi penuh: labeli HM03-snippet dan beri caveat, jangan perkuat jadi fakta pasti.
- Jangan edit dokumen sumber/kerja lainnya, jangan simpan PII, jangan kontak pihak luar.
- Bahasa lugas, siap untuk rapat.

## Selesai
Report fisik tersimpan; print `HM05 DONE`, stopped writing lalu idle; handoff ke coordinator. Hanya satu revisi bila diperlukan.