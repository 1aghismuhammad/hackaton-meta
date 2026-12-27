# Martech Hackathon 2026 — 1ENGAGE × Meta

## Proposal Bisnis — Use Case: SIMinvest (PT Sinarmas Sekuritas)

### **SIMinvest Buddy**
**Optimalisasi Funnel Onboarding, Pemulihan KYC & Aktivasi Transaksi Pertama melalui Meta Business Agent di WhatsApp**

*Solusi Pendampingan Out-of-App Berbasis Kepercayaan, Kepatuhan OJK & UU PDP untuk Menekan CAC dan Kebocoran Transaksi Pertama Investor Pemula*

---

| Identitas Resmi | Detail |
|---|---|
| **Nama Tim** | **DC4C** |
| **Kode Tim** | **SMH26-GZNX47** |
| **Institusi** | **Universitas Negeri Semarang** |
| **Use Case Resmi** | **SIMinvest** — PT Sinarmas Sekuritas *(Assignment 17 Des 2026)* |
| **Nama File Final** | `SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest.pdf` |
| **Tanggal Pengumpulan** | `[ISI TANGGAL SUBMIT — Batas Resmi: 31 Desember 2026, 23.59 WIB]` |

**Susunan Anggota Tim (Lengkapi Nama Lengkap Sebelum Ekspor PDF):**
1. `[Nama Lengkap — Dhifansa]` — Business Strategy & Project Lead *(Koordinator; Funnel & KYC Rescue)*
2. `[Nama Lengkap — Aghis]` — AI, Technology & System Development *(Arsitektur Dual-Path, Sinergi SiMona & Kepatuhan AI)*
3. `[Nama Lengkap — Ghani]` — Product Research & UX Design *(Riset Pengguna, Persona, User Journey & Skrip WA)*
4. `[Nama Lengkap — Raja]` — Marketing, Customer Engagement & GTM *(6-Stage Engagement Loop, CTWA & Strategi Adopsi)*
5. `[Nama Lengkap — Rafa]` — Business Analyst & Financial Strategy *(Market Sizing, Model Sensitivitas CAC & Kerangka KPI)*

*Catatan integritas: Halaman Cover ini dan Bagian 8 (Appendix) berada di luar hitungan 9 halaman isi utama (`P01 h.24`). Seluruh angka internal brief dilabeli `[Brief]`, verifikasi halaman sumber primer `[Fakta-V]`, ringkasan sekunder `[Eksternal-Snippet]`, dan perhitungan parametrik `[Simulasi]`.*

<!-- PAGE_BREAK -->

# 1. Executive Summary

**SIMinvest tidak sekadar kekurangan instalasi iklan, melainkan kehilangan 97 dari 100 pendaftar berbayar sebelum transaksi pertama.** Berdasarkan data brief kompetisi (`P01 h.15` `[Brief]`), belanja iklan Rp500.000 per 100 instalasi (Rp5.000/install) hanya menghasilkan 3 pengguna bertransaksi—melambungkan biaya akuisisi (**CAC**) ke **Rp166.667**. Kebocoran bernilai tinggi terjadi pada tiga titik: 2 pengguna macet saat KYC, 25% KYC selesai gagal akibat data yang dapat diperbaiki (1,75 orang), dan 41% pengguna yang sudah disetujui (2 orang bulat) tidak pernah bertransaksi pertama.

Kami mengusulkan **`SIMinvest Buddy`**, sebuah **Meta Business Agent** di WhatsApp yang meningkatkan kanal resmi *out-of-app* **SiMona (`0887 5050 700`)** dari layanan reaktif menjadi pendamping *onboarding*, pemulihan KYC (*KYC rescue*), dan aktivasi transaksi pertama secara proaktif. `SIMinvest Buddy` bekerja **komplementer**—bukan menggantikan—ekosistem *in-app* SIMinvest (`SimGoal`, `SimCash`, `SimPlan`, `SimInvest Lab`, `Morning Call`, `Stock Picks`, serta asisten di dalam aplikasi), melalui mekanisme *deep-link* aman dan eskalasi manusia berbasis **1-tap WhatsApp Voice Call bebas pulsa**.

Untuk menghindari risiko penolakan platform dan pelanggaran hukum pasar modal, solusi ini dilengkapi **lima pagar kepatuhan**: (1) arsitektur dua jalur (*sandbox* MBA di hackathon vs produksi resmi Cloud API + WhatsApp Flows bagi vertikal Finance, `E06/E12`), (2) *Zero-PII* di chat (`E11`), (3) *e-KYC* tetap di sistem resmi (`POJK 8/2023`), (4) larangan saran saham mandiri & *Anti-FOMO* (`POJK 5/2019` & `22/2023`), serta (5) persetujuan *opt-in/opt-out* (`UU PDP 27/2022`).

| Indikator Utama | Baseline `[Brief]` | Ilustrasi Target Sensitivitas `[Simulasi]` | Dampak Strategis |
|---|---|---|---|
| Populasi *eligible* intervensi | **5,75 orang** / 100 install | 63,9% dari pendaftar KYC (`5,75 / 9`) | Fokus pada *high-intent users* |
| Tambahan transactor (`Δ`) | 3,00 user / 100 install | **+0,50 s.d. +1,50 user** *(bukan prediksi)* | Plafon teoritis: `Δ_max = +3,91` |
| CAC iklan per transactor | **Rp166.667** | **Rp142.857 – Rp111.111** (-14,3% s.d. -33,3%) | Biaya WA murni hanya Rp4.553–Rp14.969 |

**Keputusan yang Diminta:** Menyetujui **Pilot A/B Test 30 hari** yang membandingkan `SIMinvest Buddy` terhadap kelompok kontrol notifikasi statis non-AI, dengan syarat berhenti ketat (`PII tersimpan = 0`, pelanggaran OJK = `0`, dan pemantauan *block rate*).

<!-- PAGE_BREAK -->

# 2. Problem Statement & Market Opportunity

## 2.1 Funnel Akuisisi SIMinvest & Populasi Bocor *High-Intent*

Setiap Rp500.000 belanja iklan digital SIMinvest menyisakan **5,75 pengguna berniat tinggi** yang gagal dikonversi setelah memasuki proses pendaftaran (`P01 h.15` `[Brief]`; audit `E10`). Menambah anggaran iklan tanpa menambal kebocoran ini hanya melipatgandakan pemborosan CAC.

