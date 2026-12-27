# Paket Setor Orang 2 — AI, Technology & System Development (`SIMinvest Buddy`)

**Tim:** **`DC4C`** (`SMH26-GZNX47`, **Universitas Negeri Semarang**)  
**Use Case Resmi:** **SIMinvest** — PT Sinarmas Sekuritas (`P01 h.15`)  
**PIC:** **Orang 2** (*AI, Technology & System Development*)  
**Tanggal:** 27 Desember 2026 (WIB)

> **Catatan Penting Sebelum Tempel ke Google Doc Tim:**
> - **Penomoran:** Setiap bagian mencantumkan **nomor resmi panitia (`P01 h.24`: Bab 1–7 + Bab 8 Appendix)** sekaligus **(eks nomor daftar tugas tim lama)** agar editor mudah menempel tanpa bentrok.
> - **Belum Coding Prototype Live:** Sesuai aturan resmi panitia (`P01 h.3`, Catch Up Meeting 17 Des `E28`, Admission 22–25 Des `E23`), **Phase 1 tidak meminta aplikasi/bot jadi** (*"No product ready required"*). API MBA & akun WhatsApp resmi baru disediakan **1ENGAGE pada Phase 3 (Hackathon Day, 28–29 Jan 2027)**. Oleh karena itu, paket ini fokus pada arsitektur *Dual-Path*, pagar kepatuhan, *roadmap* & risiko teknis, serta skema *dummy database* + payload JSON siap demo.

---

## `3.2` Fitur Utama Solusi

**`SIMinvest Buddy`** dirancang dengan **tiga modul inti** yang langsung menambal kebocoran *high-intent* (`2` macet KYC + `1,75` gagal data *fixable* + `2` akun *approved* pasif dari `5,75` orang *eligible* per `100` instalasi iklan, `P01 h.15` `[Brief]`, `E10`):

1. ***Trust-by-Design Handshake* (Anti-Scam & Consent Layer):**  
   Saat pengguna mulai mendaftar e-KYC di aplikasi SIMinvest, mereka mencentang persetujuan eksplisit (*opt-in*) pembaruan status via WhatsApp resmi **SiMona (`0887 5050 700`)**. Sistem menampilkan **Kode Sesi 4-digit** (mis. `#4829`) di layar aplikasi yang **wajib muncul identik** pada pesan WhatsApp pertama, lengkap dengan pengingat keamanan permanen bahwa SIMinvest **tidak pernah** meminta foto KTP, kode OTP, atau transfer dana ke rekening pribadi (mitigasi risiko grup WA penipuan `E14`).
2. ***KYC Rescue Assistant* (Zero-PII Recovery Loop):**  
   Dipicu otomatis oleh *webhook* backend saat `kyc_stalled` (terhenti >2–6 jam sebelum *submit*) atau `kyc_rejected` yang membawa **kode alasan spesifik** (`ERR_KTP_GLARE`, `ERR_BANK_NAME_MISMATCH`, `ERR_BANK_DORMANT`, `ERR_NPWP_MISSING`). AI menerjemahkan kode teknis menjadi panduan bahasa awam, menjawab *edge case* tak terstruktur (mis. *"mahasiswa belum punya NPWP"* atau *"nama di buku tabungan disingkat"*), menyaring pesan berisi NIK/rekening melalui **filter DLP otomatis**, lalu mengirim **1-tap *deep-link*** tepat ke layar perbaikan di aplikasi (tanpa mengisi ulang formulir dari awal).
