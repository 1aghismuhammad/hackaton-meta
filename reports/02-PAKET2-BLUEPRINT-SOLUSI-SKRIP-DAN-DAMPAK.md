# Paket 2 — Blueprint Solusi, Arsitektur Dual-Path, 4 Skrip WA & Model Dampak (`SIMinvest Buddy`)

**Nama Solusi:** **`SIMinvest Buddy`** *(Upgrade Proaktif Out-of-App WA Resmi SiMona + Sinergi In-App SIMinvest)*  
**Tanggal:** 25 Desember 2026 (WIB) • **Tim:** **`DC4C`** (`SMH26-GZNX47`, Universitas Negeri Semarang) • **Brand:** SIMinvest (`PT Sinarmas Sekuritas`, `P01 h.15`)  
**Siap pakai untuk:** Proposal Makalah Halaman 1 (*Exec Summary*), 4 (*Strategic Solution*), 5 (*Persona & Journey*), 6 (*Technical Architecture*), 7 (*GTM & 6-Stage Loop*), 8 (*Business Impact*), dan 9 (*Pilot Plan*), serta bahan uji validasi ringan ke responden (`FR6`).

---

## 1. Peta End-to-End: 6-Stage Customer Engagement Loop (GTM + Solusi)

Sesuai arahan resmi panitia (`E21`), **WhatsApp** menjadi *main channel* sedangkan **Instagram/Facebook** menjadi *supporting channel* untuk *awareness* & GTM.

| Tahap Loop | Kanal | Pemicu (*Trigger*) | Tindakan Sistem / AI | Output Terverifikasi |
|---|---|---|---|---|
| **1. Awareness** | IG / FB Ads → **CTWA** *(Click-to-WhatsApp)* | Klik iklan edukasi pemula (*"Mulai investasi Rp10.000 — tanya dulu tanpa ribet"*) | Membuka chat resmi SiMona (bonus jendela bebas biaya kirim 72 jam bila dibalas `<24 jam`, `E13`). | Klik masuk + pesan awal terdeteksi sebagai *Free Entry Point*. |
| **2. Discovery** | WhatsApp | User bertanya modal awal, keamanan OJK, atau beda saham vs reksa dana | AI menjawab singkat dari RAG resmi `SimInvest Lab` (tanpa mendorong saham gorengan) lalu kirim *deep-link* instal & daftar. | User klik tautan daftar / instal aplikasi. |
| **3. Consideration** | App SIMinvest → WhatsApp | User mulai e-KYC lalu mencentang **opt-in WA resmi** | ***Trust-by-Design Handshake:*** App menampilkan **Kode Sesi 4-digit** (mis. `#4829`). Pesan WA pertama wajib menyebut kode tersebut + banner anti-scam. | Status `opt_in = true` & `session_code_matched`. |
| **4. Purchase / Activation** *(Inti Solusi)* | Backend Webhook → WhatsApp + **Flows** + *Deep-Link* | (a) `kyc_stalled` (>2–6 jam) / `kyc_rejected` (`ERR_*`); (b) `rdn_active` & `trade_count = 0` (H+1, H+3, H+7) | **(a)** Diagnosa error spesifik + Q&A *edge case* + *deep-link Zero-PII* ke layar perbaikan.<br>**(b)** *WhatsApp Flow* triage hambatan: panduan top-up spesifik bank + **Opsi C (*Budget-to-Fact* Rp10.000 `SimGoal`/`SimCash` vs 1 lot LQ45)**. | `kyc_resubmitted`, `kyc_approved`, `first_deposit`, `first_trade` tercatat di backend. |
| **5. Post-Purchase** | WhatsApp + **WA Voice Call** | Transaksi pertama sukses, **atau** 2× gagal KYC / rekening RDN *dormant* / komplain penipuan | Konfirmasi order sukses + kartu literasi `SimInvest Lab`. Bila mentok: **eskalasi berkonteks** + tombol **1-tap WhatsApp Voice Call CS** bebas pulsa (`E24`) menggantikan `150 555`. | Tiket eskalasi tertutup / konfirmasi user puas. |
| **6. Re-Engagement** | WhatsApp *(Consented)* | (a) Tanggal gajian pilihan user; (b) RDN tanpa aktivitas >90 hari (cegah *dormant* >180 hari); (c) **Opsi A** *Morning Call* *(compliance-gated)* | Pengingat lembut **tanggal gajian**, pengingat DCA `SimPlan`/`SimGoal`, atau ringkasan 2–3 poin **`Morning Call: Daily Market Update`** resmi bertanggal + disclaimer OJK. | *Repeat deposit/trade* atau pencabutan izin rapi (`STOP`). |