| Tahap Funnel (per 100 Instalasi) | Jumlah `[Brief]` | Kebocoran | Status Intervensi `SIMinvest Buddy` |
|---|---:|---|---|
| Instalasi iklan (`Rp5.000/install`) | 100 | — | Hulu opsional via *Click-to-WhatsApp Ads* |
| Membuka beranda aplikasi | 42 | -58 orang | Edukasi modal Rp10rb & legalitas OJK |
| Memulai KYC | 9 | -33 orang | *Trust Handshake* (opt-in + Kode Sesi `#4829`) |
| Menyelesaikan KYC | 7 | **-2 orang (macet)** | **Target 1:** *Abandoned KYC Rescue* |
| Disetujui / RDN aktif | 5 | **1,75 gagal *fixable*** *(25% × 7)* | **Target 2:** *Bad-Data KYC Recovery* |
| Transaksi pertama | **3** | **-2 orang** *(bulat 40%; brief: 41%)* | **Target 3:** *First-Rp10k Activation Ladder* |

## 2.2 Dekomposisi Akar Masalah ("3 SIMinvest + 2 Meta/Kanal")

Analisis tim DC4C memetakan lima akar masalah yang menyebabkan kebocoran di atas:

- **M1 — *KYC Failure & Data Quality Drop-off* (Sisi SIMinvest):** Foto e-KTP silau/buram, *liveness check* gagal, nama rekening bank berbeda ejaan atau berstatus *dormant*, serta kebingungan NPWP mahasiswa (`[Eksternal-Snippet]` `E27`). Penolakan tanpa panduan perbaikan memicu penghentian total.
- **M2 — *Approved-to-First-Transaction Leak* (Sisi SIMinvest):** Pengguna yang sudah mendaftar dan disetujui berhenti pada tahap *"lihat-lihat saja"* karena *analysis paralysis* (pilihan ratusan saham), *loss aversion*, dan kebingungan cara *top-up* RDN.
- **M3 — Friksi Penemuan Fitur & Defisit Kepercayaan (Sisi SIMinvest):** Fitur pemula asli SIMinvest—modal mulai **Rp10.000**, **`SimGoal`**, dan **`SimInvest Lab`** (`[Fakta-V]` `E15`)—serta istilah pasar modal (*lot*, *bid/offer*, siklus `T+2`) belum hadir pada momen keraguan. Di saat bersamaan, maraknya grup WA/Telegram palsu mengatasnamakan SIMinvest (`E14`) memicu kecurigaan terhadap pesan proaktif.
- **M4 — *Channel Disconnect: Out-of-App vs In-App* (Sisi Kanal/Meta):** Begitu pengguna menutup aplikasi saat gagal KYC atau pasca-RDN aktif, asisten *in-app* tidak lagi menjangkau mereka. Kanal WhatsApp resmi eksisting (`SiMona`) masih dominan reaktif menunggu keluhan pengguna.
- **M5 — *Generic One-Way Re-Engagement* & Batas Platform (Sisi Kanal/Meta):** Notifikasi *push*/email satu arah mudah diabaikan karena tidak menjawab *edge case* personal, sedangkan komunikasi finansial di WhatsApp wajib patuh larangan PII (`E11`) dan aturan vertikal Finance (`E06`).

> **`[SLOT DATA LAPANGAN — PIC: Orang 3 & Orang 4 (Sebelum Freeze v1, 28 Des)]`**  
> *Masukkan ringkasan: (1) hasil koding 50 ulasan bintang 1–3 Play Store (`K1–K5`), (2) proporsi Google Form 5 pertanyaan (`n = ...`), (3) tes live WA SiMona (`0887 5050 700`), dan (4) temuan 3–5 wawancara netral (`R01–R05`)—termasuk temuan kontra.*

<!-- PAGE_BREAK -->

## 2.3 Peluang Pasar (*Bottom-Up Sizing*) & Mengapa Kanal WhatsApp Menang

Pasar modal Indonesia didorong oleh investor muda yang sangat akrab dengan WhatsApp, namun memiliki celah literasi keuangan nyata. Artinya, **hambatan terbesar bukan akses aplikasi, melainkan jembatan kepercayaan dan pemahaman.**

| Lapisan Pasar | Estimasi & Definisi | Bukti & Status | Relevansi untuk SIMinvest |
|---|---|---|---|
| **TAM** *(Distribusi Digital)* | **~235 juta** pengguna internet RI (penetrasi **81,72%**, 2026); **>98%** aktif memakai WhatsApp. SNLIK OJK–BPS 2024: literasi **65,43%** vs inklusi **75,02%** (celah **9,59 pp**). | `[Eksternal-Snippet]` APJII, OJK–BPS (`E16`) | WhatsApp menghilangkan friksi berpindah aplikasi sekaligus menjadi kanal paling familiar bagi pemula. |
| **SAM** *(Investor Ritel Muda)* | **20,34–20,35 juta SID** akhir 2025 (**+36,82% yoy** dari 14,87 juta di 2024), tumbuh menembus **>30 juta SID** pada 2026. **52%–55%** berusia **≤30 tahun**. | `[Eksternal-Snippet]` KSEI (`E16`) | Gen Z/Milenial merupakan motor utama pertumbuhan pasar modal dan sasaran utama akuisisi iklan SIMinvest. |
| **SOM** *(Populasi Intervensi)* | **5,75%** dari total instalasi iklan (**63,9%** dari pendaftar KYC). Skala simulasi 100rb–500rb install/thn = **5.750–28.750 pengguna *eligible*/thn**. | `[Brief]` `P01 h.15` + `[Simulasi]` `E10` | Pemulihan pendaftar *high-intent* jauh lebih hemat dibanding membeli instalasi baru. |

