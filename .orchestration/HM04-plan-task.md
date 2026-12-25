# HM04 — Planner: ide awal & kebutuhan data

## Peran
Planner Claude Opus 5.5. Analisis untuk bahan diskusi, bukan keputusan final tim.

## Input wajib
- `.orchestration/HM03-report.md` (researcher report; cek batas dan sumbernya)
- `docs/01-PRD.md`, `docs/02-ARCHITECTURE.md`, `docs/04-SELEKSI.md`, `docs/05-BUKTI.md`, `docs/06-RENCANA-PROPOSAL.md`, `proposal/OUTLINE.md`, `DESIGN.md`, `docs/00-analisis-referensi.md`.
- P01 asli jika bisa dibaca. Tandai bila tidak.

## Tujuan
Buat rancangan ide berbasis bukti dari HM03 untuk bahan diskusi. Bandingkan sekurangnya MyRepublic, SIMinvest, dan ESTABIZ sebagai alternatif; jangan menelan klaim atau angka HM03 mentah-mentah. Verifikasi konsistensi aritmetika yang bisa dicek dari P01/dokumen lokal. Bedakan brief, fakta sumber, inferensi, asumsi, klaim belum terverifikasi. Jangan cari web lebih dari perlu; tidak ada browser/MCP hang.

## Keluaran
Simpan `.orchestration/HM04-plan.md`. Wajib ada:
1. Rekomendasi provisional: satu ide utama + satu backup, alasan, bantahan terkuat, dan bukti yang membalik rekomendasi.
2. Untuk tiap ide: segmen, masalah, pemicu, intervensi MBA yang spesifik, hasil terverifikasi, fallback manusia, alternatif non-AI, KPI/denominator/periode, dependensi dan batas integrasi/platform.
3. Satu concept brief / elevator pitch 60 detik untuk dipresentasikan sebagai hipotesis, bukan fakta wawancara.
4. Data yang kurang dan pertanyaan spesifik untuk (a) tim/anggota, (b) mentor/panitia, (c) brand/data owner, (d) responden; urutkan mana yang menentukan keputusan dan mana yang bisa menunggu.
5. Rencana hitung dampak: formula, definisi low/base/high, variabel + sumber yang diperlukan. Hitung hanya yang didukung data; audit contoh CAC dan messaging cost di HM03, tunjukkan denominator dan caveat. Jangan klaim laba tanpa margin.
6. Maks 5 pertanyaan grill untuk Aghis sekarang, hanya pertanyaan yang jawabannya benar-benar akan mengubah framing/analisis. Beri rekomendasi jawaban tiap pertanyaan (skill grill-me), lalu berhenti menunggu jawaban—jangan mengirim pertanyaan ke pemilik proyek sendiri.
7. Rencana kerja berikut setelah jawaban Aghis, dengan handoff yang jelas untuk executor dan reviewer.

## Batas
Jangan memilih/submit form, hubungi siapa pun, keluarkan biaya, coding, mengubah sumber/berkas kerja. Jangan menganggap estimasi akses responden benar sebelum Aghis mengonfirmasi. Jangan gunakan percakapan Claude lama sebagai reviewer independen; ini tugas planner.

## Completion
Tulis report ke path absolut `D:/Hermes-database/project-otak/hackaton-meta/.orchestration/HM04-plan.md`, cantumkan sumber lokal/URL dan limitasi. Print marker `HM04 PLAN DONE`, stopped writing lalu idle dan handoff ke coordinator sesuai protokol. Satu penulis untuk report ini.