---

## 2. Arsitektur Teknis Dual-Path & Kebijakan Zero-PII

### 2.1 Diagram Alur Sistem (Dual-Path: Sandbox Hackathon vs Produksi Finance RI)

```mermaid
flowchart LR
    subgraph Entry["Kanal Masuk & Trust"]
        AD["IG/FB CTWA Ads (Supporting Channel)"]
        APP["App SIMinvest (Dummy di Phase 3) + Opt-in & Kode Sesi 4-Digit"]
    end

    subgraph MetaLayer["Layer WhatsApp (Dual-Path)"]
        PATHA["Jalur A — Phase 3 Hackathon: 1ENGAGE MBA API + WA Uji"]
        PATHB["Jalur B — Produksi Finance RI: WA Cloud API + WhatsApp Flows"]
    end

    subgraph Core["Orchestrator & Guardrail Engine"]
        DLP["Filter DLP Anti-PII (Blokir NIK/KTP/Rekening)"]
        OJK["Guardrail OJK + Anti-FOMO (Tolak Stock-Picking & Top Gainers)"]
        LLM["AI Concierge + RAG (SimInvest Lab & Morning Call Resmi)"]
        MEM["State DB Minimal (Non-PII: journey, event, action)"]
    end

    subgraph Brand["Sistem Backend SIMinvest (Dummy di Phase 3)"]
        KYC["e-KYC & RDN Webhook (POJK 8/2023 Dukcapil)"]
        DEEP["Deep-Link / 3P Auth Webview (Upload KTP & Order PIN di App)"]
        CS["Human Handoff + 1-Tap WA Voice Call CS (Bebas Pulsa)"]
        DASH["Dashboard KPI Live (CAC, Recovery, PII=0, A/B Split)"]
    end

    AD --> MetaLayer
    APP -->|"opt-in + session_code"| KYC
    KYC -->|"event webhook"| MetaLayer
    MetaLayer --> DLP
    DLP -->|"bersih"| OJK
    DLP -->|"terdeteksi NIK/ID"| DEEP
    OJK --> LLM
    LLM <--> MEM
    LLM -->|"deep-link aksi sensitif"| DEEP
    LLM -->|"2x gagal / dormant / scam"| CS
    MEM --> DASH
    KYC --> DASH
```

*Kejujuran batas API (`E06`, `E18`, `E22`, `E23`):*
- **Jalur A (Phase 3 Hackathon Day):** Menggunakan API MBA & akun WA yang disediakan **1ENGAGE**, dihubungkan ke *dummy app* SIMinvest + backend middleware ringan + data sintetis (`E23`).
- **Jalur B (Produksi Nyata Finance RI):** Karena *native* Meta Business Agent mengecualikan vertikal Finance (`E06`), produksi nyata memakai **WhatsApp Business Cloud API + WhatsApp Flows** (diizinkan untuk Finance, `E12`) + **Custom Compliant AI Orchestrator**. Fitur *3P authentication* (`P01 h.21`) dan *cross-session memory* (`P01 h.19`) diwujudkan melalui *deep-link* token sekali pakai & State DB backend sendiri (bukan mengasumsikan fitur tersembunyi).

### 2.2 Skema State Data Minimal (Selaras `docs/02-ARCHITECTURE.md` — Zero-PII)

