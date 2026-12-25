# Arsitektur informasi dan data (`SIMinvest Buddy`)

## Sekarang: fase proposal (25 Des 2026)

Database kerja = register Markdown `docs/05-BUKTI.md` (`E01`–`E29`), lembar keputusan `docs/04-SELEKSI.md`, dan workbook dinamis `reports/siminvest_cac_sensitivity_model.xlsx`. Tidak ada server. Satu editor menyatukan masukan lima anggota Tim `DC4C` per versi.

Alur penelusuran: **Sumber → klaim terverifikasi / asumsi (`05-BUKTI.md`) → masalah `"3 + 2"` → solusi `SIMinvest Buddy` → model dampak (`5,75` *eligible*, `CAC'`) → naskah 9 halaman (`proposal/`) → audit independen.** Formulir, rekaman, kontak, akun media sosial, dan identitas responden dilarang masuk workspace (`BR2`, `UU PDP`). Catat hanya ringkasan anonim, persetujuan, ukuran sampel, dan batas bias.

**Rumus KPI & Dampak SIMinvest (teraudit):**
- Populasi *eligible* per 100 instalasi (`Rp500.000`): `(9 − 7) + (0,25 × 7) + (5 − 3)` = **`5,75` orang** (`E10`).
- Plafon aritmetika maksimum: `Δ_max = 2×(5/7)×(3/5) + 1,75×(3/5) + 2` = **`3,9071` transaksi tambahan**.
- CAC efektif: `CAC' = (Rp500.000 + C_int) ÷ (3 + Δ)`. Layak secara biaya akuisisi bila `C_int ÷ Δ < Rp166.667`.
- Titik impas volume bulanan: `C_fixed ÷ ((Δ × Rp166.667) − (5,75 × C_var)) × 100`.
- Laba bersih/ROI belum boleh diklaim sebelum brand memberi komisi bersih 90 hari, tingkat kanibalisasi, dan volume instalasi aktual.

## Arsitektur konseptual `SIMinvest Buddy` (*Dual-Path*)

1. **Jalur A — Phase 3 Hackathon Day (MVP Sandbox, 28–29 Jan 2027):**  
   `IG/FB CTWA / Dummy App SIMinvest` → **API MBA & akun WA uji dari 1ENGAGE (`E23`)** → *Middleware Guardrail Engine* (DLP Regex anti-PII + OJK/Anti-FOMO Prompt + State DB) → *Dummy Webhook KYC/RDN & Live KPI Dashboard*.
2. **Jalur B — Produksi Resmi Finance RI (Legal Meta & OJK):**  
   `IG/FB CTWA / App SIMinvest` → **WhatsApp Business Cloud API + WhatsApp Flows** (legal untuk vertikal Finance, `E12`, mengingat *native* MBA mengecualikan Finance, `E06`) → *Custom Compliant AI Orchestrator* (RAG terkunci pada `SimInvest Lab`, SOP KYC, & `Morning Call` resmi bertanggal *compliance-gated*) → *Deep-Link* aman ke modul e-KYC Dukcapil (`POJK 8/2023`) & **top-up RDN atas nama nasabah sendiri (bukan *payment gateway* di chat)** → eskalasi *1-Tap WA Voice Call CS* bebas pulsa (`E24`).

**Prinsip keamanan wajib:** MBA menjelaskan, menyaring, dan mengarahkan; backend memvalidasi izin dan hasil. Jangan menyatakan aksi sukses tanpa konfirmasi sistem. Tandai seluruh data simulasi secara eksplisit.

## Spesifikasi MVP Phase 3 (usulan — belum coding sekarang)

Mock statis: JSON sintetis. Demo lokal satu proses: SQLite (bila perlu status persisten) + API ringan (Python/Node.js). Entitas minimal **Zero-PII**:
- `journey(journey_id, wa_hash, session_code_hash, stage, last_error_code, preferred_bank, ab_arm, opt_in_status, payday_reminder_date, fail_count, updated_at)`
- `event(event_id, journey_id, kind, dedupe_key UNIQUE, at)`
- `action(action_id, journey_id, type, status, external_ref, created_at)`

Dilarang menyimpan NIK, NPWP, nama KTP, nomor rekening/RDN utuh, foto KTP/selfie, atau teks mentah sensitif. Uji *event* ganda (`dedupe_key`), `STOP` (*opt-out*), blokir DLP, *timeout*, dan eskalasi *human handoff* sebelum demo Phase 3.