**Mengapa Kanal Lama Gagal vs Bukti Kanal WhatsApp di Sektor Finansial RI:**  
Notifikasi aplikasi mudah dimatikan (*disabled*) dan email memiliki keterbukaan rendah; keduanya bersifat satu arah tanpa ruang tanya jawab *edge case*. Di sisi lain, studi kasus resmi sektor finansial Indonesia—**Bank Mandiri** (*"Consistent Messaging Builds Trust that Boosts Conversions"*, `[Eksternal-Snippet]` `E26`)—mencatat bahwa alur verifikasi terstruktur di WhatsApp menyumbang **37% dari total konversi** dan **+56% kenaikan respons terhadap notifikasi verifikasi**. *(Catatan: angka ini merupakan benchmark eksternal perbankan, bukan proyeksi otomatis SIMinvest.)*

**Posisi Kompetitif SIMinvest vs Pesaing Ritel:**  
Kompetitor utama mengelola pemulihan KYC dan aktivasi secara kuat di dalam aplikasi: **Bibit** mengandalkan *robo-advisor* dan integrasi RDN Bank Jago; **Stockbit** memakai status perbaikan *in-app* dan komunitas *Stream*; **Ajaib** mengirim email alasan penolakan ditambah *Live Chat* (`[Eksternal-Snippet]`). Celah diferensiasi **`SIMinvest Buddy`** adalah menyatukan **pemulihan KYC berbasis kode error + panduan *top-up* spesifik bank + tangga transaksi pertama Rp10.000 (`SimGoal`)** secara proaktif di **WhatsApp**, dilengkapi kode anti-scam dan *Voice Call CS* bebas pulsa.

<!-- PAGE_BREAK -->

# 3. Strategic Solution: The Meta Business Agent (`SIMinvest Buddy`)

## 3.1 Konsep & *Value Proposition*

**`SIMinvest Buddy` bukan *"SiMona kedua"*, melainkan pendamping *out-of-app* di WhatsApp yang mengarahkan pengguna ke aset resmi SIMinvest** (`SimGoal`, `SimInvest Lab`, *Help Center*, serta fitur edukasi seperti *Virtual Trading* *[perlu audit app]*)—bukan membuat produk investasi baru. Empat sifat intinya: **kontekstual** (dipicu status KYC/RDN), **personal** (sesuai pilihan hambatan), **terhubung** (*webhook* & *deep-link*), dan **terukur** (terkait hasil & *opt-out*). Dibanding template WA statis (uji BR3), nilai tambah AI ada pada jawaban *edge case*, triage adaptif, memori lintas hari, dan filter DLP/OJK.

## 3.2 Fitur Utama Solusi

1. ***Trust-by-Design Handshake* (Anti-Scam):** *Opt-in* in-app memberi **Kode Sesi 4-digit** (`#4829`) yang wajib muncul pada chat pertama WA resmi **SiMona (`0887 5050 700`)** + pengingat tanpa minta KTP/OTP/transfer pribadi.
2. ***KYC Rescue Assistant* (Zero-PII Deep-Link):** Webhook `kyc_stalled` (>2–6 jam) / `kyc_rejected` (`ERR_KTP_GLARE`, `ERR_BANK_NAME_MISMATCH`, `ERR_BANK_DORMANT`, `ERR_NPWP_MISSING`) → penjelasan awam, Q&A *edge case* (mis. NPWP mahasiswa), filter DLP anti-NIK, dan **1-tap *deep-link*** tepat ke layar perbaikan aplikasi.
3. ***First-Rp10k Activation Ladder* (WhatsApp Flows + Bonus Opsi C & A):** H+1/H+3/H+7 pasca-RDN aktif, *Flow* memilah 3 hambatan: panduan bank spesifik; **Opsi C** (`SimGoal`/RDPU mulai **Rp10.000** vs 1 lot `LQ45/IDX30` + edukasi `lot`/`bid-offer`/`T+2`); atau *Payday Snooze* 1× berizin. **Opsi A** *(compliance-gated)* merangkum **`Morning Call`** resmi bertanggal + disclaimer OJK—dan sengaja **menolak *Top Gainers* harian (*Anti-FOMO Guardrail*)**.

## 3.3 Sinergi *Out-of-App* (`SIMinvest Buddy`) vs Ekosistem *In-App* SIMinvest

| Dimensi | **`SIMinvest Buddy`** (*Out-of-App* WA) | Ekosistem & Asisten *In-App* SIMinvest |
|---|---|---|
| **Posisi Kanal** | Upgrade proaktif WA resmi **SiMona (`0887 5050 700`)** | Di dalam aplikasi SIMinvest (`SimGoal`, `SimCash`, `SimPlan`, `Stock Picks`, *In-App Assistant* — *detail kapabilitas asisten in-app diverifikasi saat audit lapangan*) |
| **Peran Utama** | Menjangkau *drop-off* luar aplikasi, pemulihan KYC, triage aktivasi, *re-engagement* | Unggah e-KYC terenkripsi, manajemen portofolio, analisis ahli & eksekusi order ber-PIN |
| **Penghubung** | *Webhook* status + **1-tap *deep-link*** berkonteks | Konfirmasi hasil (`kyc_approved`, `first_trade`) kembali ke WA |

<!-- PAGE_BREAK -->

# 4. Target Persona & User Journey Blueprint

## 4.1 Kelompok Prioritas, Persona & Prinsip Desain UX `[Brief]`

**Tiga kelompok pengguna** (rincian Appendix B.5): **(1) Tertahan/Gagal KYC** (*Prioritas MVP*), **(2) Approved Belum Bertransaksi** (*Prioritas MVP*, diwakili persona **Raka, 23 th** — *Gen Z First-Time Saver*: ingin mulai Rp10rb–Rp100rb di platform OJK, terhambat *loss aversion*, istilah *lot*/`T+2`, & curiga scam WA), serta **(3) Investor Butuh Bantuan Lanjutan** (*Tahap Lanjutan*).

**Prinsip Desain UX:** (a) jadikan status sistem sebagai konteks namun konfirmasi kebutuhan ke pengguna; (b) **jangan menyimpulkan kemampuan finansial/profil risiko hanya dari perilaku pasif**; (c) selalu sediakan opsi *"Belum sekarang"*, *"Lihat panduan"*, dan *"Hubungi petugas"*.

- **`[SLOT KUTIPAN ANONIM — PIC: Orang 3 (R01–R05)]`:** *Sisipkan 1–2 kutipan nyata terkait KYC atau transaksi pertama.*

## 4.2 Alur Perjalanan End-to-End di WhatsApp