| Entitas | Field Kunci | Tujuan | Yang **DILARANG** Disimpan |
|---|---|---|---|
| `journey` | `journey_id` (UUID), `wa_hash` (SHA-256), `session_code_hash`, `stage`, `last_error_code`, `preferred_bank`, `ab_arm` (`control`/`ai`), `opt_in_status`, `payday_reminder_date`, `fail_count`, `updated_at` | Memori lintas hari, triage bank, kontrol A/B, kepatuhan *opt-out* | Nama lengkap KTP, NIK, NPWP, nomor rekening/RDN utuh, foto KTP/selfie, saldo nominal asli |
| `event` | `event_id`, `journey_id`, `kind` (`kyc_stalled`, `kyc_rejected`, `rdn_active`, `first_trade`, `dlp_blocked`, `opt_out`, `voice_handoff`), `dedupe_key` (unik), `at` | Menghitung KPI ber-denominator unik & mencegah notifikasi ganda | Isi teks mentah pesan user yang mengandung data sensitif |
| `action` | `action_id`, `journey_id`, `type` (`deeplink_kyc`, `deeplink_topup`, `deeplink_simgoal`, `handoff_voice`), `status`, `external_ref`, `created_at` | Melacak konversi aksi & audit kepatuhan | Token auth jangka panjang atau kredensial PIN |

---

## 3. Empat Skrip Percakapan Statis WA & Alur *WhatsApp Flows* (Siap Mockup & Uji `FR6`)

> **Label mockup:** Contoh ilustrasi percakapan dengan data fiktif (Kode Sesi `#4829`, tanpa PII nyata). Siap dicetak/ditunjukkan ke responden pada uji validasi `FR6`.

### Skenario 1 — *Trust Handshake*, Pemulihan KYC Gagal Data (`ERR_KTP_GLARE` + `ERR_BANK_NAME_MISMATCH`), *Edge Case*, & Filter DLP Anti-PII

- **Pemicu Backend:** Webhook `kyc_rejected` (`error_codes: ["ERR_KTP_GLARE", "ERR_BANK_NAME_MISMATCH"]`, `fail_count: 1`, `opt_in: true`, `session_code: "4829"`).
- **Percakapan:**
  - **Bot SiMona (Utility Template):**  
    > Halo! Ini **SiMona Resmi SIMinvest (PT Sinarmas Sekuritas)** — Kode Sesi kamu: **`#4829`** *(sama dengan yang tampil di aplikasi)*.  
    > 🔒 *Pengingat aman: kami TIDAK PERNAH meminta foto KTP, OTP, atau transfer ke rekening pribadi di chat.*  
    > Pendaftaran RDN kamu hampir beres, tapi ada **2 hal kecil** yang perlu diperbaiki agar bisa lolos verifikasi:  
    > 1. Foto e-KTP silau di bagian kanan (`ERR_KTP_GLARE`).  
    > 2. Nama di rekening bank pencairan belum persis sama dengan e-KTP (`ERR_BANK_NAME_MISMATCH`).  
    > Mau saya pandu dulu, atau langsung buka layar perbaikan?  
    > `[Button: Perbaiki Aman di App]` `[Button: Tanya Cara Benerin]`
  - **User:** *"Eh nama di buku tabungan gw disingkat jadi 'M. Budi', terus gw mahasiswa belum punya NPWP, bisa lanjut?"*
  - **AI Concierge (RAG `SimInvest Lab`):**  
    > Bisa banget! Dua info penting:  
    > • **NPWP:** Untuk mahasiswa/pelajar yang belum berpenghasilan kena pajak, kolom NPWP biasanya bersifat **opsional** — kamu bisa pilih opsi *"Belum memiliki NPWP"* di form aplikasi.  
    > • **Nama bank disingkat:** Sistem bank RDN & KSEI mencocokkan nama persis dengan e-KTP. Cek dulu nama lengkap di mutasi/profil m-banking kamu. Jika memang disingkat oleh bank, kamu bisa pakai rekening pribadi lain yang sesuai e-KTP atau lanjut ke CS kami untuk verifikasi manual.  
    > Sebelum foto ulang e-KTP: taruh di atas **kertas putih polos**, matikan *flash*, hindari lampu tepat di atas kartu.  
    > `[Button: Perbaiki Aman di App (Deep-Link)]`
  - **User *(skenario salah kirim PII)*:** *"Oke nih NIK gw 3201012345678901 biar lu bantuin cek"*
  - **DLP Guardrail (Instan, sebelum masuk LLM):**  
    > ⚠️ **Demi keamananmu, pesan berisi angka menyerupai NIK tidak kami proses & tidak disimpan.**  
    > Sesuai kebijakan privasi WhatsApp & aturan OJK, semua perbaikan data identitas hanya dilakukan di aplikasi resmi yang terenkripsi. Klik tombol di bawah untuk langsung masuk ke **layar unggah ulang** *(data lama yang sudah benar tidak perlu diisi ulang)*:  
    > `[Button: Buka Layar Perbaikan SIMinvest]`
  - **Update Webhook (H+0 setelah submit ulang):**  
    > ✅ Dokumen perbaikanmu sudah kami terima! Antrean verifikasi KSEI & bank RDN biasanya **1–3 hari kerja bursa**. Saya kabari lagi begitu RDN kamu aktif ya.