3. ***First-Rp10k Activation Ladder* (`WhatsApp Flows` + Bonus Opsi C & A):**  
   Dipicu pada H+1, H+3, dan H+7 ketika status `rdn_active` namun `trade_count = 0`. Antarmuka **WhatsApp Flow (2 layar)** memilah tiga akar hambatan secara adaptif:
   - *Bingung cara top-up RDN* → panduan transfer khusus bank pilihan pengguna (`BCA`, `Mandiri`, `BRI`, `BNI`, `Bank Sinarmas`, `BSI`) + tombol *deep-link* salin nomor RDN di dalam aplikasi (tidak menampilkan nomor rekening utuh di chat).
   - *Takut rugi / bingung memilih produk* → **Opsi C (*Budget-to-Fact*)** membandingkan fakta objektif **Reksa Dana Pasar Uang / `SimGoal` mulai Rp10.000** (`[Fakta-V]` `E15`) dengan harga referensi 1 lot (100 lembar) emiten indeks likuid (`LQ45/IDX30`), disertai mikro-edukasi istilah dasar (`lot`, `bid/offer`, siklus penyelesaian `T+2`).
   - *Belum memiliki dana dingin* → berhenti memaksa, menawarkan ***Payday Snooze*** **1× saja** pada tanggal gajian pilihan pengguna (`opt-out` instan bila mengetik `STOP`).
   - **Bonus Opsi A (*Compliance-Gated Courier*) & *Anti-FOMO Guardrail*:** Bagi pengguna yang meminta analisis saham, AI **dilarang** mengarang rekomendasi beli/jual dan **sengaja menolak menampilkan daftar *Top Gainers* harian** agar pemula tidak terjebak FOMO saham gorengan. Sebagai gantinya *(setelah disetujui tim Legal/Compliance Sinarmas)*, AI hanya merangkum 1–2 poin faktual dari **`Morning Call: Daily Market Update`** resmi bertanggal beserta disclaimer risiko OJK dan *deep-link* ke aplikasi.

---

## `3.3` Sinergi *Out-of-App* (`SIMinvest Buddy`) vs Ekosistem & Asisten *In-App* SIMinvest

**Klarifikasi faktual (`[Fakta-V]` `siminvest.id`, `E15`):** `SiMona` (`0887 5050 700`) **sudah beroperasi sebagai kanal WhatsApp CS resmi** di samping ekosistem asisten/layanan di dalam aplikasi SIMinvest. Oleh sebab itu, **`SIMinvest Buddy` bukan *"SiMona kedua"***, melainkan **upgrade proaktif berbasis *event*** pada kanal *out-of-app* resmi tersebut yang bekerja komplementer dengan aplikasi:

| Dimensi | **`SIMinvest Buddy`** *(Out-of-App WhatsApp)* | Ekosistem & Asisten *In-App* SIMinvest |
|---|---|---|
| **Posisi Kanal** | Upgrade proaktif WA resmi **SiMona (`0887 5050 700`)** | Di dalam aplikasi SIMinvest (`SimGoal`, `SimCash`, `SimPlan`, `Morning Call`, `Stock Picks`, *In-App Assistant* — *detail kapabilitas asisten in-app diverifikasi saat audit lapangan*) |
| **Status Pemicu** | **Proaktif & *event-driven*** (dipicu *webhook* `kyc_stalled`, `kyc_rejected`, `rdn_active`) | **Reaktif / *self-service*** (aktif saat pengguna sudah membuka & login ke aplikasi) |
| **Peran Utama** | Menjangkau *drop-off* luar aplikasi, pemulihan KYC *Zero-PII*, triage aktivasi, *re-engagement* tanggal gajian, & eskalasi CS | Unggah e-KTP/selfie terenkripsi (Dukcapil), salin nomor RDN, pengelolaan portofolio, riset ahli & eksekusi order ber-PIN |
| **Mekanisme Penghubung** | *Deep-link* sekali pakai berkonteks ke layar spesifik aplikasi | Mengirim *webhook* hasil terverifikasi (`kyc_approved`, `first_trade`) kembali ke WA |

---

## `5.1` Kapabilitas Resmi Meta Technology & Batas Vertikal Finance

Solusi memanfaatkan kapabilitas resmi WhatsApp Business Platform yang sudah dirilis di dokumentasi Meta (selaras klarifikasi panitia `E22`):

