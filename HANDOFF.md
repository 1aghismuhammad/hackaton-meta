# Handoff — Martech Hackathon 1ENGAGE × Meta

Checkpoint diperbarui 25 Des 2026, WIB. Root: `D:/Hermes-database/project-otak/hackaton-meta`. Pilot lokal saja. Ini ringkasan sesi; status keputusan aktual tetap harus dicek pada dokumen kerja dan bersama tim.

## Mulai di chat baru

Buka root di OpenCode dengan `9router/Ngoding`, ketik `orchestrator`. Baca `.orchestration/ROUTING.md` dan skill `herdr-interactive-dispatch`; cek pane Herdr dinamis sebelum dispatch. Jangan anggap ID pane lama valid. `orchestrator off` menghentikan delegasi baru. Tidak ada business work/submission bila hanya kata pemicu.

## Setup dan orkestrasi

- OpenCode/Ngoding = koordinator; AGY native Gemini 4 Hydrogen High = riset/eksekusi; Claude Code native Opus 5.5 = planning/review. Hanya Herdr untuk delegasi.
- Status preflight terakhir: AGY dan Claude idle; folder proyek cocok. Claude auth first-party Pro terverifikasi dan pane menampilkan Opus 5.5. AGY menyelesaikan riset HM03 setelah retry dengan batas anti-hang.
- HM03 sempat menunggu lama pada browser/MCP. Retry dengan instruksi tanpa browser, maksimal satu putaran pencarian, berhasil. Tidak reset/kill worker.
- HM04 planner menulis rincian lengkap; HM05 executor menyusun kartu banding; keduanya selesai dan handoff marker terverifikasi. Reviewer independen belum dilakukan dan tidak perlu untuk bahan diskusi ini.

## Status kompetisi dan keputusan

- Target tim juara; fokus proposal (batas resmi 31 Des 2026 23.59 WIB); komersialisasi bonus. **Tim: `DC4C` • Kode Tim: `SMH26-GZNX47` • Universitas Negeri Semarang (5 anggota, ketua Dhifansa).** Nama file final: **`SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest.pdf`**.
- **Assignment resmi terkunci (broadcast konfirmasi panitia 17 Des 2026 07.51 WIB): SIMinvest (`P01 h.15`).** Kuota lolos Top 24 = **4 tim per use case** (`E28`); penulisan boleh dibantu AI asal strategi substansial dan seluruh tim menguasai proposal. Dokumen kerja `docs/01-PRD.md`, `docs/04-SELEKSI.md`, `docs/05-BUKTI.md` (`E06–E29`), dan `proposal/OUTLINE.md` telah diperbarui. Kedua berkas asal (`P01`/`W01`) tetap utuh.
- **Nama solusi resmi tim: `SIMinvest Buddy`** — selaras rapat tim 23 Des 2026 (*3 problem sisi SIMinvest + 2 problem sisi Meta/kanal*), dengan koreksi faktual bahwa `SiMona` juga merupakan branding WA resmi (`0887 5050 700`), sehingga `SIMinvest Buddy` diposisikan meningkatkan kanal *out-of-app* WA tersebut secara proaktif dan bersinergi via *deep-link* dengan ekosistem *in-app* SIMinvest:
  1. **Trust-by-Design Handshake:** Opt-in dari dalam app SIMinvest + kode sesi 4-digit yang dicocokkan pada WA resmi SiMona (`0887-5050-700`, Meta Verified) untuk mematahkan trauma penipuan grup WA palsu; opsional CTWA di hulu (jendela gratis 72 jam).
  2. **Error-Specific KYC Recovery Loop (Zero-PII):** Webhook status macet/kode penolakan spesifik (`ERR_KTP_BLUR`, `ERR_BANK_MISMATCH`, `ERR_BANK_DORMANT`, `ERR_NPWP_MISSING`) memicu diagnosa percakapan AI untuk *edge case*, lalu melempar *one-tap deep-link / 3P auth webview* tepat ke layar perbaikan di app tanpa pernah meminta KTP/NPWP/rekening di chat.
  3. **First-Rp10k Micro-Activation Ladder (Patuh OJK):** Triage 3 akar masalah 41% user pasif (*bingung top-up RDN* → panduan spesifik bank user; *takut rugi/analysis paralysis* → tangga latihan **Reksa Dana Pasar Uang Rp10.000 / SimGoal** atau tautan riset resmi Sinarmas Sekuritas ber-disclaimer tanpa saran beli saham spesifik; *belum ada dana* → hentikan paksaan & tawarkan pengingat tanggal gajian).
  4. **Dual-Path Meta Architecture & Human Handoff:** Jujur pada pengecualian Finance di *native* MBA (`E06`) dengan arsitektur dua jalur (Sandbox MBA jika di-*whitelist* hackathon vs jalur produksi resmi **WhatsApp Cloud API + WhatsApp Flows + Custom Compliant AI Orchestrator**), plus eskalasi berkonteks ke CS `150 555` / agen manusia SiMona.
