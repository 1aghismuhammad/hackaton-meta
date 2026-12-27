# Draft Proposal Bagian 1 — Business Strategy & Project Lead (**Dhifansa**)

**Tim:** `DC4C` (`SMH26-GZNX47`, Universitas Negeri Semarang) • **Use Case:** SIMinvest — PT Sinarmas Sekuritas (`P01 h.15`)  
**Cakupan Bagian (selaras `proposal/pembagian proposal.md` & `P01 h.24`):**
- **Cover** (Identitas Resmi Tim & Susunan Anggota)
- **Bab 1 — Executive Summary** *(Target: Halaman 1)*
- **Bab 2.1 — Funnel Akuisisi SIMinvest & Populasi Bocor *High-Intent*** *(Target: Halaman 2 atas)*
- **Bab 2.2 (`M1`) — Root Cause Analysis: *KYC Failure & Data Quality Drop-off*** *(Target: Halaman 2 bawah)*
- **Bab 3.1 — Konsep & Value Proposition Utama: Tiga Pilar Inti `SIMinvest Buddy`** *(Target: Halaman 4 atas)*
- **Bab 7.4 — Kesimpulan, Rekomendasi Strategis & *Immediate Next Steps*** *(Target: Halaman 9 bawah)*
- **Lampiran Kerja Dhifansa** — Template pengisian `Appendix B.1` (Audit App) & `B.2` (Koding 50 Ulasan Bintang 1–3)

*Standar integritas (`DESIGN.md` & `BR1`–`BR2`): Seluruh klaim diberi label `[Brief]`, `[Fakta-V]`, `[Eksternal-Snippet]`, atau `[Simulasi]`. Tidak ada data responden fiktif maupun PII.*

---

## [COVER — Di Luar Hitungan 9 Halaman Isi]

# Martech Hackathon 2026 — 1ENGAGE × Meta

## Proposal Bisnis — Use Case: SIMinvest (PT Sinarmas Sekuritas)

### **SIMinvest Buddy**
**Optimalisasi Funnel Onboarding, Pemulihan KYC & Aktivasi Transaksi Pertama melalui Meta Business Agent di WhatsApp**

*Solusi Pendampingan Out-of-App Berbasis Kepercayaan, Kepatuhan OJK & UU PDP untuk Menekan CAC dan Kebocoran Transaksi Pertama Investor Pemula*

| Identitas Resmi | Detail |
|---|---|
| **Nama Tim** | **DC4C** |
| **Kode Tim** | **SMH26-GZNX47** |
| **Institusi** | **Universitas Negeri Semarang** |
| **Use Case Resmi** | **SIMinvest** — PT Sinarmas Sekuritas *(Assignment 17 Des 2026)* |
| **Nama File Final** | `SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest.pdf` |
| **Tanggal Pengumpulan** | `[ISI TANGGAL SUBMIT — Target Internal: 30 Des 2026; Batas Resmi: 31 Des 2026, 23.59 WIB]` |

**Susunan Anggota Tim (Lengkapi Nama Lengkap Resmi Sebelum Ekspor PDF):**
1. `[Nama Lengkap — Dhifansa]` — Business Strategy & Project Lead *(Koordinator; Funnel & KYC Rescue)*
2. `[Nama Lengkap — Aghis]` — AI, Technology & System Development *(Arsitektur Dual-Path, Sinergi SiMona & Kepatuhan AI)*
3. `[Nama Lengkap — Ghani]` — Product Research & UX Design *(Riset Pengguna, Persona, User Journey & Skrip WA)*
4. `[Nama Lengkap — Raja]` — Marketing, Customer Engagement & GTM *(6-Stage Engagement Loop, CTWA & Strategi Adopsi)*
5. `[Nama Lengkap — Rafa]` — Business Analyst & Financial Strategy *(Market Sizing, Model Sensitivitas CAC & Kerangka KPI)*

---

## [HALAMAN 1] 1. Executive Summary

