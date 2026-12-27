# Pembagian Tugas Proposal & Riset — Tim DC4C (`SIMinvest Buddy`)

**Kode Tim:** `SMH26-GZNX47` • **Institusi:** Universitas Negeri Semarang • **Use Case:** SIMinvest (`P01 h.15`)  
**Acuan Struktur Resmi (`P01 h.24`, `proposal/OUTLINE.md`, & `proposal/PROPOSAL-SIMINVEST-BUDDY.md`):**  
Cover + **Bab 1–7 (9 halaman isi A4)** + **Bab 8 Appendix (A–D, di luar batas halaman isi)**.

> **Catatan Penyelarasan Penomoran (Lama → Master Resmi `P01 h.24`):**
> - `3.2` & `3.3` lama digabung ke **`3.1` (3 Pilar Inti)** & **`3.2` (Sinergi *Out-of-App* vs *In-App* + Uji BR3)**.
> - `7.1` lama (*Implementation Roadmap*) berada di **`6.2` (*Phased Rollout* Fase 1–3)**.
> - `7.2` lama (*Risiko & Mitigasi*) berada di **`7.3` (Matriks Risiko: Teknis, Adopsi, Regulasi, Bisnis)**.
> - `8.1`–`8.3` lama (*KPI, Simulasi, Evaluasi Before vs After*) berada di **`7.1`, `7.2`, & `7.3`**.
> - `9.1`–`9.2` lama (*Rekomendasi Strategis & Immediate Next Steps*) berada di **`7.4` (Kesimpulan & *Call to Action*)**.

---

## Orang 1 — Business Strategy & Project Lead (Koordinator: **Dhifansa**)

**Fokus:** Masalah bisnis utama, strategi solusi, koherensi eksekutif, dan kesimpulan proposal.

| Poin Master (`Hal.`) | Tugas di `PROPOSAL-SIMINVEST-BUDDY.md` | Tugas Riset / Field Kit Pendukung |
|---|---|---|
| **Cover** | Verifikasi identitas resmi tim (`SMH26-GZNX47`) & kelengkapan nama 5 anggota | — |
| **Bab 1** *(Hal. 1)* | Executive Summary: konteks CAC Rp166.667, tesis solusi `SIMinvest Buddy`, 5 pagar kepatuhan, & permintaan Pilot 30 hari *(dulunya 1.1–1.3)* | — |
| **2.1** *(Hal. 2)* | Funnel Akuisisi SIMinvest & Populasi Bocor *High-Intent* (`100 → 3`, `5,75` *eligible*) | — |
| **2.2 (`M1`)** *(Hal. 2)* | Root Cause Analysis sisi produk #1: *KYC Failure & Data Quality Drop-off* (`25%` gagal data *fixable*) | Audit alur e-KYC app SIMinvest + koding 50 ulasan bintang 1–3 (`Appendix B.1` & `B.2`) |
| **3.1** *(Hal. 4)* | Konsep & Value Proposition Utama: Tiga Pilar Inti `SIMinvest Buddy` | — |
| **7.4** *(Hal. 9)* | Kesimpulan, Ringkasan Rekomendasi Strategis, & 3 Langkah Konkret (*Immediate Next Steps*) *(dulunya 9.1–9.2)* | *Sign-off* final seluruh tim untuk persiapan *Live Q&A* (`E28`) |

**Output:** Strategi bisnis, *Executive Summary*, dekomposisi funnel & masalah KYC, kesimpulan proposal, serta integrasi akhir seluruh bab.

---

## Orang 2 — AI, Technology & System Development (**Aghis**)

**Fokus:** Bagaimana solusi bekerja secara teknis, sinergi ekosistem, arsitektur sistem, dan kepatuhan AI/data.

| Poin Master (`Hal.`) | Tugas di `PROPOSAL-SIMINVEST-BUDDY.md` | Tugas Riset / Field Kit Pendukung |
|---|---|---|
| **3.1 & 3.2** *(Hal. 4)* | Mekanisme teknis fitur utama, tabel **Sinergi *Out-of-App* (`SIMinvest Buddy` / SiMona `0887 5050 700`) vs Ekosistem *In-App***, & Uji Anti-*AI-Washing* (BR3) *(dulunya 3.2–3.3)* | Tes live 3 prompt ke WA resmi SiMona (`0887 5050 700`) + benchmark teknis kompetitor (`Appendix B.1`) |
| **5.1** *(Hal. 6)* | Kapabilitas Resmi Meta & Arsitektur *Dual-Path* (MVP Sandbox Hackathon vs Produksi Finance RI Cloud API + WhatsApp Flows, `E06/E12`) | — |
| **5.2** *(Hal. 6)* | Pemetaan Komponen Ekosistem Sekuritas (Webhook non-PII, RAG `SimInvest Lab` + `Morning Call`, *Deep-Link* RDN, State DB) | — |
| **5.3** *(Hal. 6)* | Keamanan Data & Lima Pagar Kepatuhan Terintegrasi (DLP regex anti-NIK `E11`, POJK 8/2023, POJK 5/2019, POJK 22/2023, UU PDP) | — |
| **6.2** *(Hal. 7)* | *Implementation Roadmap* (*Phased Rollout* Fase 1–3 — aspek kesiapan teknis, RAG, & sandbox compliance) *(dulunya 7.1 teknis)* | — |
| **7.3** *(Hal. 9)* | Matriks Risiko & Mitigasi (baris **Teknis** & **Regulasi AI**) *(dulunya 7.2 teknis)* | — |
| **Appendix D** | Skema State Database Minimal Non-PII (`journey`, `event`, `action`) | — |