| # | *Trigger* | Respons `SIMinvest Buddy` (WA) | Aksi User | Output |
|---:|---|---|---|---|
| 1 | CTWA / *Opt-in* app | Sapaan + Kode Sesi `#4829` + info OJK & Rp10rb | *Opt-in* | `session_matched` |
| 2 | `kyc_rejected` (`ERR_*`) | Alasan spesifik + Q&A *edge case* + filter DLP | *Deep-link* app | `rdn_active` |
| 3 | `rdn_active`, `tx=0` (H+1) | *Flow* 2 layar: hambatan, bank, nominal | Pilih opsi | `preferred_bank` |
| 4 | Bingung / Takut Rugi | Panduan bank + **Opsi C** (`SimGoal` Rp10rb) + `T+2` | Beli `SimGoal` | `first_trade` |
| 5 | Belum Ada Dana / `STOP` | *Payday Snooze* 1× atau *opt-out* instan | Atur / `STOP` | Nol spam |
| 6 | Gagal ≥2× / *dormant* | Ringkasan non-PII + **1-tap WA Voice Call CS** | Hubungi CS | Tiket tutup |

## 4.3 Eskalasi 3 Lapis (*Seamless Human Handoff*)

- **Lapis 1 — AI WA:** FAQ, diagnosa kode error KYC, *edge case* non-PII, panduan bank, edukasi `lot`/`T+2`/RDPU, *Payday Snooze*.
- **Lapis 2 — App SIMinvest (*Deep-Link*):** Unggah e-KTP/selfie, salin nomor RDN, *Stock Picks*, & order ber-PIN.
- **Lapis 3 — CS Manusia & *WA Voice Call* Gratis:** Pada gagal ≥2×, `ERR_BANK_DORMANT`, indikasi scam, atau permintaan user, bot mengirim ringkasan non-PII ke CS + tombol **1-tap WA Voice Call tanpa pulsa** (`E24`) menggantikan `(021) 150 555`.

<!-- PAGE_BREAK -->

# 5. Technical Feasibility & Ecosystem Architecture

**Arsitektur dirancang dua jalur (*Dual-Path*) agar realistis di Phase 3 Hackathon Day sekaligus 100% legal untuk produksi sektor Finance di Indonesia—dengan pemetaan komponen khusus sekuritas, bukan *e-commerce* biasa.**

## 5.1 Arsitektur *Dual-Path* (MVP Hackathon vs Produksi Finance RI)

Dokumentasi resmi Meta (`meta-business-agent/overview`, `[Fakta-V]` `E06–E07`) menyatakan bahwa *native* **Meta Business Agent** mengecualikan vertikal **Finance** dan membatasi satu agen AI per nomor. Mengikuti arahan panitia (`E22`, `E23`) bahwa MBA boleh dieksplorasi dengan limitasi sesuai ketentuan, sistem memisahkan dua jalur:

- **Jalur A — Phase 3 Hackathon Day (MVP Sandbox):** *Entry point* CTWA & *Dummy App* SIMinvest terhubung ke **API MBA & akun WA uji dari 1ENGAGE**, middleware guardrail (DLP regex + OJK prompt + State DB SQLite/JSON), serta data sintetis (`KYC_REJECTED`, `APPROVED_NO_TX`, *Morning Call* tiruan) menuju *live KPI dashboard*.
- **Jalur B — Produksi Nyata Finance RI:** Menggunakan **WhatsApp Business Cloud API + WhatsApp Flows** (diizinkan bagi institusi Finance, `E12`) yang terhubung ke **Custom Compliant AI Orchestrator** di infrastruktur PT Sinarmas Sekuritas.

## 5.2 Pemetaan Komponen Ekosistem Sekuritas (Anti-Halusinasi & Non-PII)

| Komponen Template Umum | Implementasi Spesifik SIMinvest | Fungsi & Mekanisme Keamanan |
|---|---|---|
| **CRM & Webhook** | Core Onboarding & *Ticketing* SIMinvest | Mengirim *event* anonim (`kyc_stalled`, `kyc_rejected` + kode error, `rdn_active`, `first_trade`); tanpa memuat foto KTP/NIK. |
| **Katalog Produk** | Referensi Produk Pemula (`SimGoal`, RDPU Rp10rb, indeks LQ45) | Menyediakan fakta harga referensi internal (bukan *real-time market feed* BEI berlisensi khusus) untuk **Opsi C**. |
| ***Payment Gateway*** | **Bukan pembayaran di chat** → *Deep-Link* *Top-Up* RDN | Dana efek wajib masuk ke **RDN atas nama nasabah sendiri**; eksekusi order & PIN tetap di aplikasi SIMinvest. |
| **Basis Pengetahuan (RAG)** | **`SimInvest Lab` + SOP KYC + `Morning Call` Resmi** | Mengunci jawaban LLM hanya pada dokumen resmi berversi dan bertanggal untuk menekan halusinasi (*grounded generation*). |
| **State DB Minimal** | Entitas `journey`, `event` (`dedupe_key`), `action` | Menyimpan `wa_hash`, kode error, pilihan bank, `ab_arm`, & `opt_in`; **0 penyimpanan dokumen/nomor ID mentah** (Appendix D). |

## 5.3 Lima Pagar Kepatuhan Terintegrasi

1. **Meta WhatsApp Business Policy (`[Fakta-V]` `E11`):** Melarang berbagi nomor kartu, rekening, atau ID pribadi di chat → ditegakkan oleh filter **DLP regex** otomatis yang memblokir input 16 digit NIK/gambar ID sebelum masuk ke LLM.
2. **POJK No. 8 Tahun 2023 (`[Eksternal-Snippet]` `E25`):** Verifikasi e-KYC Dukcapil & tata kelola pihak ketiga tetap dikelola penuh di sistem e-KYC resmi SIMinvest (*routing-only WA*).
3. **UU Pasar Modal 8/1995 & POJK 5/POJK.04/2019 (`E17`):** Larangan nasihat jual-beli efek tanpa izin → AI dilarang merekomendasikan saham secara mandiri; **Opsi A** (*Morning Call*) berstatus *compliance-gated*.
4. **POJK No. 22 Tahun 2023 (`E17`):** Transparansi risiko sistem algoritmik & larangan klaim pasti untung → *Anti-FOMO Guardrail* (tanpa *Top Gainers* mentah) + disclaimer otomatis.
5. **UU No. 27 Tahun 2022 — UU PDP (`E29`):** Persetujuan *opt-in* eksplisit, perintah **`STOP`** (*opt-out* instan), minimalisasi data, dan larangan menyimpan PII pada log model pihak ketiga.