### Konteks & Masalah Utama
**Tantangan pertumbuhan SIMinvest bukan sekadar volume instalasi iklan, melainkan kebocoran 97 dari 100 pendaftar berbayar sebelum mencapai transaksi pertama.** Berdasarkan data brief kompetisi (`P01 h.15` `[Brief]`, `E03`–`E04`), belanja iklan sebesar **Rp500.000 per 100 instalasi** (`Rp5.000/install`) hanya mengonversi **3 pengguna bertransaksi pertama**, sehingga biaya akuisisi (**CAC**) melonjak ke **Rp166.667 per transactor**. Kebocoran paling mahal justru terjadi setelah pengguna menunjukkan niat tinggi dengan memulai pendaftaran (9 orang): **2 orang macet di tengah e-KYC**, **25% dari 7 pendaftar yang menyelesaikan KYC (1,75 orang) ditolak akibat kesalahan data yang dapat diperbaiki**, dan **41% pengguna yang sudah disetujui (2 orang bulat)** berhenti tanpa pernah melakukan transaksi pertama. Menambah anggaran iklan tanpa menambal tiga titik bocor ini hanya melipatgandakan pemborosan biaya akuisisi.

### Solusi Strategis: `SIMinvest Buddy`
Kami mengusulkan **`SIMinvest Buddy`**, sebuah **Meta Business Agent** di WhatsApp yang meningkatkan kanal resmi *out-of-app* PT Sinarmas Sekuritas—**SiMona (`0887 5050 700`)** (`[Fakta-V]` `E15`)—dari layanan pelanggan reaktif menjadi pendamping *onboarding*, pemulihan KYC (*KYC rescue*), dan aktivasi transaksi pertama secara proaktif. Alih-alih menduplikasi fitur aplikasi, `SIMinvest Buddy` bekerja **komplementer** dengan ekosistem *in-app* SIMinvest (`SimGoal`, `SimCash`, `SimPlan`, `SimInvest Lab`, `Morning Call`, `Stock Picks`) melalui tiga pilar: *(1) Trust-by-Design Handshake* ber-Kode Sesi 4-digit (`#4829`) untuk mengatasi trauma penipuan WA (`E14`), *(2) KYC Rescue Zero-PII* berbasis kode error spesifik dengan *1-tap deep-link* ke layar perbaikan, dan *(3) First-Rp10k Activation Ladder* melalui *WhatsApp Flows* serta eskalasi **1-tap WhatsApp Voice Call CS bebas pulsa** (`E24`).

### Dampak Bisnis, Kesiapan Regulasi & Keputusan yang Diminta
Agar siap diterapkan di sektor pasar modal Indonesia tanpa risiko pemblokiran platform maupun sanksi hukum, `SIMinvest Buddy` dibangun di atas **lima pagar kepatuhan**: (1) arsitektur *Dual-Path* (sandbox MBA pada Hackathon Day vs produksi resmi **WhatsApp Cloud API + WhatsApp Flows** bagi vertikal Finance, `E06/E12/E22`), (2) larangan total berbagi PII di chat melalui filter DLP (`E11`), (3) *e-KYC* & penyimpanan dokumen tetap 100% di sistem resmi SIMinvest (`POJK 8/2023`, `E25`), (4) larangan saran saham mandiri & *Anti-FOMO Guardrail* (`POJK 5/2019` & `22/2023`, `E17`), serta (5) mekanisme *opt-in/opt-out* (`STOP`) sesuai **UU PDP No. 27/2022** (`E29`).

| Indikator Utama *(Divalidasi bersama Rafa)* | Baseline `[Brief]` | Ilustrasi Sensitivitas `[Simulasi]` | Makna Strategis bagi Brand |
|---|---|---|---|
| Populasi *eligible* intervensi | **5,75 orang** / 100 install | **63,9%** dari pendaftar KYC (`5,75 / 9`) | Intervensi fokus pada pendaftar *high-intent* |
| Tambahan transactor (`Δ`) | 3,00 user / 100 install | **+0,50 s.d. +1,50 user** *(bukan prediksi)* | Plafon aritmetika teoritis: `Δ_max = +3,91` (`E10`) |
| CAC iklan per transactor | **Rp166.667** | **Rp142.857 – Rp111.111** (-14,3% s.d. -33,3%) | Biaya pesan WA murni hanya Rp4.553–Rp14.969 (`E13`) |

**Keputusan yang Diminta:** Menyetujui pelaksanaan **Pilot A/B Test terkontrol selama 30 hari** terhadap 10–20% kohort baru ber-*opt-in* (membandingkan `SIMinvest Buddy` melawan kelompok kontrol notifikasi statis non-AI), dengan syarat berhenti ketat (*stop-loss*): `PII tersimpan = 0`, pelanggaran nasihat efek OJK = `0`, dan *block/opt-out rate* `< 3%`.

---

## [HALAMAN 2] 2. Problem Statement & Market Opportunity *(Bagian Dhifansa: 2.1 & 2.2-M1)*