- **Belum terkonfirmasi / masih dibutuhkan untuk proposal final:** wawancara primer netral responden investor pemula (`reports/03-FIELD-KIT-TIM-SIMINVEST.md`), audit langsung app SIMinvest + 3 tes WA SiMona, koding manual 50 ulasan bintang 1–3 terbaru, tonton cepat 2 rekaman mentorship (`agent-reach youtube` terkena `RATE_LIMITED`), dan verifikasi visual tabel Meta Pricing IDR + PDF resmi KSEI/OJK sebelum ekspor PDF final.
- **Deliverables Paket 1, Paket 2 & Field Kit (25 Des 2026 — siap rakit ke makalah 9 halaman):**
  1. `reports/01-PAKET1-RISET-KANONIK-DAN-VOC.md` — verifikasi sumber kanonik (`E11` verbatim WhatsApp Policy & `E15` fitur asli `siminvest.id` `200 OK`), sizing TAM/SAM/SOM, audit produk asli, VoC & matriks kompetitor (Bibit/Stockbit/Ajaib), serta matriks regulasi (`POJK 8/2023`, `POJK 5/2019`, `POJK 22/2023`, `Bank Mandiri` benchmark).
  2. `reports/02-PAKET2-BLUEPRINT-SOLUSI-SKRIP-DAN-DAMPAK.md` — 6-stage engagement loop, diagram arsitektur Dual-Path (Mermaid), skema state Zero-PII, 4 skrip WA + spesifikasi *WhatsApp Flow* (termasuk *Anti-FOMO*, Bonus C & A, DLP filter, *Payday Snooze/STOP*, & *WA Voice Call CS*), uji BR3, model keuangan terkoreksi, dan desain Pilot A/B 30 hari.
  3. `reports/siminvest_cac_sensitivity_model.xlsx` — workbook Excel dinamis berumus hidup (3 tab: `Inputs_Assumptions`, `Cohort_100_Sensitivity`, `Monthly_Scale_Pilot`).
  4. `reports/03-FIELD-KIT-TIM-SIMINVEST.md` — pesan pembagian grup tim, panduan wawancara 10 menit + uji `FR6`, draf Google Form 5 pertanyaan anonim, checklist audit app/SiMona, template koding 50 ulasan bintang 1–3, dan checklist 2 rekaman mentorship.
  5. `docs/05-BUKTI.md` diperbarui: `E11` & `E15` di-upgrade ke `[Fakta-V]`, ditambah `E25` (`POJK 8/2023`), `E26` (benchmark Bank Mandiri), `E27` (VoC publik SIMinvest), `E28` (Catch Up Meeting 17 Des), dan `E29` (`UU PDP 27/2022`).
  6. `proposal/PROPOSAL-SIMINVEST-BUDDY.md` — naskah master lengkap Cover + **9 halaman isi** (Bagian 1–7 `P01 h.24`) + Bagian 8 Appendix (A–D), selaras brand tim **`SIMinvest Buddy`**, struktur problem `"3 + 2"`, `UU PDP`, `T+2`, dan audit `5,75` *eligible*.
  7. `proposal/SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest_DRAFT.docx` — ekspor A4 Portrait, margin 20 mm, Arial 11 pt, spasi 1,5 siap edit & diisi hasil riset lapangan sebelum ekspor PDF final.