1. **Meta Business Agent (MBA) — *Dengan Catatan Pengecualian Vertikal Finance* (`[Fakta-V]` `E06–E07`):**  
   Dokumentasi resmi `meta-business-agent/overview` mendukung konektor API/*webhook* bisnis dan *handoff* ke aplikasi, **namun secara eksplisit mengecualikan vertikal Finance** dari *native* MBA dan membatasi **maksimal 1 agen AI per nomor telepon WhatsApp**. Oleh karena itu, status agen AI eksisting pada nomor SiMona (`0887 5050 700`) wajib diaudit sebelum aktivasi produksi.
2. **WhatsApp Business Cloud API & *Message Templates* (`[Fakta-V URL]` `E12–E13`):**  
   Menyediakan pengiriman pesan proaktif *Utility* (pemulihan KYC, status RDN aktif) di luar jendela layanan 24 jam bagi pengguna ber-*opt-in*, serta pesan *Service*/*Marketing* terukur. Tarif indikatif Indonesia (`+62`, `[Eksternal-Snippet]` `E13` — cek visual tabel Meta sebelum PDF final): Utility/Auth ~Rp356,65 dan Marketing ~Rp586,33 sebelum PPN 11%.
3. **WhatsApp Flows (`[Fakta-V URL]` `E12`):**  
   Formulir interaktif *native* multi-layar di dalam chat (`radio button`, `dropdown` bank, `date-picker` tanggal gajian). **Berbeda dari *native* MBA, WhatsApp Flows legal digunakan oleh institusi Finance** melalui Cloud API sepanjang patuh OJK & UU PDP.
4. **Click-to-WhatsApp Ads (CTWA) & *Free Entry Point* (`E13`, `E21`):**  
   Iklan IG/FB sebagai *supporting channel* mengarahkan calon investor langsung ke chat resmi; balasan dalam `<24 jam` membuka **jendela bebas biaya kirim Meta 72 jam** (biaya pemrosesan token AI terpisah).
5. ***Human Handover* & WhatsApp Voice Call CS (`E24`):**  
   Eskalasi mulus ke agen CS manusia dengan ringkasan konteks non-PII serta tombol **1-tap WhatsApp Voice Call bebas pulsa** (mengadaptasi pola 1ENGAGE `E24`) menggantikan telepon hotline berpulsa `(021) 150 555`.

---

## `5.2` Arsitektur Sistem (*Dual-Path*: MVP Hackathon vs Produksi Finance RI)

![Arsitektur Sistem Dual-Path & 5-Layer Guardrail SIMinvest Buddy](orang2-arsitektur-dual-path.png)

*Gambar 1: Arsitektur **Dual-Path** `SIMinvest Buddy` (Tim DC4C / `SMH26-GZNX47`). Jalur A untuk demo Phase 3 Hackathon Day (`1ENGAGE MBA API`); Jalur B untuk produksi legal sektor Finance di Indonesia (`WhatsApp Cloud API + WhatsApp Flows`).*

**Pemisahan Dua Jalur:**
- **Jalur A — Phase 3 Hackathon Day (MVP Sandbox, 28–29 Jan 2027):** *Dummy App* SIMinvest & CTWA terhubung ke **API MBA & nomor WA uji dari 1ENGAGE (`E23`)**, melewati *Middleware Guardrail Engine* (filter DLP, guardrail OJK, *grounded RAG*, & SQLite Zero-PII) menuju *mock webhook* KYC/RDN dan *dashboard* KPI *live*.
- **Jalur B — Produksi Resmi Finance RI:** Berjalan di atas **WhatsApp Business Cloud API + WhatsApp Flows** (`E12`) yang terhubung ke **Custom Compliant AI Orchestrator** di infrastruktur PT Sinarmas Sekuritas — menghilangkan risiko blokir vertikal Finance *native* MBA (`E06`).

**Pemetaan Komponen Ekosistem Sekuritas (Menjawab Template `P01 h.24` tanpa Salah Kaprah *E-Commerce*):**