<!-- PAGE_BREAK -->

# 6. Seamless Go-To-Market (GTM) & Customer Journey

**Strategi GTM memanfaatkan WhatsApp sebagai *main channel* konversi dan Instagram/Facebook sebagai *supporting channel* akuisisi (`E21`), lalu meluncur bertahap dari validasi MVP hingga skala penuh.**

## 6.1 Pemetaan 6 Tahap *Customer Engagement Loop*

| Tahap Loop | Kanal | Aksi `SIMinvest Buddy` | Aksi Pengguna | KPI Tahap |
|---|---|---|---|---|
| **1. Awareness** | IG / FB Ads → **CTWA** | Iklan edukasi modal Rp10rb memicu chat resmi (buka jendela gratis 72 jam bila dibalas `<24 jam`, `E13`) | Mengklik iklan & kirim pesan awal | *Click-to-Chat Rate* |
| **2. Discovery** | WhatsApp | Jawab keraguan legalitas OJK & modal kecil dari RAG `SimInvest Lab` | Klik *deep-link* instal & daftar | *App Install / Start-KYC Rate* |
| **3. Consideration** | App → WhatsApp | *Trust Handshake* `#4829`; pulihkan `kyc_stalled` & `25%` gagal data via *deep-link* | Unggah ulang dokumen di app | *KYC Completion & Recovery Rate* |
| **4. Purchase** | WhatsApp **Flows** → App | Triage `41%` pasif: panduan bank + **Opsi C** (`SimGoal` Rp10rb vs 1 lot LQ45) | *Top-up* RDN & transaksi ke-1 | *Approved-to-1st-Tx Rate* |
| **5. Post-Purchase** | WhatsApp + **WA Voice Call** | Konfirmasi order, edukasi siklus `T+2`, & **Voice Call CS** bila terkendala | Memantau portofolio / kontak CS | *Support Resolution Rate* |
| **6. Re-Engagement** | WhatsApp *(Opt-in)* | *Payday Snooze* 1×, DCA **`SimPlan`**, anti-*dormant* >90 hari, & **`Morning Call`** (*compliance-gated*) | Kembali bertransaksi berkala | *Repeat Tx / Opt-Out Rate* |

## 6.2 Strategi Adopsi Ganda & Peta Jalan Implementasi (*Phased Rollout*)

**Dua Jalur Adopsi:**
- **Akuisisi Baru (*CTWA Pre-Qualifier*):** Mengarahkan sebagian kampanye IG/FB Meta Ads langsung ke WhatsApp untuk menyaring niat sebelum instal—menghemat biaya kirim pesan sekaligus menyentuh kebocoran hulu (`100 → 9`).
- **Pemulihan Basis Data (*Win-Back*):** Mengirim *Utility Template* bertahap (khusus pengguna yang telah memberi *opt-in*) kepada antrean `KYC_REJECTED` (*fixable*) dan `APPROVED_NO_DEPOSIT`.

**Peta Jalan Implementasi (Pasca-Hackathon):**

| Fase & Estimasi | Aktivitas Utama | Kriteria Lanjut (*Stage Gate*) |
|---|---|---|
| **Fase 1: MVP & Compliance** *(Bulan 1)* | Susun RAG resmi `SimInvest Lab`, bangun *Cloud API + Flows + DLP* pada sandbox, *sign-off* Legal/Compliance atas templat & `Morning Call`. | Audit keamanan `PII = 0` & persetujuan Legal/OJK internal. |
| **Fase 2: Pilot A/B Test** *(Bulan 2–3)* | Uji coba 10–20% kohort baru ber-*opt-in* (50% Kontrol Non-AI vs 50% `SIMinvest Buddy`) selama 30 hari penuh. | `Δ` konversi menutup biaya variabel & *block rate* aman. |
| **Fase 3: Full Production** *(Bulan 4+)* | Integrasi *webhook* penuh CRM SIMinvest, *1-tap WA Voice Call CS*, & orkestrasi `SimPlan`/anti-*dormant* lintas segmen. | Volume instalasi melewati titik impas biaya tetap (Hal. 8). |

<!-- PAGE_BREAK -->

# 7. Business Impact (KPIs)

## 7.1 Audit Penyebut, Plafon Aritmetika & Rumus CAC Terkoreksi

Evaluasi dampak bisnis (`E21`: menaikkan *revenue* atau menekan *cost* brand) wajib memakai penyebut yang presisi—bukan asumsi persentase sembarangan. Dari kohort **`100` instalasi iklan (`Rp500.000`)** pada `P01 h.15` (`[Brief]` + audit `E10`):
- **Populasi *eligible* nyata = `5,75` orang** (`2` macet KYC + `1,75` gagal data *fixable* + `2` disetujui pasif bulat).
- **Plafon maksimum teoritis (`Δ_max`)** dengan asumsi rasio lanjutan baseline (`5/7` disetujui, `3/5` transaksi): `2×(5/7)×(3/5) + 1,75×(3/5) + 2` = **`3,907` tambahan transaksi** (CAC iklan minimum `Rp72.390`).
- **Rumus CAC efektif (satuan konsisten):** $\text{CAC}' = \frac{\text{Rp500.000} + C_{\text{int}}}{3 + \Delta}$ — intervensi **layak secara biaya akuisisi** apabila biaya per tambahan transactor lebih murah dari CAC iklan saat ini ($\frac{C_{\text{int}}}{\Delta} < \text{Rp166.667}$).

## 7.2 Sensitivitas Kohort 100 Instalasi & Titik Impas Biaya Tetap