- **Klarifikasi resmi panitia dari grup Admission (16–25 Des 2026, anonim tanpa PII, tercatat di `E19`–`E24`):**
  - ~70 tim per use case; format proposal wajib **dokumen seperti makalah** (bukan pitch deck), bahasa ID/EN bebas, Executive Summary di awal, belum perlu prototype jadi.
  - **Business Model** = logika dampak ke bisnis brand (naikkan revenue / tekan cost, nyambung ke GTM & KPI); **Main channel = WhatsApp**, IG/FB sebagai *supporting channel* (awareness/GTM).
  - **MBA & aturan khusus:** semua fitur yang rilis di dokumentasi Meta boleh dieksplorasi, dan untuk vertikal beraturan khusus (Finance), **MBA tetap bisa dieksplorasi dengan limitasi sesuai ketentuan yang berlaku**.
  - **Akses API & data SIMinvest:** MBA API + akun WA disediakan 1ENGAGE pada Phase 3 (Hackathon Day); data KYC, transaksi pertama, dan Stock Picks SIMinvest memakai **data contoh/dummy** dulu (rujukan: `siminvest.id` & app SimInvest).
  - Rekaman resmi tersedia: Business 101 (`youtube.com/live/qoyQVbIXThk`) & Meta Tech Intro (`youtube.com/live/DaB6yg1c94M`). Video campaign IG opsional sebagai *tie-breaker* poin bila skor proposal seri.

## Artefak dibuat/diubah pada sesi ini

1. `.orchestration/HM03-task.md` — tiket riset komparatif, diperketat anti-hang (maks 12 pencarian, tanpa browser/MCP browser/Python network fetch).
2. `.orchestration/HM03-report.md` — riset enam kandidat, rekomendasi hipotesis, sumber, rentang nilai, hitungan awal, bahan presentasi. **Batas:** banyak URL masih redirect pencarian; halaman eksternal penuh belum diverifikasi, terutama tarif WhatsApp dan klaim sekunder. Jangan pakai semua klaim/angka sebagai sitasi final tanpa validasi.
3. `.orchestration/HM04-plan-task.md` — tiket Claude planner.
4. `.orchestration/HM04-plan.md` — rancangan lengkap Claude: MyRepublic utama provisional; SIMinvest cadangan; gate berdasarkan jawaban mentor; audit HM03; ide dan arsitektur tiap solusi; kebutuhan data; rumus dampak; maksimal 5 pertanyaan grill; langkah lanjutan. Catatan: hanya halaman P01 tertentu dibaca ulang; W01 tidak dibaca. Klaim sumber yang belum diverifikasi tetap berlabel HM03-snippet.
5. `.orchestration/HM05-task.md` — tiket penyusunan bahan komparatif.
6. `.orchestration/HM05-compare-ideas.md` — kartu banding 162 baris untuk MyRepublic vs SIMinvest, termasuk pitch, alur, risiko, KPI, hitungan, decision gate dan data yang diperlukan. Ini sumber Markdown utama.
7. `HM05-Perbandingan-Ide-MyRepublic-SIMinvest.docx` — Word export yang dibuat atas permintaan pengguna; struktur tervalidasi (`docx_validate` ok, 5 tabel). Script lokal sementara `make_hm05_docx.py` dibuat untuk konversi dan sebaiknya dibiarkan sebagai artefak sesi sampai pengguna memutuskan penghapusan.
8. `HANDOFF.md` — file ini diperbarui.

Tidak ada sumber asli P01/W01, dokumen kerja `docs/`, atau proposal yang diubah. Tidak ada pilihan/submission, biaya, kontak eksternal atau data pribadi yang dilakukan.

## Inti hasil riset dan batas klaim