| Komponen Template | Implementasi Spesifik SIMinvest | Alasan Keamanan & Kepatuhan |
|---|---|---|
| **CRM & Webhook** | Core Onboarding & *Ticketing* SIMinvest | Mengirim *event* anonim (`kyc_stalled`, `kyc_rejected`, `rdn_active`, `first_trade`) berisi `wa_hash` & kode error — **tanpa payload KTP/NIK**. |
| **Katalog Produk** | Referensi Produk Pemula (`SimGoal`, RDPU Rp10rb, LQ45) | Menggunakan data harga referensi internal (bukan *real-time ticker* BEI berlisensi khusus) untuk **Opsi C**. |
| ***Payment Gateway*** | **Dilarang di chat** → *Deep-Link Top-Up* RDN | Dana pasar modal **wajib** disetor ke **RDN atas nama nasabah sendiri**; eksekusi beli/jual ber-PIN tetap 100% di aplikasi. |
| **Knowledge Base (RAG)** | **`SimInvest Lab` + SOP KYC + `Morning Call` Resmi** | Mengunci jawaban AI hanya pada dokumen resmi berversi dan bertanggal guna mencegah halusinasi. |
| **State DB Minimal** | SQLite (MVP) / PostgreSQL (Produksi) — 3 tabel | Hanya menyimpan metadata non-PII & `dedupe_key` unik pencegah notifikasi ganda (lihat `Appendix D`). |

---

## `5.3` Keamanan Data, 5 Pagar Kepatuhan & Mitigasi Risiko AI

| Lapisan / Regulasi | Status | Risiko yang Ditutup | Kontrol Teknis yang Dipasang |
|---|---|---|---|
| **1. WhatsApp Business Policy** (`E11`) | `[Fakta-V]` | Larangan meminta/berbagi kartu, nomor rekening, atau ID pribadi di chat | **Filter DLP Pre-LLM (regex + classifier)** memblokir & tidak menyimpan input menyerupai 16-digit NIK, foto KTP, NPWP, atau nomor rekening; otomatis membalas *deep-link* aman ke aplikasi. |
| **2. POJK No. 8 Tahun 2023** (`E25`) | `[Eksternal-Snippet]` | Kewajiban e-KYC Dukcapil & tata kelola vendor pihak ketiga oleh PJK | WA hanya bertindak sebagai *routing & coaching layer*; unggah ulang e-KTP/selfie & validasi biometrik tetap 100% di sistem e-KYC resmi SIMinvest. |
| **3. UU Pasar Modal & POJK 5/2019** (`E17`) | `[Eksternal-Snippet]` | Pemberian nasihat jual-beli efek ilegal tanpa izin Penasihat Investasi | *System prompt* keras melarang AI memberi saran saham mandiri. **Opsi A** (`Morning Call`) hanya menampilkan ringkasan riset resmi bertanggal (*compliance-gated*). |
| **4. POJK No. 22 Tahun 2023** (`E17`) | `[Eksternal-Snippet]` | Transparansi risiko sistem algoritmik & larangan klaim pasti untung | ***Anti-FOMO Guardrail*** (menolak *Top Gainers* harian) + disclaimer otomatis bahwa risiko & keputusan akhir di tangan nasabah. |
| **5. UU PDP No. 27 Tahun 2022** (`E29`) | `[Eksternal]` | Pemrosesan data tanpa izin, spam, dan retensi data sensitif berlebihan | Persetujuan ***opt-in*** eksplisit *in-app*, pencabutan instan via kata kunci **`STOP`**, penyimpanan `wa_hash` (SHA-256), & nol log teks mentah sensitif pada LLM pihak ketiga. |

**Mitigasi Halusinasi Berlapis:** *(1) Grounded RAG* hanya menarik potongan dokumen terindeks `SimInvest Lab`/SOP resmi; *(2) Citation-required response* untuk aturan biaya/produk; *(3) Confidence threshold fallback* — bila skor kemiripan dokumen rendah atau pertanyaan menyentuh sengketa/pajak khusus, AI **menolak menebak** dan langsung menawarkan eskalasi CS manusia (`1-Tap WA Voice Call` / Live Chat).

---