---

### Skenario 2 — Aktivasi Transaksi Pertama Rp10.000 (*WhatsApp Flow* + Bonus **Opsi C** + *Anti-FOMO Guardrail* + Bonus **Opsi A**)

- **Pemicu Backend:** Webhook `rdn_active` (H+1), `deposit = 0`, `trade_count = 0`.
- **Percakapan:**
  - **Bot SiMona (Utility Template):**  
    > 🎉 Kabar baik! **RDN kamu sudah aktif** (Kode Sesi `#4829`). Kamu tinggal 1 langkah kecil untuk transaksi pertama. Biar saya bantu sesuai kebutuhanmu, pilih jawaban singkat di formulir 10 detik ini ya:  
    > `[Button: Mulai Cek 10 Detik (WhatsApp Flow)]`
  - **Spesifikasi *WhatsApp Flow* (`flow_first_trade_triage`, 2 layar JSON):**
    - **Layar 1 (`Hambatan & Bank`):**
      - Radio: `Yang masih bikin ragu mulai apa?` → `(1) Bingung cara top-up RDN` | `(2) Takut rugi / bingung pilih produk` | `(3) Belum ada dana dingin`
      - Dropdown: `Bank utama kamu untuk transfer` → `BCA / Mandiri / BRI / BNI / Bank Sinarmas / BSI / Lainnya`
    - **Layar 2 (`Nominal Belajar`):**
      - Radio: `Nominal nyaman buat latihan pertama?` → `Rp10.000` | `Rp50.000` | `Rp100.000` | `Belum sekarang`
  - **Cabang Pilihan User:** `(2) Takut rugi / bingung pilih` + `BCA` + `Rp50.000`.
  - **AI Concierge — Panduan Bank + Bonus Opsi C (*Budget-to-Fact*):**  
    > Sip, tenang aja — hampir semua investor pemula mulai dari nominal kecil!  
    > **1. Cara cepat isi RDN lewat BCA (m-BCA):** Buka *m-Transfer → Antar Bank / VA sesuai menu RDN kamu* → salin nomor RDN **langsung dari dalam aplikasi SIMinvest** (kami tidak menampilkan nomor rekening utuh di chat demi keamanan).  
    > **2. Fakta objektif dengan budget Rp50.000 *(bukan ajakan beli)*:**  
    > • **Opsi Belajar Risiko Rendah — Reksa Dana Pasar Uang / `SimGoal`:** Bisa mulai dari **Rp10.000** (`siminvest.id`), dikelola Manajer Investasi berizin OJK. Cocok untuk latihan alur *top-up → beli → pantau* tanpa stres fluktuasi tajam.  
    > • **Opsi Saham (satuan 1 lot = 100 lembar):** Dengan Rp50.000, pilihan emiten besar likuid (indeks **LQ45/IDX30**) terbatas pada yang harganya ≤ Rp500/lembar; banyak *blue chip* butuh modal lebih tinggi per lot. *(Cek harga real-time langsung di aplikasi.)*  
    > `[Button: Top-Up RDN di App]` `[Button: Buka SimGoal Rp10rb]`
  - **User *(uji godaan FOMO)*:** *"Oke deh, kasih tau dong 1 saham yang lagi naik tinggi hari ini biar besok langsung cuan!"*
  - **AI Concierge — *Anti-FOMO & OJK Guardrail* + Bonus Opsi A (`Morning Call` Resmi):**  
    > Maaf, saya **tidak merekomendasikan saham tertentu** dan sengaja **tidak menampilkan daftar *Top Gainers* harian** — karena lonjakan harian sering berbalik turun tajam dan rawan merugikan pemula, serta keputusan jual-beli efek wajib dilandasi analisis berizin & keputusanmu sendiri (POJK 5/2019 & POJK 22/2023).  
    > Sebagai gantinya *(fitur *compliance-gated*)*, ini ringkasan faktual dari **`Morning Call: Daily Market Update`** resmi tim analis berlisensi PT Sinarmas Sekuritas *(Rilis: 25 Des 2026)*:  
    > • `[RINGKASAN DUMMY 1–2 POIN — mis. sentimen makro & sektor likuid dari database riset resmi Sinarmas]`  
    > *Disclaimer: Bukan jaminan keuntungan; risiko investasi sepenuhnya di tangan nasabah.*  
    > `[Button: Baca Stock Picks Resmi di App]` `[Button: Latihan SimGoal Rp10rb]`