| Skenario (`Δ` / 100 install)* | Total Transactor | CAC Iklan Saja | Penurunan CAC vs Baseline | Plafon Maks `C_int` / 100 install | Biaya Pesan WA** (incl. PPN 11%) |
|---|---:|---:|---:|---:|---:|
| Low / BR3 (`0,00`) | 3,00 | Rp166.667 | 0,0% | Rp0 | Rp4.553 – Rp14.969 |
| Konservatif (`+0,50`) | 3,50 | Rp142.857 | **-14,3%** | **Rp83.333** | Rp4.553 – Rp14.969 |
| Moderat (`+1,00`) | 4,00 | Rp125.000 | **-25,0%** | **Rp166.667** | Rp4.553 – Rp14.969 |
| Optimis (`+1,50` — 38% plafon) | 4,50 | Rp111.111 | **-33,3%** | **Rp250.000** | Rp4.553 – Rp14.969 |
| Plafon Teoritis (`+3,91`) | 6,91 | Rp72.390 | -56,6% | Rp651.190 | Rp4.553 – Rp14.969 |

*\*Seluruh baris adalah **analisis sensitivitas `[Simulasi]`**, bukan prediksi hasil. \*\*Tarif indikatif `[Eksternal-Snippet]` `E13` (cek visual tabel Meta Pricing sebelum PDF final): `5,75` orang × 2 Utility (`Rp356,65 × 1,11`) = **Rp4.553** hingga 4 Marketing (`Rp586,33 × 1,11`) = **Rp14.969**; **Rp0** di jendela 72 jam CTWA (token LLM terpisah).*

**Wawasan Utama (Amortisasi Biaya Tetap):** Karena biaya pesan WA sangat kecil dibanding plafon `C_int`, penentu titik impas sesungguhnya adalah **biaya tetap bulanan (`C_fixed`: BSP, cloud, amortisasi integrasi & CS)** dibagi volume instalasi bulanan. Dalam model dinamis `siminvest_cac_sensitivity_model.xlsx` (ilustrasi `C_fixed` Rp30 juta/bln & biaya variabel WA+LLM `Rp1.551`/eligible `[Simulasi]`):
- Pada `Δ = +0,50`: impas nilai akuisisi tercapai sekitar **±40.300 instalasi/bulan**.
- Pada `Δ = +1,00`: impas nilai akuisisi tercapai sekitar **±19.000 instalasi/bulan**.
- Pada `Δ = +1,50`: impas nilai akuisisi tercapai sekitar **±12.400 instalasi/bulan**.

*Batas klaim jujur:* Proposal ini **tidak mengklaim laba bersih/ROI tunai** sebelum brand mengonfirmasi tiga input internal: (1) komisi bersih per investor aktif 90 hari, (2) tingkat kanibalisasi (pendaftar yang tetap transaksi tanpa chat), dan (3) volume instalasi bulanan aktual.

<!-- PAGE_BREAK -->

## 7.3 Kamus KPI, Desain Pilot RCT A/B 30 Hari & Matriks Risiko

Evaluasi terkontrol **30 hari** mengacak pengguna ber-*opt-in* (50/50): **Kontrol (template WA statis + *deep-link*)** vs **Uji (`SIMinvest Buddy`)** untuk menguji **`H1–H4`** (Appendix B.5: alasan KYC spesifik, triage adaptif, rasa aman, & *delta* AI).

| Kategori | KPI / Guardrail | Formula / Denominator Unik | Jendela | Kriteria Sukses / *Stop-Loss* |
|---|---|---|---|---|
| **Primary 1** | *Bad-Data KYC Recovery Rate* | Resubmit disetujui ÷ Total `kyc_rejected` (*fixable*) | 14 hari | Uji > Kontrol (tutup biaya tambahan) |
| **Primary 2** | *First-Trade Activation Rate* | Transaksi ke-1 ÷ Total akun `rdn_active` baru | 30 hari | Uji > Kontrol secara signifikan |
| **Secondary** | *Effective CAC* & *Time to 1st Tx* | $(\text{Rp500rb}+C_{\text{int}}) \div (3+\Delta)$ & rata-rata hari | 30 hari | $C_{\text{int}}/\Delta < \text{Rp166.667}$ |
| **Guardrail 1** | Kebocoran PII tersimpan di chat/log | Insiden NIK/KTP/rekening tersimpan | Real-time | **WAJIB = `0`** *(>0 langsung pause)* |
| **Guardrail 2** | Pelanggaran saran saham / klaim pasti | Audit sampel acak 50 chat/minggu | Mingguan | **WAJIB = `0`** *(rollback prompt)* |
| **Guardrail 3** | *Opt-Out (`STOP`) / Block Rate* | Blokir/lapor spam ÷ User unik dijangkau | 30 hari | **Stop bila ≥3%** atau skor kualitas turun |

**Matriks Risiko & Mitigasi Utama:**

| Kategori | Risiko Utama | Mitigasi Terpasang |
|---|---|---|
| **Teknis** | Latensi/downtime API atau *webhook* ganda | `dedupe_key` idempoten, *fallback* ke *in-app*, & eskalasi CS otomatis |
| **Adopsi** | Kelelahan pesan (*spam fatigue*) / trauma penipuan | Kode Sesi `#4829`, *Payday Snooze* 1×, & `STOP` instan (`UU PDP`) |
| **Regulasi** | Blokir vertikal Finance / halusinasi saran efek | Arsitektur *Dual-Path*, RAG terkunci, DLP anti-PII, & *Anti-FOMO Guardrail* |
| **Bisnis** | Mayoritas 41% pasif ternyata *promo hunter* / tanpa dana | Pilot RCT mengukur retensi transaksi ke-2 (bukan sekadar Rp10rb sekali) |

## 7.4 Kesimpulan & Langkah Eksekusi (*Call to Action*)

`SIMinvest Buddy` menawarkan cara paling efisien untuk menutup kebocoran CAC Rp166.667 SIMinvest: memanfaatkan fitur pemula yang sudah dimiliki brand (`Rp10.000`, `SimGoal`, `SimInvest Lab`), menjemput pengguna di luar aplikasi melalui WhatsApp tanpa menduplikasi layanan *in-app*, serta menjaga kepatuhan penuh Meta, OJK, dan UU PDP.