### 2.1 Funnel Akuisisi SIMinvest & Populasi Bocor *High-Intent*

Dari setiap **Rp500.000** belanja iklan digital SIMinvest (`100` instalasi @ `Rp5.000/install`), hanya **9 pengguna** yang melewati saringan hulu dan memutuskan memulai verifikasi identitas (e-KYC). Namun, **63,9% dari pendaftar berniat tinggi tersebut (`5,75` dari `9` orang)** gugur di tiga titik kritis sebelum menghasilkan transaksi pertama (`P01 h.15` `[Brief]`; audit penyebut `E10`).

| Tahap Funnel (per 100 Instalasi) | Volume `[Brief]` | Rasio Lolos Tahap | Kebocoran & Sifat Masalah | Status Intervensi `SIMinvest Buddy` |
|---|---:|---:|---|---|
| Instalasi iklan (`Rp5.000/install`) | 100 | 100% | — | Hulu opsional via *Click-to-WhatsApp Ads* |
| Membuka beranda aplikasi | 42 | 42,0% | -58 orang (browsing awal) | Edukasi modal Rp10rb & legalitas OJK |
| Memulai proses e-KYC | 9 | 21,4% | -33 orang (belum siap daftar) | ***Trust Handshake*** (opt-in WA + Kode Sesi `#4829`) |
| Menyelesaikan pengisian KYC | 7 | 77,8% | **-2,00 orang (macet tengah jalan)** | **Target 1:** *Abandoned KYC Rescue* (>2–6 jam) |
| Disetujui / RDN aktif | 5 | 71,4% | **1,75 gagal *fixable*** *(25% × 7)* | **Target 2:** *Bad-Data KYC Recovery* (berbasis kode error) |
| Transaksi pertama selesai | **3** | 60,0% | **-2,00 orang** *(bulat 40%; brief: 41%)* | **Target 3:** *First-Rp10k Activation Ladder* (`SimGoal`) |

**Implikasi Bisnis:** Jika biaya iklan `Rp500.000` dibebankan pada 3 pengguna yang bertransaksi, SIMinvest menanggung **CAC Rp166.667**. Secara ekonomi akuisisi, menyelamatkan sebagian kecil dari **5,75 pendaftar *high-intent*** yang sudah berada di ambang aktivasi jauh lebih efisien daripada membeli ratusan instalasi iklan baru yang 91%-nya tidak pernah memulai KYC. *(Catatan transparansi data `E09`: kolom Product pada slide brief `P01 h.15` terdeteksi identik dengan slide Multifinance `P01 h.14`; oleh karena itu seluruh analisis ini berpegang ketat pada Profile, Customer, dan Pain Points SIMinvest serta verifikasi primer `siminvest.id` `E15`.)*

### 2.2 Dekomposisi Akar Masalah ("3 SIMinvest + 2 Meta/Kanal") — *Fokus Dhifansa: M1*

Tim DC4C memetakan lima akar masalah yang saling terhubung—tiga berasal dari friksi produk/pengguna SIMinvest (`M1`–`M3`) dan dua dari keterputusan kanal komunikasi/Meta (`M4`–`M5`). Pada sisi hulu pendaftaran (**M1 — *KYC Failure & Data Quality Drop-off***), kebocoran **2 orang macet KYC** dan **25% KYC selesai yang gagal data (1,75 orang)** dipicu oleh tiga hambatan operasional berulang (`[Eksternal-Snippet]` `E27`):

1. **Kegagalan Teknis Dokumen & Biometrik:** Foto e-KTP buram, memantulkan cahaya (*glare*), atau terpotong, serta kegagalan *liveness check* akibat pencahayaan/jaringan yang tidak diberi panduan perbaikan kontekstual.
2. **Ketidakcocokan Data Bank Mitra & RDN:** Perbedaan satu huruf atau singkatan antara nama pada e-KTP dengan buku tabungan/m-banking, serta rekening bank pencairan yang berstatus *dormant* sehingga menghambat pembukaan RDN di KSEI/bank mitra.
3. **Kebuntuan *Edge Case* Demografi Gen Z:** Calon investor mahasiswa/pekerja pemula sering berhenti di tengah formulir saat menemui kolom NPWP, status pekerjaan, atau masa tunggu verifikasi KSEI (1–3 hari kerja bursa) karena tidak ada kanal cepat untuk bertanya tanpa harus menghubungi hotline berpulsa `(021) 150 555`.

