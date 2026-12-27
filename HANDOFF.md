# Handoff — Martech Hackathon 1ENGAGE × Meta (`SIMinvest Buddy`)

Checkpoint diperbarui **27 Des 2026, WIB** (**4 hari tersisa** menuju batas resmi **31 Des 2026, 23.59 WIB**). Root: `D:/Hermes-database/project-otak/hackaton-meta`. Branch git lokal: **`main`** (sinkron dengan `origin/main` di commit **`20398d0`**; arsip file pra-seleksi & `HM02`–`HM05` tersimpan di initial commit **`8bc3c39`**).

## Identitas resmi & status kompetisi

- **Tim:** **`DC4C`** (5 anggota, ketua **Dhifansa**) • **Kode Tim:** **`SMH26-GZNX47`** • **Institusi:** **Universitas Negeri Semarang**.
- **Assignment resmi:** **`SIMinvest`** (`P01 h.15`, PT Sinarmas Sekuritas — broadcast panitia 17 Des 2026 07.51 WIB).
- **Target & tenggat:** Lolos **Top 24** (**kuota 4 tim per use case** dari ~70 tim di SIMinvest, `E19`, `E28`). Batas resmi proposal: **31 Des 2026, 23.59 WIB** (target internal kirim: **30 Des**).
- **Nama file ekspor PDF final:** **`SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest.pdf`** (A4 Portrait, **8–10 halaman isi** di luar Cover & Appendix, Arial ≥10 pt, spasi 1,5, ≤10 MB, format **dokumen seperti makalah**, bukan *pitch deck*, `E20`).
- **Nama solusi tim:** **`SIMinvest Buddy`** — upgrade kanal *out-of-app* WA resmi **SiMona (`0887 5050 700`)** dari reaktif menjadi *concierge* proaktif (*Trust Handshake `#4829`*, *KYC Rescue Zero-PII Deep-Link*, *First-Rp10k Flow* + Bonus C `SimGoal`/Bonus A `Morning Call` + *Anti-FOMO Guardrail*, eskalasi *1-Tap WA Voice Call CS* bebas pulsa) yang bersinergi dengan ekosistem *in-app* SIMinvest & **5 pagar kepatuhan** (`E11`, `E06/E12/E22`, `E25`, `E17`, `E29`).

## Status PRD `v0.2` (`docs/01-PRD.md`)

- **FR1 (Seleksi):** Selesai — SIMinvest terkunci (`docs/04-SELEKSI.md`).
- **FR2 (Riset):** Riset kanonik & VoC selesai (`reports/01-PAKET1...`); menunggu riset primer lapangan tim (`reports/03-FIELD-KIT...`).
- **FR3 (Solusi):** Selesai — blueprint, *Dual-Path*, 4 skrip WA, & uji BR3 (`reports/02-PAKET2...`).
- **FR4 (Dampak):** Selesai — `5,75` *eligible*, `Δ_max = 3,9071`, `CAC'`, & workbook Excel berumus hidup (`reports/siminvest_cac_sensitivity_model.xlsx`).
- **FR5 (Proposal):** **Draft v0.5 siap** di `proposal/` (`.md` & `.docx` A4 9 halaman isi + Appendix). Menunggu data lapangan, *freeze v1*, & review independen.
- **FR6 (Uji statis):** Siap uji di wawancara `R01–R05`.
- **FR7 (Prototype):** Ditunda ke Phase 3 Hackathon Day (28–29 Jan 2027, API MBA 1ENGAGE, `E23`). **Tidak ada coding sekarang.**

## Peta file aktif workspace (bersih per 25 Des 2026)