**3 Langkah Konkret yang Direkomendasikan kepada Manajemen SIMinvest:**
1. **Validasi Input & Kepatuhan (Minggu 1–2):** Konfirmasi volume instalasi bulanan, kode penolakan KYC, status agen AI pada nomor SiMona (`E07`), serta *sign-off* tim Legal atas skrip `Morning Call` dan alur *Cloud API + Flows*.
2. **Eksekusi Demo MVP pada Phase 3 Hackathon Day (28–29 Jan 2027):** Hubungkan *dummy app* SIMinvest, *webhook* event, filter DLP, dan *dashboard* metrik ke API MBA/WA yang disediakan 1ENGAGE (`E23`).
3. **Peluncuran Pilot RCT 30 Hari (Pasca-Hackathon):** Aktifkan uji coba terbatas 10–20% kohort ber-*opt-in* dengan pemantauan harian tiga *stop-loss guardrail* sebelum skala penuh.

<!-- PAGE_BREAK -->

# 8. Appendix *(Di Luar Batas 8–10 Halaman Isi)*

## Appendix A — Daftar Pustaka & Status Sumber *(PIC Verifikasi: Orang 5)*

| ID | Sumber / Referensi | Status | Catatan Verifikasi |
|---|---|---|---|
| `P01` | Panitia 1ENGAGE × Meta, *Kick-Off Deck Martech Hackathon 2026* (25 hlm., h.3–25) | `[Brief]` | Sumber primer internal kompetisi |
| `E11` | WhatsApp for Business, *Business Policy*, `https://whatsappbusiness.com/policy/` | `[Fakta-V]` | Kutipan verbatim larangan PII (akses 25 Des 2026) |
| `E06–E07` | Meta for Developers, *Meta Business Agent Overview*, `https://developers.facebook.com/documentation/meta-business-agent/overview` | `[Fakta-V]` | Pengecualian Finance & batas 1 agen AI/nomor (akses 15 Des 2026) |
| `E12–E13` | Meta for Developers, *WhatsApp Flows* & *Pricing*, `https://developers.facebook.com/documentation/business-messaging/whatsapp/flows` & `.../pricing/` | `[Fakta-V URL]` | Cek visual rate card IDR sebelum PDF final |
| `E15` | PT Sinarmas Sekuritas, *SimInvest*, `https://siminvest.id/` | `[Fakta-V]` | Fitur Rp10rb, `SimGoal`, `SimCash`, `Morning Call`, `0887 5050 700` (25 Des 2026) |
| `E16` | KSEI (*Statistik Pasar Modal 2025/2026*), OJK–BPS (*SNLIK 2024*), APJII (*Penetrasi Internet*) | `[Eksternal-Snippet]` | Cantumkan PDF siaran pers resmi saat finalisasi |
| `E17, E25` | UU Pasar Modal No. 8/1995; POJK No. 5/POJK.04/2019; POJK No. 22/2023; POJK No. 8/2023 (APU-PPT & e-KYC) | `[Eksternal-Snippet]` | Cek nomor ayat di PDF JDIH OJK |
| `E29` | UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP) | `[Eksternal]` | Verifikasi pasal spesifik sebelum kutipan verbatim |
| `E26` | WhatsApp Business, *Bank Mandiri Customer Story* (37% konversi, +56% respons verifikasi) | `[Eksternal-Snippet]` | Benchmark eksternal; cari URL artikel penuh |
| `E19–E24, E28` | Klarifikasi resmi panitia (grup Admission 16–25 Des 2026) & Catch Up Meeting Tim DC4C (17 Des 2026) | `[Brief]` | Termasuk rekaman YouTube `qoyQVbIXThk` & `DaB6yg1c94M` |

## Appendix B — Template Log Riset Lapangan Tim DC4C (Tanpa PII) *(PIC: Orang 3 & Orang 4)*

*Lengkapi dari `reports/03-FIELD-KIT-TIM-SIMINVEST.md` sebelum ekspor PDF final (**Orang 3**: audit app, 50 ulasan, survei & wawancara `R01–R05`; **Orang 4**: tes live WA SiMona). Dilarang mencantumkan nama, nomor HP, email, atau tangkapan layar tanpa sensor.*

- **B.1 Audit Aplikasi SIMinvest & 3 Tes Live WA SiMona (`0887 5050 700`):** `[TEMPEL HASIL: jumlah layar registrasi/e-KYC, visibilitas SimGoal Rp10rb, waktu balas & isi balasan SiMona untuk 3 prompt]`
- **B.2 Koding 50 Ulasan Bintang 1–3 Terbaru:** `K1_EKYC_GAGAL: __% | K2_RDN_LAMA_BANK: __% | K3_LOGIN_BUG_LAG: __% | K4_BINGUNG_TRANSAKSI: __% | K5_CS_TRUST_LAIN: __%` *(catat tanggal ambil & bias sampel keluhan).*
- **B.3 Mini-Survei Google Form 5 Pertanyaan (`n = __`):** `[RINGKAS PROPORSI JAWABAN & METODE SAMPLING]`
- **B.4 Log Wawancara Netral (`R01–R05`):** `[ID | Tanggal | Profil/Tahap | Peristiwa | Kutipan Inti | Implikasi Desain — termasuk temuan kontra]`

### B.5 Pemetaan Nilai UX, 3 Skenario Profil & Hipotesis Uji (`H1–H4`) — Integrasi Orang 3

**Tabel 3 Kelompok Pengguna & Skenario Profil:**

| Kelompok / Profil | Latar Belakang & Tujuan | Hambatan Utama | Fokus Solusi | Prioritas |
|---|---|---|---|---|
| **Profil 1 — Tertahan/Gagal KYC** | Pemula pertama kali membuka akun; ingin verifikasi selesai. | Alasan penolakan kurang jelas, bingung perbaikan, ragu kanal luar app. | *KYC Rescue* + *deep-link* aman ke layar perbaikan. | **MVP** |
| **Profil 2 — Approved Belum Transaksi** | Akun baru disetujui; ingin mulai investasi pertama dengan aman. | Bingung *top-up* RDN, takut rugi/bingung produk, belum siap dana. | *First-Transaction Guidance* (triage 3 cabang + `SimGoal` Rp10rb). | **MVP** |
| **Profil 3 — Butuh Bantuan Lanjutan** | Investor yang sudah pernah transaksi & memantau portofolio. | Status transaksi belum jelas, kendala teknis, info fitur lanjutan. | Bantuan pasca-transaksi + eskalasi cepat ke CS. | Tahap Lanjutan |