*(Poin `M2`–`M3` dilanjutkan oleh **Ghani** dan `M4`–`M5` oleh **Raja**, diikuti ringkasan hasil lapangan pada slot di bawah ini.)*

> **`[SLOT DATA LAPANGAN M1 — Diisi Dhifansa Usai Audit App & 50 Ulasan]`**  
> *Ringkas 2 kalimat fakta terukur: (a) hasil audit layar registrasi/e-KYC aplikasi SIMinvest (jumlah langkah, ada/tidaknya opsi opt-in WA & panduan anti-silau KTP), dan (b) proporsi keluhan KYC/RDN (`K1_EKYC_GAGAL` + `K2_RDN_LAMA_BANK`) dari koding 50 ulasan bintang 1–3 terbaru (catat tanggal pengambilan & bias sampel keluhan).*

---

## [HALAMAN 4] 3. Strategic Solution: The Meta Business Agent (`SIMinvest Buddy`) *(Bagian Dhifansa: 3.1)*

### 3.1 Konsep & Value Proposition Utama: Tiga Pilar Inti `SIMinvest Buddy`

**Proposisi Nilai Inti:** Bagi investor pemula Gen Z/Milenial SIMinvest yang terhambat pada kegagalan data KYC dan kebingungan transaksi pertama, **`SIMinvest Buddy`** mengubah kanal WhatsApp resmi **SiMona (`0887 5050 700`)** menjadi *concierge* proaktif yang memandu pengguna menyelesaikan hambatan secara personal, aman tanpa mengirim data pribadi di chat, dan langsung mengarahkan ke aksi spesifik di dalam aplikasi SIMinvest.

Berbeda dari *chatbot* FAQ pasif atau pengingat satu arah, `SIMinvest Buddy` beroperasi melalui **tiga pilar terintegrasi**:

1. **Pilar 1 — *Trust-by-Design Handshake* (Jaminan Anti-Scam sejak Awal)**  
   Untuk mematahkan kekhawatiran pengguna terhadap maraknya grup WA/Telegram penipuan mengatasnamakan SIMinvest (`E14`), pengguna memberikan persetujuan (*opt-in*) pembaruan WhatsApp langsung di dalam aplikasi saat memulai e-KYC dan menerima **Kode Sesi 4-digit unik** (contoh: `#4829`). Setiap pesan proaktif pertama dari SiMona wajib menampilkan kode sesi tersebut beserta pernyataan tegas bahwa SIMinvest **tidak pernah meminta foto KTP, kode OTP, PIN, maupun transfer ke rekening pribadi**.
2. **Pilar 2 — *KYC Rescue Assistant* (Pemulihan Berbasis Kode Error & *Zero-PII Deep-Link*)**  
   Saat sistem mendeteksi pendaftaran berhenti (`kyc_stalled` >2–6 jam) atau ditolak karena data dapat diperbaiki (`kyc_rejected` dengan kode spesifik seperti `ERR_KTP_GLARE`, `ERR_BANK_NAME_MISMATCH`, `ERR_BANK_DORMANT`, atau `ERR_NPWP_MISSING`), `SIMinvest Buddy` menerjemahkan kode teknis menjadi instruksi praktis berbahasa awam dan menjawab *edge case* (misalnya status opsional NPWP bagi mahasiswa). Jika pengguna tanpa sengaja mengetikkan 16 digit NIK atau mengirim foto identitas, **filter DLP otomatis memblokir dan tidak menyimpan data tersebut** (`E11`), lalu menyajikan **1-tap *deep-link*** yang membuka langsung layar perbaikan di aplikasi tanpa mengulang formulir dari awal.