**Output:** Arsitektur sistem *Dual-Path*, rancangan *guardrail* AI/DLP, dokumentasi teknis integrasi sekuritas, dan skema *dummy/state database* non-PII.

---

## Orang 3 — Product Research & UX Design (**Ghani**)

**Fokus:** Validasi kebutuhan pengguna pemula, persona, alur pengalaman WhatsApp-ke-aplikasi, dan skenario percakapan.

| Poin Master (`Hal.`) | Tugas di `PROPOSAL-SIMINVEST-BUDDY.md` | Tugas Riset / Field Kit Pendukung |
|---|---|---|
| **2.2 (`M2–M3`)** *(Hal. 2)* | Validasi Masalah Pengguna (`41%` *Approved Pasif*, friksi istilah/`SimGoal` Rp10rb, & trauma scam WA) + pengisian **Slot Data Lapangan** | Wawancara netral `R01–R05` + sebar Google Form 5 pertanyaan anonim |
| **3.1** *(Hal. 4)* | Validasi *Value Proposition* dari sisi UX pengguna (*Trust Handshake `#4829`*, *First-Rp10k Flow* Opsi C `SimGoal`, *Anti-FOMO*) | Uji baca statis Skenario 1–2 (`FR6`) pada responden wawancara |
| **4.1** *(Hal. 5)* | Target Persona Utama (Raka, 23 thn) + pengisian **Slot Kutipan Anonim `R01–R05`** | — |
| **4.2** *(Hal. 5)* | *User Journey Blueprint* End-to-End di WhatsApp (6 langkah) | — |
| **4.3** *(Hal. 5)* | Protokol Eskalasi 3 Lapis (*Handover Rules* & **1-Tap WA Voice Call CS** bebas pulsa) | — |
| **Appendix B** | Kompilasi Dokumentasi Log Riset Lapangan Tim DC4C (`B.1`–`B.4`, **wajib 0 PII** / screenshot tersensor penuh) | Koordinator rekapan bukti lapangan seluruh tim |
| **Appendix C** | Mockup & 4 Skenario Percakapan WhatsApp + *WhatsApp Flow* 2 Layar | — |

**Output:** Hasil wawancara & mini-survei anonim, persona tervalidasi, *user journey blueprint*, aturan eskalasi CS, dan *mockup*/skrip percakapan WhatsApp.

---

## Orang 4 — Marketing, Customer Engagement & GTM (**Raja**)

**Fokus:** Akuisisi pengguna lintas kanal Meta, retensi interaksi tanpa spam, dan strategi peluncuran (*Go-To-Market*).

| Poin Master (`Hal.`) | Tugas di `PROPOSAL-SIMINVEST-BUDDY.md` | Tugas Riset / Field Kit Pendukung |
|---|---|---|
| **2.2 (`M4–M5`)** *(Hal. 2)* | Akar Masalah Kanal/Meta: *Channel Disconnect (Out-of-App vs In-App)* & *Generic One-Way Re-Engagement* | Audit visibilitas fitur pemula (`SimGoal`, `Morning Call`) & bukti resmi peringatan grup WA palsu SIMinvest |
| **3.1 & 3.2** *(Hal. 4)* | *Value Proposition* dari sisi pemasaran & keunggulan percakapan dua arah dibanding *push notification*/email satu arah | Tonton 2 rekaman mentorship panitia (`E24`) untuk penyelarasan istilah *engagement* 1ENGAGE × Meta |
| **6.1** *(Hal. 7)* | Pemetaan 6 Tahap *Customer Engagement Loop* (Awareness CTWA 72 jam → Re-Engagement `SimPlan`) | — |
| **6.2** *(Hal. 7)* | Strategi Adopsi Ganda (*CTWA Pre-Qualifier* & *Win-Back* ber-*opt-in*) + *Implementation Roadmap* (*Phased Rollout* Fase 1–3 aspek pemasaran) *(dulunya 6.2 & 7.1 pemasaran)* | — |
| **7.3** *(Hal. 9)* | Guardrail 3 (*Opt-Out `STOP` / Block Rate <3%*) & Matriks Risiko (baris **Adopsi**: *spam fatigue* & trauma penipuan) *(dulunya 7.2 adopsi)* | — |