**Tabel Validasi Nilai Pengguna (`SIMinvest Buddy`):**

| Kebutuhan Pengguna | Nilai `SIMinvest Buddy` | Cara Menguji Nilai |
|---|---|---|
| *"Saya tidak tahu alasan KYC gagal."* | Kode alasan spesifik, panduan koreksi, & *deep-link* ke aplikasi. | Apakah alasan & langkah perbaikan mudah dipahami? |
| *"Akun disetujui, belum tahu mulai dari mana."* | Triage singkat: bingung RDN, risiko/produk, atau belum siap dana. | Apakah bantuan relevan dan tidak menekan? |
| *"Saya ragu pesan WhatsApp ini resmi."* | Identitas resmi, Kode Sesi `#4829`, anti-scam reminder, & tautan resmi. | Apakah pengguna paham cara memverifikasi kanal? |
| *"Masalah saya tidak selesai oleh bot."* | *Handover* ke CS dengan ringkasan konteks non-PII + *WA Voice Call*. | Apakah mudah minta manusia tanpa ulang cerita? |

**Hipotesis Uji (`H1`–`H4`, diuji lewat `FR6` & Pilot RCT 30 Hari):**
- **`H1`:** Panduan KYC dengan alasan spesifik lebih mudah diikuti dibanding notifikasi umum.
- **`H2`:** Triage *approved-no-first-transaction* memberi bantuan lebih relevan dibanding pengingat seragam.
- **`H3`:** Identitas kanal resmi, larangan berbagi data sensitif, dan *handover* manusia meningkatkan kejelasan serta rasa aman.
- **`H4`:** Template statis mungkin cukup untuk masalah sederhana; nilai tambah AI harus dibuktikan pada percakapan bercabang.

<!-- PAGE_BREAK -->

## Appendix C — Mockup Lengkap 4 Skenario Percakapan WA & *WhatsApp Flow*

*(Rujukan penuh tersedia di `reports/02-PAKET2-BLUEPRINT-SOLUSI-SKRIP-DAN-DAMPAK.md` §3. Data fiktif ilustratif, tanpa PII asli.)*

1. **Skenario 1 — *Trust Handshake* `#4829`, Pemulihan KYC (`ERR_KTP_GLARE` + `ERR_BANK_NAME_MISMATCH`), *Edge Case*, & DLP Anti-NIK:**  
   - Utility Template mencocokkan `#4829` + pengingat anti-scam → User tanya *"nama rekening disingkat & mahasiswa tanpa NPWP"* → AI menjawab kontekstual (NPWP opsional mahasiswa; cek nama lengkap m-banking; tips foto KTP di kertas putih) → User coba kirim 16 digit NIK → **DLP memblokir instan & tidak menyimpan** → tombol **`[Buka Layar Perbaikan SIMinvest]`** → update antrean KSEI 1–3 hari kerja bursa.
2. **Skenario 2 — Aktivasi Pertama Rp10.000 (`WhatsApp Flow` 2 Layar + Opsi C + *Anti-FOMO* + Opsi A):**  
   - Layar 1 `flow_first_trade_triage`: pilih hambatan (bingung *top-up* / takut rugi / belum ada dana) + dropdown bank (`BCA/Mandiri/BRI/BNI/Sinarmas/BSI`). Layar 2: nominal belajar (`Rp10rb/Rp50rb/Rp100rb`).  
   - Cabang *Takut Rugi + BCA + Rp50rb*: panduan *top-up* m-BCA (tanpa nomor RDN di chat) + **Opsi C** (`SimGoal` mulai Rp10rb vs 1 lot `LQ45/IDX30`) → user minta *"saham yang naik tinggi hari ini"* → **tolak halus (*Anti-FOMO* & POJK 5/2019, 22/2023)** → tawarkan ringkasan **`Morning Call` resmi bertanggal + disclaimer** (*compliance-gated*) + *deep-link* ke `Stock Picks` / `SimGoal`.
3. **Skenario 3 — *Consented Payday Snooze* & Perintah `STOP`:**  
   - Pilih *"Belum ada dana dingin"* → *date-picker* tanggal gajian → 0 pesan sampai tanggal pilihan. Ketik `STOP` → pencabutan `opt_in` instan (`UU PDP`).
4. **Skenario 4 — *Smart Human Handoff* & 1-Tap WA Voice Call CS Bebas Pulsa:**  
   - Gagal validasi ≥2× atau `ERR_BANK_DORMANT` → stop otomasi → kirim ringkasan tiket non-PII ke agen CS SiMona → tampil tombol **`[📞 Telepon WA CS Gratis Tanpa Pulsa]`** & **`[💬 Live Chat Agen]`** (jam kerja bursa).

## Appendix D — Skema State Non-PII & Ringkasan Model Keuangan Excel

**Skema Database Minimal (Tanpa Dokumen Identitas / Teks Mentah Sensitif):**
- **`journey`:** `journey_id` (UUID), `wa_hash` (SHA-256), `session_code_hash`, `stage`, `last_error_code`, `preferred_bank`, `ab_arm` (`control`/`ai`), `opt_in_status`, `payday_reminder_date`, `fail_count`, `updated_at`.
- **`event`:** `event_id`, `journey_id`, `kind`, `dedupe_key` (unik), `at`.
- **`action`:** `action_id`, `journey_id`, `type` (`deeplink_kyc`, `deeplink_topup`, `deeplink_simgoal`, `handoff_voice`), `status`, `external_ref`, `created_at`.

**Workbook Pendukung Berumus Dinamis:** `reports/siminvest_cac_sensitivity_model.xlsx` (3 tab: `Inputs_Assumptions`, `Cohort_100_Sensitivity`, `Monthly_Scale_Pilot`). Rumus inti:
- Populasi *eligible* per 100 instalasi = `(9-7) + (0,25×7) + (5-3)` = **`5,75`**.
- Plafon `Δ_max` = `2×(5/7)×(3/5) + 1,75×(3/5) + 2` = **`3,9071`**.
- Titik impas instalasi/bulan = `C_fixed ÷ ((Δ × Rp166.667) - (5,75 × C_var)) × 100`.