- **Sumber asli (jangan diubah):** `Screenshot 2026-12-14 151520.pdf` (`P01`), `Ringkasan_ Martech Hackathon (1ENGAGE × Meta).docx` (`W01`).
- **Aturan & orkestrasi:** `AGENTS.md`, `DESIGN.md`, `opencode.json`, `.orchestration/ROUTING.md`, `.gitignore`.
- **Dokumen kerja (`docs/`):** `00-analisis-referensi.md`, `01-PRD.md` (`v0.2`), `02-ARCHITECTURE.md`, `03-TOOLING-PLUGIN-MCP.md`, `04-SELEKSI.md`, `05-BUKTI.md` (`E01`–`E29`), `06-RENCANA-PROPOSAL.md` (sprint 25–31 Des).
- **Paket riset, blueprint & kalkulasi (`reports/`):** `01-PAKET1-RISET-KANONIK-DAN-VOC.md`, `02-PAKET2-BLUEPRINT-SOLUSI-SKRIP-DAN-DAMPAK.md`, `03-FIELD-KIT-TIM-SIMINVEST.md`, `siminvest_cac_sensitivity_model.xlsx`, `04-SETOR-ORANG2-AI-TEKNOLOGI-ARSITEKTUR.md` (+ `.docx` & diagram `orang2-arsitektur-dual-path.png`).
- **Naskah proposal (`proposal/`):** `OUTLINE.md`, `PROPOSAL-SIMINVEST-BUDDY.md`, `SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest_DRAFT.docx`.

*(File tidak relevan/usang seperti `Review Artikel.docx`, `HM05-*.docx`, `make_hm05_docx.py`, `research_notes/` kosong, dan log tiket `.orchestration/HM02`–`HM05` sudah dibersihkan dari working tree; semuanya tetap bisa dipulihkan dari git commit `8bc3c39` bila perlu).*

## 5 tugas tersisa sebelum ekspor PDF (31 Des 2026, 23.59 WIB)

*(Pembagian peran resmi **`Orang 1–5` ↔ struktur `P01 h.24` (Bab 1–7 + 8 Appendix)** sudah disinkronkan di `proposal/OUTLINE.md`, `docs/06-RENCANA-PROPOSAL.md`, `proposal/PROPOSAL-SIMINVEST-BUDDY.md`, `reports/03-FIELD-KIT-TIM-SIMINVEST.md`, dan `docs/03-TOOLING-PLUGIN-MCP.md`.)*

1. Eksekusi `reports/03-FIELD-KIT-TIM-SIMINVEST.md` sesuai PIC: **Orang 3** (wawancara anonim `R01–R05`, Google Form 5 soal, audit app SIMinvest, koding 50 ulasan bintang 1–3) & **Orang 4** (tes live 3 prompt WA SiMona `0887 5050 700` + benchmark kompetitor).
2. **Orang 5**: tonton cepat 15 menit 2 rekaman mentorship panitia (`E24`: `youtube.com/live/qoyQVbIXThk` & `youtube.com/live/DaB6yg1c94M` — ekstraksi otomatis sebelumnya terkena `RATE_LIMITED`) dan cek visual *rate card* IDR Meta Pricing (`E13`) + PDF resmi KSEI/OJK (`E16–E17, E25, E29`).
3. **Orang 1 & Editor**: gabungkan temuan lapangan ke slot `[SLOT DATA LAPANGAN]` / `[SLOT KUTIPAN ANONIM]` & lengkapi nama lengkap 5 anggota (`Orang 1–5`) di Cover `proposal/SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest_DRAFT.docx`, cek jumlah halaman render aktual (**tepat 8–10 halaman isi**, target 9), lalu **freeze `v1`** (target 28 Des).
4. Lakukan review independen terhadap rubrik `P01 h.25` (maks. 2 revisi).
5. Ekspor PDF final **`SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest.pdf`** (≤10 MB, 0 PII), pastikan seluruh 5 anggota memahami isi untuk *Live Q&A* (`E28`), kirim ke portal, dan simpan tanda terima.

## Cara lanjut di sesi baru

Baca `HANDOFF.md` dan `docs/01-PRD.md`, lalu masukkan data lapangan Tim DC4C (`R01–R05`, audit app/tes WA SiMona, 50 ulasan bintang 1–3, mini-survei, & catatan 2 rekaman mentorship) beserta nama lengkap 5 anggota ke `[SLOT DATA LAPANGAN]` di `proposal/PROPOSAL-SIMINVEST-BUDDY.md` (plus *regenerate* `.docx` A4). Setelah itu, *freeze `v1`* dan jalankan review independen memakai rubrik `P01 h.25` sebelum ekspor PDF final.