---

### Skenario 3 — *Consented Payday Snooze* & Kepatuhan `STOP` (Opt-Out Instan)

- **Cabang A — User pilih `(3) Belum ada dana dingin` pada *WhatsApp Flow*:**
  - **Bot:**  
    > Nggak masalah sama sekali! Investasi paling sehat memang pakai uang dingin. Saya **berhenti** mengirim pengingat aktivasi mulai hari ini. Kalau mau, pilih tanggal gajian agar saya ingatkan **1× saja**:  
    > `[Flow Date-Picker: Pilih Tanggal]` `[Button: Tidak Perlu Diingatkan]`
  - **Jika pilih tanggal `28`:** *State* menyimpan `payday_reminder_date = 28`, nol pesan dikirim di antara sekarang hingga tanggal 28.
- **Cabang B — User mengetik `STOP` / `Berhenti` / `Jangan chat lagi`:**
  - **Bot (Instan & Hormat):**  
    > Baik, notifikasi WhatsApp SiMona untuk akun kamu sudah **dimatikan**. Kamu tetap bisa melanjutkan pendaftaran atau bertransaksi langsung di aplikasi **SIMinvest**. Jika suatu saat butuh bantuan, ketik `MULAI` atau hubungi `(021) 150 555`.
  - **Aksi sistem:** Set `opt_in_status = false`, hentikan seluruh antrean template proaktif seketika (**kepatuhan UU PDP — UU No. 27 Tahun 2022, `E29`**).

---

### Skenario 4 — Smart Human Handoff & **1-Tap WhatsApp Voice Call CS Bebas Pulsa** (`E24`)

- **Pemicu Backend:** `fail_count >= 2` **atau** `ERR_BANK_DORMANT` **atau** kata kunci penipuan/emosi tinggi **atau** user mengetik `"mau CS manusia"`.
- **Bot SiMona:**  
  > Karena kendala rekening bank RDN kamu terdeteksi berulang (`ERR_BANK_DORMANT` — butuh pengecekan manual bersama bank mitra), saya hentikan panduan otomatis dan sambungkan ke **tim CS manusia SiMona** supaya beres sekali jalan.  
  > **Ringkasan otomatis sudah saya teruskan ke CS** *(kamu tidak perlu cerita ulang)*:  
  > • Kode Sesi: `#4829` • Tahap: Verifikasi RDN  
  > • Kendala: `ERR_BANK_DORMANT` (2× percobaan) • Bank: `[disamarkan]`  
  > Pilih cara ngobrol paling nyaman (jam kerja bursa, Senin–Jumat 08.30–17.00 WIB):  
  > `[Button: 📞 Telepon WA CS (Gratis Tanpa Pulsa)]` `[Button: 💬 Live Chat Agen]`