**Output:** Strategi pemasaran CTWA & *win-back*, pemetaan 6-tahap *Customer Engagement Loop*, *GTM rollout roadmap*, dan mitigasi risiko adopsi.

---

## Orang 5 — Business Analyst & Financial Strategy (**Rafa**)

**Fokus:** Validasi ukuran pasar, pemodelan finansial CAC, kerangka eksperimen KPI, dan verifikasi referensi resmi.

| Poin Master (`Hal.`) | Tugas di `PROPOSAL-SIMINVEST-BUDDY.md` | Tugas Riset / Field Kit Pendukung |
|---|---|---|
| **Bab 1** *(Hal. 1)* | Validasi angka pada Tabel Indikator Utama (Baseline `[Brief]` vs Target Sensitivitas `[Simulasi]`) *(dulunya 1.3)* | — |
| **2.3** *(Hal. 3)* | *Market Opportunity* (*Bottom-Up Sizing* TAM/SAM/SOM), benchmark finansial WA (Bank Mandiri), & posisi kompetitif (Bibit/Stockbit/Ajaib) | Verifikasi PDF statistik resmi KSEI, SNLIK OJK–BPS, & APJII (`E16`) |
| **7.1** *(Hal. 8)* | Audit Penyebut (`5,75` *eligible*), Plafon Aritmetika (`Δ_max = 3,907`), & Rumus `CAC'` Terkoreksi *(dulunya 8.1)* | — |
| **7.2** *(Hal. 8)* | Simulasi Skenario Dampak Bisnis (Sensitivitas Kohort 100 Install), Amortisasi Biaya Tetap (`C_fixed`), & Batas Klaim Jujur ROI *(dulunya 8.2)* | Cek visual *rate card* IDR Meta WhatsApp Pricing (`E13`) & S&K tarif aplikasi SIMinvest |
| **7.3** *(Hal. 9)* | Kamus KPI (Primary, Secondary, Guardrail), Desain Evaluasi *Before vs After* (Pilot RCT A/B 30 Hari), & Matriks Risiko (baris **Bisnis**) *(dulunya 8.1, 8.3, & 7.2 bisnis)* | — |
| **Appendix A** | Daftar Pustaka, Status Verifikasi Sumber (`[Brief]`, `[Fakta-V]`, `[Eksternal-Snippet]`, `[Simulasi]`), & Referensi Regulasi (`E06`–`E29`) | Cek nomor pasal/ayat PDF JDIH OJK & UU PDP (`E17, E25, E29`) |
| **Appendix D** | Asumsi Perhitungan KPI & Ringkasan Model Keuangan Excel (`reports/siminvest_cac_sensitivity_model.xlsx`) | — |

**Output:** *Market sizing* TAM/SAM/SOM, model sensitivitas CAC & titik impas Excel, kerangka KPI & desain Pilot A/B Test, serta daftar pustaka terverifikasi.

---

## Ringkasan Peta Kepemilikan Bab (`PROPOSAL-SIMINVEST-BUDDY.md`)

| Bagian Proposal Resmi (`P01 h.24`) | Halaman Target | PIC Utama | Kontributor Pendukung |
|---|---|---|---|
| **Cover** | Luar isi | **Dhifansa** | Seluruh anggota (nama lengkap) |
| **1. Executive Summary** | Hal. 1 | **Dhifansa** | **Rafa** (tabel metrik & CAC) |
| **2. Problem Statement & Market Opportunity** (`2.1`–`2.3`) | Hal. 2–3 | **Dhifansa** (`2.1`, `M1`), **Ghani** (`M2–M3`), **Raja** (`M4–M5`), **Rafa** (`2.3`) | Kompilasi data lapangan di `2.2` |
| **3. Strategic Solution: The Meta Business Agent** (`3.1`–`3.2`) | Hal. 4 | **Dhifansa** (`3.1`) & **Aghis** (`3.2`) | **Ghani** (UX) & **Raja** (positioning) |
| **4. Target Persona & User Journey Blueprint** (`4.1`–`4.3`) | Hal. 5 | **Ghani** | **Aghis** (logika *deep-link* & *handoff*) |
| **5. Technical Feasibility & Ecosystem Architecture** (`5.1`–`5.3`) | Hal. 6 | **Aghis** | **Rafa** (rujukan pasal OJK/UU PDP) |
| **6. Seamless GTM & Customer Journey** (`6.1`–`6.2`) | Hal. 7 | **Raja** | **Aghis** (tahapan teknis Fase 1–3) |
| **7. Business Impact (KPIs), Risk & Conclusion** (`7.1`–`7.4`) | Hal. 8–9 | **Rafa** (`7.1`–`7.3`) & **Dhifansa** (`7.4`) | **Aghis** & **Raja** (risiko teknis & adopsi di `7.3`) |
| **8. Appendix (`A`–`D`)** | Luar isi | **Rafa** (`A`, `D-Excel`), **Ghani** (`B`, `C`), **Aghis** (`D-DB`) | **Dhifansa** (`B.1–B.2`) |