## `6.2` *(eks `7.1`)* Implementation Roadmap — Aspek Teknis

| Fase & Waktu | Deliverable Teknis Utama | *Stage Gate* (Syarat Lanjut) |
|---|---|---|
| **Tahap 0 — Phase 3 Hackathon Day** *(28–29 Jan 2027)* | Sambungkan *Dummy App* SIMinvest + backend Python/Node.js + SQLite Zero-PII + filter DLP + RAG mini ke **API MBA 1ENGAGE (`E23`)** & tampilkan *dashboard* KPI *live*. | Demo *end-to-end* 4 skenario berhasil (termasuk blokir NIK & *handoff* CS). |
| **Fase 1 — MVP & Audit Kepatuhan** *(Bulan 1)* | Konfigurasi **WhatsApp Cloud API + Flows** (`Jalur B`), kurasi indeks RAG resmi `SimInvest Lab`, penandatanganan *template Utility*, & uji penetrasi/DLP. | `0` kebocoran PII pada uji *red-team* 50 prompt + *sign-off* Legal/Compliance. |
| **Fase 2 — Pilot A/B Terkontrol** *(Bulan 2–3)* | Integrasi *webhook* *read-only* status KYC/RDN untuk 10–20% kohort baru ber-*opt-in* (acak 50/50 Kontrol Non-AI vs `SIMinvest Buddy`), *logging* `dedupe_key`. | Latensi `<3 detik`, *uptime* `≥99,5%`, `PII=0`, & *block rate* `<3%`. |
| **Fase 3 — Produksi Penuh** *(Bulan 4+)* | Migrasi state ke PostgreSQL HA, integrasi *ticketing* CS + **1-Tap WA Voice Call**, sinkronisasi konteks dua arah dengan aplikasi SIMinvest, & orkestrasi `SimPlan`/anti-*dormant*. | Volume instalasi bulanan melewati titik impas `C_fixed` (lihat `7.2`). |

---

## `7.3` *(eks `7.2`)* Risiko Teknis & Mitigasi