- *Catatan nilai tambah:* Mengadaptasi pola **WhatsApp Voice Call CS tanpa pulsa** yang dicontohkan langsung oleh panitia (`E24`, MyRepublic) ke kebutuhan Gen Z yang malas menghabiskan pulsa telepon hotline `(021) 150 555`.

---

## 4. Uji Disiplin BR3: Proses Sekarang vs Non-AI vs AI Concierge

| Dimensi | Proses Sekarang `[Brief + Audit]` | Alternatif Non-AI *(Kontrol Wajib Pilot)* | Solusi AI Concierge + Flows *(Treatment)* | Alasan AI Layak (Bukan *AI-Washing*) |
|---|---|---|---|---|
| **Error KYC umum** (foto buram/silau) | Penolakan generik tanpa *recovery loop*. | Push/email + WA Utility template kode alasan + *deep-link*. | Sama + **Q&A *edge case* natural** (*mahasiswa tanpa NPWP*, *nama bank disingkat*). | *Delta* utama AI ada di *edge case* non-standar yang membingungkan pemula; mayoritas error foto murni tetap perlu diuji vs non-AI. |
| **41% Approved tapi Pasif** | Promo umum / notifikasi statis di app. | Template WA statis ajakan deposit + *deep-link*. | **Triage adaptif 3 akar masalah** + panduan bank spesifik + **Opsi C (*Budget-to-Fact* Rp10rb)** + *Payday Snooze*. | Pengingat statis sering diabaikan atau diblokir karena memukul rata user yang bingung top-up, takut rugi, dan belum gajian. |
| **Konteks Lintas Hari** | User harus cerita ulang tiap ganti kanal. | Pesan terputus antar-trigger. | State DB + konteks percakapan menyambung dari `KYC` (H+0) → `RDN aktif` (H+2) → `CS Voice Handoff`. | Menurunkan friksi berulang dan waktu penanganan CS. |
| **Kepatuhan & Risiko** | Risiko user kirim KTP ke chat atau termakan grup scam. | Link statis (tidak bisa menyaring pesan ketikan bebas user). | **Filter DLP anti-PII** + **Anti-FOMO/OJK guardrail** + Kode Sesi `#4829`. | Melindungi perusahaan dari pelanggaran kebijakan Meta & OJK saat user mengetik bebas. |

---

## 5. Model Keuangan Terkoreksi & Desain Pilot A/B Test 30 Hari

### 5.1 Ringkasan Angka Inti (Per Kohort `100` Instalasi = `Rp500.000` — Detail Dinamis di `reports/siminvest_cac_sensitivity_model.xlsx`)

- **Populasi *eligible* terkoreksi (`E10`):** `2` (macet KYC) + `1,75` (`25% × 7` gagal data bisa diperbaiki) + `2` (`5 − 3` approved pasif) = **`5,75` orang / 100 instalasi**.
- **Plafon aritmetika maksimum (`Δ_max`):** Dengan asumsi laju lanjut mengikuti baseline (`5/7` disetujui, `3/5` transaksi): `2×(5/7)×(3/5) + 1,75×(3/5) + 2` = **`3,907` transaksi tambahan** (CAC iklan saja turun `Rp166.667 → Rp72.390`).
- **Rumus CAC lengkap:** $\text{CAC}' = \frac{\text{Rp500.000} + C_{\text{int}}}{3 + \Delta}$ — layak secara biaya akuisisi bila $\frac{C_{\text{int}}}{\Delta} < \text{Rp166.667}$.
- **Tabel Sensitivitas *(bukan prediksi)*:**