3. **Pilar 3 — *First-Rp10k Activation Ladder* (*WhatsApp Flows*, Opsi C `SimGoal` & Opsi A `Morning Call`)**  
   Bagi **41% pengguna yang RDN-nya sudah aktif tetapi belum bertransaksi** (`E04`), pada H+1/H+3/H+7 agen mengirim *WhatsApp Flow* 2 layar (durasi ~10 detik) untuk memilah tiga hambatan nyata:
   - *Bingung cara isi saldo:* menyajikan panduan *top-up* RDN spesifik sesuai bank utama pengguna (tanpa menampilkan nomor RDN utuh di chat).
   - *Takut rugi / bingung memilih produk:* menjalankan **Opsi C (*Budget-to-Fact*)** yang membandingkan fakta objektif **Reksa Dana Pasar Uang / `SimGoal` mulai Rp10.000** (`[Fakta-V]` `E15`) terhadap kisaran harga 1 lot saham indeks likuid (`LQ45/IDX30`), disertai mikro-edukasi istilah (`lot`, `bid/offer`, siklus `T+2`). Bagi peminat saham, **Opsi A** *(compliance-gated)* merangkum poin faktual **`Morning Call: Daily Market Update`** resmi bertanggal dengan disclaimer OJK—dan secara tegas **menolak menampilkan daftar *Top Gainers* harian (*Anti-FOMO Guardrail*)**.
   - *Belum memiliki dana dingin:* menawarkan ***Payday Snooze* 1× berizin** sesuai tanggal gajian pilihan pengguna, atau pencabutan izin instan via perintah **`STOP`** (`UU PDP 27/2022`).

| Hambatan Funnel (`P01 h.15`) | Kelemahan Proses Saat Ini | Nilai Tambah Konkret `SIMinvest Buddy` | Dampak yang Ditargetkan |
|---|---|---|---|
| Trauma scam WA (`E14`) | Pesan proaktif mudah dicurigai / diblokir | *Opt-in in-app* + Kode Sesi `#4829` + *Zero-PII* | Kepercayaan kanal terjaga, *block rate* < 3% |
| KYC macet (`2/9`) & gagal data (`25%`) | Notifikasi umum tanpa solusi *edge case* | Diagnosa kode error + Q&A + *1-tap deep-link* | Memulihkan pendaftar *high-intent* tanpa ulang form |
| `41%` RDN aktif pasif | Fitur Rp10rb & `SimGoal` tersembunyi di app | *WA Flow* triage + panduan bank + `SimGoal` Rp10rb | Memecah *analysis paralysis* & menekan CAC |

*(Dilanjutkan oleh **Aghis** pada **Bab 3.2**: Tabel Sinergi Out-of-App vs In-App SIMinvest & Uji Anti-AI-Washing BR3.)*

---

## [HALAMAN 9] 7.4 Kesimpulan & Langkah Eksekusi (*Call to Action*) *(Bagian Dhifansa)*

### Ringkasan Rekomendasi Strategis
**`SIMinvest Buddy` merupakan jalur paling efisien, realistis, dan patuh regulasi untuk menekan CAC SIMinvest dari Rp166.667.** Alih-alih membangun produk investasi baru atau menaikkan belanja iklan pada funnel yang bocor, solusi ini mengoptimalkan tiga aset yang sudah dimiliki PT Sinarmas Sekuritas—kanal WhatsApp resmi **SiMona (`0887 5050 700`)**, fitur pemula **Rp10.000 / `SimGoal` / `SimInvest Lab`**, dan riset resmi **`Morning Call`**—untuk menjemput **5,75 pendaftar *high-intent*** per 100 instalasi di luar aplikasi.

Dengan **arsitektur *Dual-Path*** (sandbox MBA di Phase 3 Hackathon Day dan **Cloud API + WhatsApp Flows** untuk produksi sektor Finance RI) serta **lima pagar kepatuhan** (Meta Zero-PII, POJK 8/2023, POJK 5/2019, POJK 22/2023, dan UU PDP 27/2022), `SIMinvest Buddy` menjaga keamanan nasabah sekaligus menciptakan dampak bisnis terukur: biaya pesan WA hanya Rp4.553–Rp14.969 per 100 instalasi dibandingkan potensi penghematan CAC Rp23.810–Rp55.556 per transactor pada skenario sensitivitas `+0,50` hingga `+1,50` transaksi tambahan (`[Simulasi]`).

### *Immediate Next Steps* (3 Langkah Konkret bagi Manajemen SIMinvest)
1. **Validasi Parameter Internal & *Compliance Sign-Off* (Minggu 1–2):** Mengonfirmasi empat data internal yang belum tersedia di brief—(a) volume instalasi bulanan aktual untuk memetakan titik impas biaya tetap, (b) daftar kode penolakan e-KYC terbanyak, (c) status agen AI eksisting pada nomor SiMona (`E07`), serta (d) persetujuan tim Legal/Compliance atas templat pesan, skrip `Morning Call`, dan alur produksi *Cloud API + Flows*.
2. **Eksekusi Demo MVP pada Phase 3 Hackathon Day (28–29 Januari 2027):** Menghubungkan *dummy app* SIMinvest, *webhook* status KYC/RDN sintetis, filter DLP anti-PII, *WhatsApp Flow* aktivasi Rp10.000, dan *dashboard* KPI langsung ke API MBA/WhatsApp yang difasilitasi 1ENGAGE (`E23`).
3. **Peluncuran Pilot RCT A/B Test 30 Hari (Pasca-Hackathon):** Menjalankan uji coba terkontrol pada 10–20% kohort pendaftar baru ber-*opt-in* (50% Kontrol Non-AI vs 50% `SIMinvest Buddy`) dengan pemantauan harian tiga *stop-loss guardrail* (`PII = 0`, pelanggaran OJK = `0`, *block rate* `< 3%`) sebagai dasar keputusan berbasis data sebelum *scale-up* penuh.