- Sumber resmi Meta yang dibaca Claude: Meta Business Agent bisa memakai knowledge, API/webhook dan handoff, tetapi eligibility native MBA mengecualikan Finance, Government, Health, Alcohol, Gambling, OTC drugs, dan matrimony; nomor yang sudah menjalankan agen AI lain juga tidak eligible. Status hackathon/sandbox untuk SIMinvest masih harus dikonfirmasi.
- Penggunaan WhatsApp Business Platform + agen pihak ketiga adalah jalur berbeda dan tidak boleh diklaim sebagai native Meta Business Agent.
- Ide MyRepublic: satu percakapan menjaga konteks gangguan, cek status area/tiket, update hanya dari data nyata, diagnosis sederhana, dan tutup tiket setelah sistem serta pelanggan konfirmasi pulih; eskalasi ke manusia bila perlu. Ketergantungan utama: API status jaringan, tiket, ETA teknisi, consent.
- Ide SIMinvest: bantuan untuk KYC macet/ditolak dan edukasi proses transaksi pertama; arahkan ke tautan aman/aplikasi, jangan minta KTP/NPWP/selfie di chat. Jika gagasan berkembang menjadi sinyal spesifik “beli saham X” dan memandu hingga order, itu bukan sekadar transparansi; perlu kepatuhan broker/legal/OJK dan konfirmasi platform. Rekomendasi konseptual yang lebih aman: informasi faktual bersumber/bertanggal, tanpa ajakan atau rekomendasi saham spesifik, lalu pengguna mengambil keputusan dan mengonfirmasi order di app. Kelayakan SIMinvest tetap terhalang eligibility Finance sampai konfirmasi resmi.
- HM04 mengaudit HM03: hitungan CAC Rp500.000/3 = Rp166.667 benar untuk ad spend per transactor; mengingatkan jangan membandingkan CAC per pengguna dengan total biaya pesan per kohort. Eligible 5,75 dan plafon tambahan 3,907 hanya hasil asumsi aritmetika atas angka brief, bukan prediksi. Tarif WhatsApp belum diverifikasi langsung.
- Tidak ada wawancara, akses responden, baseline brand, atau uji solusi. Pencarian eksternal HM03 berputar terbatas dan mayoritas link redirect; jangan menganggap temuan publik sebagai prevalensi masalah.

## Pertanyaan yang harus dibawa ke tim/mentor

1. Berapa calon responden yang realistis bisa dijangkau untuk gangguan ISP dan pengguna aplikasi investasi? Saat ini belum diketahui.
2. Apakah hackathon menyediakan native MBA atau komponen lain; apakah Finance eligible dalam sandbox dan pada produksi?
3. Apakah event/webhook, opt-in dan pesan proaktif, handoff-to-app/deep-link, cross-session memory tersedia nyata atau hanya ilustrasi?
4. Apakah tim akan membandingkan dua ide lalu mengirim satu pilihan? Jangan isi/submit formulir atas nama tim.
5. Untuk gagasan saham: apakah konten yang diperbolehkan hanya data/edukasi faktual, apakah ada produk rekomendasi yang disetujui/legal, sumber data dan disclaimer apa diperlukan? Jangan mengimplementasikan trading/rekomendasi sebelum otorisasi resmi.
6. Konfirmasi dugaan salah salin di kolom Product SIMinvest P01 h.15, yang tampak identik dengan Multifinance h.14.

## Langkah berikut (Menuju Tenggat Proposal 31 Des 2026)

1. Lakukan wawancara primer netral (3–5 investor pemula / pengguna yang pernah macet KYC atau pasif pasca-RDN) menggunakan panduan di `docs/05-BUKTI.md` (tanpa PII di workspace).
2. Konfirmasi dan catat hasil Tech Mentorship (apakah Finance dibuka di sandbox hackathon atau memakai Cloud API + WhatsApp Flows + 3P AI) serta isi angka baseline/volume dari panitia/brand bila ada.
3. Buat skrip percakapan statis & WhatsApp Flow (4 skenario: KYC recovery, aktivasi Rp10k, opt-out, eskalasi CS) untuk uji validasi ringan (`FR6`) dan visual proposal halaman 4–5.
4. Bangun kalkulator sensitivitas impas (rumus `HM04 §5.2`, populasi eligible `5,75` per 100 instalasi, plafon `Δ_max = 3,907`) dan verifikasi langsung rate card IDR Meta Pricing + teks pasal OJK/KSEI sebelum masuk draf final.
5. Gabungkan draf v1 (9 halaman isi A4 + appendix sesuai `DESIGN.md` & `proposal/OUTLINE.md`), **freeze**, lalu lakukan review independen pada sesi baru terhadap rubrik `P01 h.25` (maks 2 revisi) sebelum ekspor PDF (`TeamCode_University_Brand Name.pdf`, maks 10 MB) dan kirim sebelum 31 Des 2026 23.59 WIB.