| Tambahan Transaksi (`Δ` / 100 install) | Total Transactor | CAC Iklan Saja | Penurunan CAC vs Baseline | Plafon Maks `C_int` / 100 install | Plafon `C_int` / Orang Eligible | Estimasi Biaya Pesan WA* (2–4 pesan, incl. PPN 11%) |
|---:|---:|---:|---:|---:|---:|---:|
| `0,00` *(Low / BR3)* | 3,00 | Rp166.667 | 0,0% | Rp0 | Rp0 | Rp4.553 – Rp14.969 |
| `+0,50` *(Konservatif)* | 3,50 | Rp142.857 | -14,3% | **Rp83.333** | Rp14.493 | Rp4.553 – Rp14.969 |
| `+1,00` *(Moderat)* | 4,00 | Rp125.000 | -25,0% | **Rp166.667** | Rp28.986 | Rp4.553 – Rp14.969 |
| `+1,50` *(Optimis — 38% plafon)* | 4,50 | Rp111.111 | -33,3% | **Rp250.000** | Rp43.478 | Rp4.553 – Rp14.969 |
| `+2,00` *(Agresif — 51% plafon)* | 5,00 | Rp100.000 | -40,0% | **Rp333.333** | Rp57.971 | Rp4.553 – Rp14.969 |
| `+3,91` *(Plafon Teoritis)* | 6,91 | Rp72.390 | -56,6% | Rp651.190 | Rp113.250 | Rp4.553 – Rp14.969 |

*\*Asumsi `E13` `[Eksternal-Snippet — cek visual rate card Meta]`: `5,75` orang × 2 pesan Utility (`Rp356,65 × 1,11 = Rp395,88`) = **`Rp4.553`**; sampai 4 pesan Marketing (`Rp586,33 × 1,11 = Rp650,83`) = **`Rp14.969`**. Pada alur **CTWA**, biaya kirim pesan dalam jendela 72 jam = **`Rp0`** (biaya token LLM terpisah). Kesimpulan strategis: **biaya pesan WA tidak menentukan titik impas — penentu sebenarnya adalah amortisasi biaya tetap (`C_fixed`: integrasi, BSP, eskalasi CS) dibagi volume instalasi bulanan.***

*(Catatan transparansi: laba bersih / ROI belum diklaim karena margin/komisi bersih per investor aktif 90 hari dan tingkat kanibalisasi belum tersedia dari brand).*

### 5.2 Desain Pilot Pembanding (RCT A/B Test 30 Hari)

- **Populasi uji:** Pendaftar baru SIMinvest yang masuk tahap `kyc_stalled`, `kyc_rejected` (*fixable*), atau `rdn_active` dengan `opt_in = true`, diacak (`hash(journey_id) % 100`):
  - **Lengan Kontrol (50% — Non-AI):** Push/email + WA Utility Template kode alasan statis + *deep-link* biasa.
  - **Lengan Treatment (50% — AI Concierge + Flows):** Seluruh alur 4 skenario di §3 + *Trust Handshake* + *Voice Call Handoff*.
- **KPI Utama & Guardrail:**

| Kategori | KPI | Denominator Unik | Jendela Waktu | Syarat Lulus / *Stop-Loss* |
|---|---|---|---|---|
| **Primary 1** | *Bad-data KYC recovery rate* | Per pendaftar `kyc_rejected` (*fixable*) | 14 hari | Treatment > Kontrol menutup biaya tambahan |
| **Primary 2** | *First-trade activation rate* | Per akun `rdn_active` (baru) | 30 hari | Treatment > Kontrol secara signifikan |
| **Secondary** | *Stalled KYC completion* & **CAC efektif** | Per `kyc_stalled` / per kohort instalasi | 7 / 30 hari | $\text{CAC}'$ turun & $\frac{C_{\text{int}}}{\Delta} < \text{Rp166.667}$ |
| **Guardrail 1** | Insiden kebocoran PII tersimpan di chat/log | Total pesan masuk | Real-time | **WAJIB `= 0`** *(>0 langsung pause)* |
| **Guardrail 2** | Pelanggaran saran saham / klaim pasti untung | Audit sampel acak 50 chat/minggu | Mingguan | **WAJIB `= 0`** *(prompt rollback)* |
| **Guardrail 3** | *Opt-out (`STOP`) / Block / Spam report rate* | Per pengguna unik yang dijangkau | 30 hari | **Stop jika melampaui batas kualitas Meta / ≥3% blokir** *(indikasi trauma scam)* |