---

## Lampiran Kerja Dhifansa — Checklist Field Kit (`Appendix B.1` & `B.2`) & Koordinasi Tim

*(Bagian ini **tidak** ikut dicetak ke 9 halaman isi; digunakan Dhifansa untuk melengkapi data lapangan `M1` dan mengoordinasikan integrasi final sebelum **freeze v1 pada 28 Des 2026**.)*

### 1. Template Audit Alur e-KYC App SIMinvest (Untuk `Appendix B.1` — Tanpa PII)
- **Tanggal audit:** `[2026-12-27 / 28]` • **Versi aplikasi & OS:** `[Android / iOS v...]`
- **Jumlah layar dari buka app → selesai formulir e-KYC:** `[__ layar]`
- **Opsi *opt-in* notifikasi WhatsApp saat registrasi:** `[Ada / Tidak ada — catat di layar ke-...]`
- **Panduan foto e-KTP & *liveness*:** `[Ada petunjuk anti-silau? Pesan error saat gagal seperti apa?]`
- **Catatan sensor:** Pastikan seluruh tangkapan layar menyensor penuh nama, email, nomor HP, NIK, dan nomor rekening.

### 2. Template Koding 50 Ulasan Bintang 1–3 Terbaru Play Store / App Store (Untuk `Appendix B.2`)
- **Tanggal ambil & sumber:** `[2026-12-27, Google Play Store / App Store, sort: Terbaru, filter: Bintang 1–3, n = 50]`

| Kode Kategori | Definisi Keluhan | Jumlah (`n`) | Persentase (`%`) | Contoh Parafrase Anonim *(Tanpa Username)* |
|---|---|---:|---:|---|
| `K1_EKYC_GAGAL` | Foto e-KTP, *liveness*, NIK/Dukcapil, NPWP gagal/ditolak | `[__]` | `[__%]` | `[Isi ringkasan]` |
| `K2_RDN_LAMA_BANK` | RDN lama aktif, nama bank beda, rekening *dormant* | `[__]` | `[__%]` | `[Isi ringkasan]` |
| `K3_LOGIN_BUG_LAG` | *Lag*, susah login, OTP lambat, *crash* jam bursa | `[__]` | `[__%]` | `[Isi ringkasan]` |
| `K4_BINGUNG_TRANSAKSI` | Bingung *top-up* RDN, bingung beli/jual, tarik dana | `[__]` | `[__%]` | `[Isi ringkasan]` |
| `K5_CS_TRUST_LAIN` | Respon CS lambat, khawatir keamanan/scam, lain-lain | `[__]` | `[__%]` | `[Isi ringkasan]` |
| **Total** | *Catatan bias: ulasan bintang 1–3 merepresentasikan pengguna yang mengeluh, bukan prevalensi seluruh basis user.* | **50** | **100%** | — |

### 3. Checklist Koordinator Sebelum *Freeze v1* (28 Des 2026)
- [ ] Kumpulkan **nama lengkap resmi** ke-5 anggota (Dhifansa, Aghis, Ghani, Raja, Rafa) untuk Cover.
- [ ] Gabungkan hasil `B.1–B.2` (Dhifansa & Aghis) + `B.3–B.4` (Ghani) ke slot `[DATA LAPANGAN]` di `2.2`, `4.1`, dan `Appendix B`.
- [ ] Pastikan hasil cek visual *rate card* IDR Meta Pricing (`E13`) & PDF KSEI/OJK dari Rafa masuk ke `7.2` dan `Appendix A`.
- [ ] Cek jumlah halaman render aktual di `.docx` (**tepat 8–10 halaman isi**, target **9 halaman** di luar Cover & Appendix) dan ukuran PDF **≤ 10 MB**.