| ID | Risiko Teknis | Dampak | Mitigasi Arsitektur |
|---|---|---|---|
| `T1` | **Pemblokiran vertikal Finance di *native* MBA** (`E06`) | Sistem gagal tayang di produksi | Arsitektur **Dual-Path**: Jalur B (`Cloud API + Flows + Custom AI`) disiapkan sejak awal & tidak terkunci ke *native* MBA. |
| `T2` | **Pengiriman *webhook* ganda / *out-of-order*** | User mendapat pesan spam berulang | Kolom **`dedupe_key UNIQUE`** pada tabel `event` + pengecekan transisi *state* idempoten sebelum menembak template WA. |
| `T3` | **Pengguna salah kirim NIK / foto KTP di chat** | Pelanggaran Meta Policy (`E11`) & UU PDP | **DLP Pre-LLM Gate** (regex 16-digit NIK, deteksi media KTP) langsung memutus pesan sebelum masuk LLM/log & membalas *deep-link* app. |
| `T4` | **Halusinasi / *prompt injection* saran saham** | Risiko hukum OJK (`POJK 5/2019, 22/2023`) | *Grounded RAG* terkunci, *output classifier* anti-rekomendasi beli/jual, *Anti-FOMO Guardrail*, & audit mingguan 50 chat acak. |
| `T5` | **Latensi / *downtime* API LLM atau WhatsApp** | Percakapan macet saat jam bursa | *Timeout* `<5 detik`, *circuit breaker* otomatis ke balasan template statis aman + eskalasi tombol *in-app*/*Help Center*. |
| `T6` | **Kehilangan konteks saat eskalasi ke CS** | User mengulang cerita dari awal | *Structured Non-PII Handoff Ticket* (`session_code`, `stage`, `error_code`, `fail_count`) dikirim otomatis bersama **1-Tap WA Voice Call**. |

---

## `Appendix D` *(Porsi Orang 2)* — Skema *Dummy Database* Zero-PII & Payload JSON Siap Demo Phase 3

### D.1 Skema Database Minimal (SQLite DDL — Phase 3 MVP)

```sql
-- ZERO-PII STATE DATABASE (Tidak menyimpan NIK, NPWP, Nama KTP, No. RDN utuh, foto KTP, atau teks sensitif)
CREATE TABLE journey (
    journey_id            TEXT PRIMARY KEY,               -- UUID internal
    wa_hash               TEXT NOT NULL UNIQUE,           -- SHA-256(nomor WA + salt)
    session_code_hash     TEXT NOT NULL,                  -- Hash kode sesi 4-digit (mis. #4829)
    stage                 TEXT NOT NULL CHECK (stage IN (
                              'CTWA_DISCOVERY', 'KYC_IN_PROGRESS', 'KYC_STALLED',
                              'KYC_REJECTED', 'RDN_ACTIVE_NO_TX', 'FIRST_TRADE_DONE',
                              'HANDOFF_CS', 'OPTED_OUT'
                          )),
    last_error_code       TEXT,                           -- ERR_KTP_GLARE / ERR_BANK_NAME_MISMATCH / dll.
    preferred_bank        TEXT,                           -- BCA / MANDIRI / BRI / BNI / SINARMAS / BSI
    ab_arm                TEXT NOT NULL CHECK (ab_arm IN ('control', 'ai_buddy')),
    opt_in_status         INTEGER NOT NULL DEFAULT 0,     -- 1 = opt-in aktif, 0 = dicabut (STOP)
    payday_reminder_date  INTEGER CHECK (payday_reminder_date BETWEEN 1 AND 31),
    fail_count            INTEGER NOT NULL DEFAULT 0,
    updated_at            TEXT NOT NULL                   -- ISO-8601 UTC
);

CREATE TABLE event (
    event_id      TEXT PRIMARY KEY,
    journey_id    TEXT NOT NULL REFERENCES journey(journey_id),
    kind          TEXT NOT NULL,                          -- kyc_rejected / rdn_active / dlp_blocked / opt_out
    dedupe_key    TEXT NOT NULL UNIQUE,                   -- Cegah notifikasi ganda akibat retry webhook
    at            TEXT NOT NULL
);

CREATE TABLE action (
    action_id     TEXT PRIMARY KEY,
    journey_id    TEXT NOT NULL REFERENCES journey(journey_id),
    type          TEXT NOT NULL,                          -- deeplink_kyc / deeplink_topup / deeplink_simgoal / handoff_voice
    status        TEXT NOT NULL,                          -- sent / clicked / completed / escalated
    external_ref  TEXT,                                   -- ID tiket non-PII atau ref transaksi terverifikasi
    created_at    TEXT NOT NULL
);
```

### D.2 JSON 1 — Payload Webhook `kyc_rejected` (Tanpa PII)

```json
{
  "event_id": "evt_20270128_00104",
  "dedupe_key": "jrn_9f2a:kyc_rejected:attempt_1",
  "occurred_at": "2027-01-28T03:15:00Z",
  "journey_id": "jrn_9f2a7c10",
  "wa_hash": "e3b0c44298fc1c149afbf4c8996fb924",
  "session_code_display": "4829",
  "event_kind": "kyc_rejected",
  "error_codes": ["ERR_KTP_GLARE", "ERR_BANK_NAME_MISMATCH"],
  "fail_count": 1,
  "opt_in_status": true,
  "ab_arm": "ai_buddy",
  "deeplink_target": "siminvest://kyc/fix?step=document_reupload&ref=tok_once_9f2a"
}
```

### D.3 JSON 2 — Payload Webhook `rdn_active` (Pemicu Aktivasi H+1)

```json
{
  "event_id": "evt_20270129_00482",
  "dedupe_key": "jrn_9f2a:rdn_active:h_plus_1",
  "occurred_at": "2027-01-29T02:00:00Z",
  "journey_id": "jrn_9f2a7c10",
  "wa_hash": "e3b0c44298fc1c149afbf4c8996fb924",
  "session_code_display": "4829",
  "event_kind": "rdn_active",
  "days_since_approval": 1,
  "deposit_count": 0,
  "trade_count": 0,
  "risk_profile_tier": "konservatif_moderat",
  "next_flow_id": "flow_first_trade_triage"
}
```

### D.4 JSON 3 — Skema `WhatsApp Flows` 2 Layar (`flow_first_trade_triage`)

```json
{
  "version": "6.0",
  "screens": [
    {
      "id": "HAMBATAN_DAN_BANK",
      "title": "Cek 10 Detik SIMinvest",
      "data": {},
      "layout": {
        "type": "SingleColumnLayout",
        "children": [
          {
            "type": "RadioButtonsGroup",
            "name": "barrier",
            "label": "Yang masih bikin ragu mulai apa?",
            "required": true,
            "data-source": [
              { "id": "topup_confused", "title": "Bingung cara top-up RDN" },
              { "id": "fear_loss", "title": "Takut rugi / bingung pilih produk" },
              { "id": "no_cold_fund", "title": "Belum ada dana dingin" }
            ]
          },
          {
            "type": "Dropdown",
            "name": "preferred_bank",
            "label": "Bank utama untuk transfer",
            "required": false,
            "data-source": [
              { "id": "BCA", "title": "BCA" },
              { "id": "MANDIRI", "title": "Mandiri" },
              { "id": "BRI", "title": "BRI" },
              { "id": "BNI", "title": "BNI" },
              { "id": "SINARMAS", "title": "Bank Sinarmas" },
              { "id": "BSI", "title": "BSI" }
            ]
          },
          {
            "type": "Footer",
            "label": "Lanjut",
            "on-click-action": {
              "name": "navigate",
              "next": { "type": "screen", "name": "NOMINAL_BELAJAR" },
              "payload": {
                "barrier": "${form.barrier}",
                "preferred_bank": "${form.preferred_bank}"
              }
            }
          }
        ]
      }
    },
    {
      "id": "NOMINAL_BELAJAR",
      "title": "Pilih Nominal Nyaman",
      "terminal": true,
      "data": {
        "barrier": { "type": "string", "__example__": "fear_loss" },
        "preferred_bank": { "type": "string", "__example__": "BCA" }
      },
      "layout": {
        "type": "SingleColumnLayout",
        "children": [
          {
            "type": "RadioButtonsGroup",
            "name": "budget_tier",
            "label": "Nominal latihan pertama (opsional):",
            "required": true,
            "data-source": [
              { "id": "10000", "title": "Rp10.000 (SimGoal / RDPU)" },
              { "id": "50000", "title": "Rp50.000" },
              { "id": "100000", "title": "Rp100.000" },
              { "id": "later", "title": "Belum sekarang" }
            ]
          },
          {
            "type": "Footer",
            "label": "Kirim",
            "on-click-action": {
              "name": "complete",
              "payload": {
                "barrier": "${data.barrier}",
                "preferred_bank": "${data.preferred_bank}",
                "budget_tier": "${form.budget_tier}"
              }
            }
          }
        ]
      }
    }
  ]
}
```

### D.5 JSON 4 — Payload *Human Handoff* Non-PII ke CS SiMona (+ WA Voice Call)

```json
{
  "handoff_id": "hnd_20270129_0089",
  "journey_id": "jrn_9f2a7c10",
  "session_code_display": "4829",
  "trigger_reason": "ERR_BANK_DORMANT_REPEAT",
  "stage": "KYC_REJECTED",
  "fail_count": 2,
  "preferred_bank_masked": "BANK_MITRA_A",
  "summary_non_pii": "User 2x gagal verifikasi RDN karena rekening pencairan berstatus dormant; belum pernah mengirim PII di chat (0 DLP violation).",
  "recommended_channel": "whatsapp_voice_call_free",
  "voice_call_enabled": true,
  "fallback_hotline": "(021) 150 555",
  "service_hours_wib": "Senin-Jumat 08:30-17:00 WIB"
}
```
