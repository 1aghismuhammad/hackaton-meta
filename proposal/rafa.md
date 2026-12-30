

| DRAFT PROPOSAL BAGIAN 5  •  SIMINVEST BUDDY Business Analyst & Financial Strategy (Rafa) Tim: DC4C (SMH26-GZNX47, Universitas Negeri Semarang)  •  Use Case: SIMinvest — PT Sinarmas Sekuritas (P01 h.15) PIC: Orang 5 — Rafa (Business Analyst & Financial Strategy)  •  Tanggal Pembaruan: 29 Desember 2026 (WIB) |
| :---- |

 

| Catatan Penyelarasan Penomoran (Daftar Tugas Lama → Struktur Resmi P01 h.24) • 1.3 lama → Bab 1 (Tabel Indikator Utama) (Hal. 1\) • 2.3 → 2.3 (Market Opportunity) (Hal. 3\) • 8.1 lama → 7.1 (Audit Penyebut, Rumus CAC', & Kerangka KPI) (Hal. 8\) • 8.2 lama → 7.2 (Simulasi Skenario Dampak Bisnis & Titik Impas) (Hal. 8\) • 8.3 lama → 7.3 (Metodologi Evaluasi Before vs After — Pilot RCT A/B 30 Hari) (Hal. 9\) • 7.2 lama (bisnis) → 7.3 (Matriks Risiko Bisnis & Mitigasi) (Hal. 9\) • Appendix A (Daftar Pustaka & Referensi Resmi) & Appendix D (Asumsi Perhitungan KPI & Ringkasan Model Excel) (di luar batas 9 halaman isi). |
| :---- |

 

*Standar integritas (\`DESIGN.md\` & \`BR1\`–\`BR2\`): Seluruh klaim diberi label \`\[Brief\]\` (data panitia), \`\[Fakta-V\]\` (terverifikasi sumber primer), \`\[Eksternal-Snippet\]\` (ringkasan web resmi), atau \`\[Simulasi\]\` (model parametrik, bukan laba bersih/prediksi).*

**\[HALAMAN 1\] 1.3 (Master: Bab 1\) — Validasi Target Dampak Bisnis (Tabel Indikator Utama)**

Untuk menjaga koherensi antara *Executive Summary* (Bab 1) dan simulasi keuangan (Bab 7), seluruh angka pada tabel ringkasan telah direkonsiliasi langsung dengan workbook berumus hidup reports/siminvest\_cac\_sensitivity\_model.xlsx:

| Indikator Utama | Baseline \[Brief\] | Ilustrasi Target Sensitivitas \[Simulasi\] | Dampak Strategis & Catatan Audit |
| :---- | :---- | :---- | :---- |
| **Populasi \*eligible\* intervensi** | **5,75 orang** / 100 install | **63,9%** dari pendaftar KYC (5,75 / 9) | Terdiri dari 2 macet KYC \+ 1,75 gagal data *fixable* \+ 2 disetujui pasif (E10). |
| **Tambahan transactor (\`Δ\`)** | 3,00 user / 100 install | **\+0,50 s.d. \+1,50 user** *(bukan prediksi)* | Plafon teoritis aritmetika: **\`Δ\_max \= \+3,9071\`** (total 6,91 transactor). |
| **CAC iklan saja per transactor** | **Rp166.667** | **Rp142.857 – Rp111.111** (-14,3% s.d. \-33,3%) | Dihitung dari Rp500.000 ÷ (3 \+ Δ). |
| **CAC lengkap (+ var. WA & LLM)** | Rp166.667 *(tanpa WA)* | **Rp146.049 – Rp113.593** (-12,4% s.d. \-31,8%) | Termasuk 5,75 × Rp1.943 \= Rp11.170 per 100 install *(belum termasuk \`C\_fixed\`)*. |
| **Biaya pesan WA murni (+PPN 11%)** | Rp0 | **Rp4.553 – Rp14.969** / 100 install | Rentang 2 Utility – 4 Marketing (E13); **Rp0** di jendela CTWA 72 jam. |

 

| Pesan Eksekutif yang Tervalidasi Biaya pesan WhatsApp murni relatif sangat kecil (0,9%–3,0% dari belanja iklan Rp500.000). Oleh sebab itu, penentu kelayakan ekonomi yang sesungguhnya bukan tarif per pesan Meta, melainkan tingkat konversi tambahan (Δ) dan amortisasi biaya tetap bulanan (C\_fixed) terhadap volume instalasi aktual brand. |
| :---- |

 

**\[HALAMAN 3\] 2.3 — Market Opportunity (Bottom-Up Sizing), Benchmark & Kompetitor**

**A. Bottom-Up Market Sizing (TAM → SAM → SOM)**

Pasar modal ritel Indonesia tumbuh pesat dengan dominasi generasi muda yang akrab menggunakan WhatsApp, namun masih menghadapi **celah literasi keuangan nyata**. Artinya, **hambatan terbesar bukan akses aplikasi, melainkan jembatan kepercayaan dan pemahaman di momen pendaftaran**.

| Lapisan Pasar | Estimasi & Definisi Terverifikasi (2024–2026) | Sumber & Status | Relevansi Strategis untuk SIMinvest |
| :---- | :---- | :---- | :---- |
| **TAM** *(Distribusi Digital Nasional)* | **235,26 juta** pengguna internet RI (penetrasi **81,72%** dari \~287,88 juta jiwa, APJII 2026; naik dari 229,43 juta / 80,66% pada 2025); **\>98%** aktif memakai WhatsApp. **SNLIK OJK–BPS 2025** mencatat indeks literasi keuangan **66,46%** vs inklusi **80,51%** (celah **14,05 pp**; naik dari **65,43% vs 75,02%** / celah 9,59 pp pada SNLIK 2024). | \[Eksternal-Snippet\] APJII (2025–2026), OJK–BPS SNLIK (2024–2025) (E16) | WhatsApp menghilangkan friksi berpindah kanal sekaligus menjadi medium edukasi paling akrab untuk menutup celah literasi–inklusi. |
| **SAM** *(Investor Ritel Muda)* | **20,34 juta SID** akhir 2025 (+36–37% yoy dari \~14,87 juta pada 2024), melonjak hingga **35,78 juta SID** pada pengujung Desember 2026 (didorong reksa dana & digitalisasi). Proporsi usia **≤30 tahun konsisten 52%–55,25%** dari total investor ritel individu (\~**10,6–11,0 juta SID** muda di 2025). | \[Eksternal-Snippet\] KSEI (2025–2026) (E16) | Gen Z/Milenial mendominasi **jumlah akun (SID)** namun porsi AUM-nya masih kecil (\<4%), menegaskan pentingnya aktivasi transaksi pertama dan retensi sejak dini. |
| **SOM** *(Populasi Intervensi Berbayar)* | **5,75%** dari total instalasi iklan (**63,9%** dari pendaftar yang memulai KYC). Skala simulasi \[Simulasi\] 100rb–500rb install/thn \= **5.750–28.750 pengguna \*eligible\*/thn**. | \[Brief\] P01 h.15 \+ \[Simulasi\] E10 | Menyelamatkan pendaftar *high-intent* yang sudah dibayar biaya iklannya (Rp500.000 / 100 install) jauh lebih efisien dibanding membeli trafik baru. |

 

**Ilustrasi Skala SOM Tahunan (\[Simulasi\] — Bukan Data Internal SIMinvest)**

| Asumsi Instalasi / Tahun | Belanja Iklan (× Rp5.000) | Populasi Eligible (× 5,75%) | Tx Baseline (× 3%) | Tambahan Tx (Δ=+0,50) | Tambahan Tx (Δ=+1,00) | Nilai Akuisisi @ Rp166.667 (Δ=+1,00) |
| :---- | ----: | ----: | ----: | ----: | ----: | ----: |
| 100.000 install/thn | Rp500.000.000 | **5.750 orang** | 3.000 | \+500 | **\+1.000** | Rp166.666.667 |
| 250.000 install/thn | Rp1.250.000.000 | **14.375 orang** | 7.500 | \+1.250 | **\+2.500** | Rp416.666.667 |
| 500.000 install/thn | Rp2.500.000.000 | **28.750 orang** | 15.000 | \+2.500 | **\+5.000** | Rp833.333.333 |

 

**B. Mengapa Kanal WhatsApp Mengalahkan Kanal Lama (Benchmark Sektor Finansial RI)**

Notifikasi *push* aplikasi mudah dimatikan dan email memiliki rasio keterbukaan rendah; keduanya bersifat satu arah tanpa ruang menjawab *edge case*. Sebaliknya, studi kasus resmi **WhatsApp Business — Bank Mandiri** (whatsappbusiness.com, \[Eksternal-Snippet\] E26) pada alur terverifikasi centang hijau mencatat bahwa **WhatsApp menyumbang 37% dari total konversi** serta menghasilkan **kenaikan \+56% respons nasabah terhadap notifikasi verifikasi** *(ditambah \+42% pendapatan bunga margin bersih dari program cicilan)*. *(Catatan disiplin: ini merupakan benchmark eksternal perbankan RI, bukan proyeksi otomatis SIMinvest.)*

**C. Struktur Tarif SIMinvest & Posisi Kompetitif Ritel**

Berdasarkan informasi publik terbaru (\[Eksternal-Snippet\], verifikasi ulang langsung di S\&K aplikasi saat *final freeze*): **SIMinvest** menetapkan **minimal deposit Rp0** (reksa dana mulai **Rp10.000**, *free admin* bulanan, *fee* beli saham \~**0,14%–0,15%**, jual \~**0,24%–0,25%**, serta reksa dana umumnya **0% \*subscription/redemption fee**\*).

| Dimensi | SIMinvest (Baseline) | Bibit | Stockbit Sekuritas | Ajaib | Diferensiasi SIMinvest Buddy |
| :---- | :---- | :---- | :---- | :---- | :---- |
| **Pemulihan Gagal e-KYC** | Penolakan umum; belum ada *recovery loop* WA | Sinkronisasi NIK/HP & RDN Bank Jago | Perbaikan *in-app* \+ *Live Support* | Email alasan \+ panduan *dormant* \+ *Live Chat* | Webhook kode error di WA \+ Q\&A *edge case* \+ **1-tap \*deep-link** |
| **Aktivasi Transaksi ke-1** | Modal Rp10rb & SimGoal tersembunyi (41% pasif) | *Robo-advisor* profil risiko ke RDPU | Komunitas *Stream* & *virtual trading* | UI ringkas & dorongan promo *in-app* | **WA Flow triage** \+ panduan bank \+ SimGoal Rp10rb \+ *Payday Snooze* |
| **Kepercayaan Kanal** | SiMona 0887 5050 700 *(rawan isu grup scam)* | Dominan *in-app support* | Dominan *in-app support* | Dominan *in-app* & email | **Kode Sesi \`\#4829\`**, DLP *Zero-PII*, & **1-tap WA Voice Call CS** |

 

**\[HALAMAN 8\] 7.1 (eks 8.1) — Audit Penyebut, Plafon Aritmetika & Kerangka Pengukuran KPI**

**A. Audit Penyebut & Plafon Aritmetika (P01 h.15 \[Brief\], E10)**

Banyak proposal gagal karena mengklaim penurunan CAC tanpa mengaudit batas maksimum populasi yang dapat diselamatkan. Pada kohort acuan **\`100\` instalasi iklan (\`Rp500.000\`, \`Rp5.000/install\`)**:

| Segmen Bocor | Rumus dari Brief | Orang Eligible | Rasio Lanjut Baseline | Plafon Δ Transaksi | Catatan |
| :---- | :---- | ----: | ----: | ----: | :---- |
| 1\. KYC macet (*stalled*) | F04 − F05 (9 − 7) | **2,00** | 42,9% (5/7 × 3/5) | 0,8571 | Asumsi lolos mengikuti baseline |
| 2\. KYC gagal data (*fixable*) | F08 × F05 (25% × 7) | **1,75** | 60,0% (3/5) | 1,0500 | Konsisten dgn total gagal 2/7 \= 28,6% |
| 3\. *Approved* pasif (RDN aktif) | F06 − F07 (5 − 3) | **2,00** | 100,0% | 2,0000 | Bulat 2/5 \= 40% (brief tulis 41%) |
| **TOTAL** | **\`Σ (1 \+ 2 \+ 3)\`** | **\`5,75\`** | — | **\`3,9071\`** | **\`63,9%\` dari pendaftar KYC (\`5,75 / 9\`)** |

 

| Rumus CAC Terkoreksi (Satuan Konsisten) CAC' \= (Rp500.000 \+ C\_int) ÷ (3 \+ Δ) Intervensi layak secara ekonomi akuisisi apabila biaya per tambahan transactor lebih rendah daripada CAC iklan saat ini: (C\_int ÷ Δ) \< Rp166.667. |
| :---- |

 

**B. Kamus Pengukuran KPI (Denominator Unik & Bebas Bias)**

| Kategori | Nama KPI / Guardrail | Formula & Denominator Unik | Jendela | Target / Syarat Stop-Loss |
| :---- | :---- | :---- | :---- | :---- |
| **Primary 1** | *Bad-Data KYC Recovery Rate* | Resubmit disetujui ÷ Total kyc\_rejected (*fixable*) | 14 hari | Uji \> Kontrol *(menutup biaya var.)* |
| **Primary 2** | *First-Trade Activation Rate* | Akun transaksi ke-1 ÷ Total akun rdn\_active baru | 30 hari | Uji \> Kontrol secara signifikan |
| **Secondary 1** | *Stalled KYC Completion Rate* | Submit selesai ÷ Total kyc\_stalled (\>2–6 jam) | 7 hari | Uji \> Kontrol |
| **Secondary 2** | *Effective CAC* & *Time to 1st Tx* | (Rp500rb \+ C\_int) ÷ (3 \+ Δ) & rata-rata hari | 30 hari | C\_int / Δ \< Rp166.667 |
| **Guardrail 1** | Kebocoran PII tersimpan di chat/log | Jumlah insiden NIK/KTP/rekening tersimpan | Real-time | **WAJIB \`= 0\`** *(\>0 langsung pause)* |
| **Guardrail 2** | Pelanggaran saran efek / klaim pasti | Audit sampel acak 50 chat per minggu | Mingguan | **WAJIB \`= 0\`** *(rollback prompt)* |
| **Guardrail 3** | *Opt-Out (\`STOP\`) / Block Rate* | Blokir/lapor spam ÷ Pengguna unik dijangkau | 30 hari | **Stop bila \`≥ 3%\`** atau kualitas turun |

 

**\[HALAMAN 8\] 7.2 (eks 8.2) — Simulasi Skenario Dampak Bisnis & Titik Impas**

**A. Tarif Resmi Meta WhatsApp Platform Indonesia (+62, E13 — Verifikasi 2026\)**

| Kategori Pesan | Fungsi Utama di SIMinvest Buddy | Tarif / Pesan (excl. PPN) | Tarif \+ PPN 11% |
| :---- | :---- | ----: | ----: |
| **Utility** | Pemicu kyc\_stalled, kyc\_rejected, & rdn\_active | Rp356,65 | **Rp395,88** |
| **Authentication** | Tidak dipakai (OTP tetap di app) | Rp356,65 | Rp395,88 |
| **Marketing** | *Nudge* aktivasi H+3 / H+7 / *Payday Snooze* | Rp586,33 | **Rp650,83** |
| **Service** | Balasan bebas dalam 24 jam (*1.000 pertama/bln gratis*) | Rp356,65 | Rp395,88 |
| **CTWA 72 Jam** | *Free Entry Point* dari klik iklan IG/FB (token AI terpisah) | **Rp0** | **Rp0** |

 

*Diskon volume Meta (5%–25%) berlaku untuk Utility/Auth skala besar (\>750rb pesan/bln). Biaya di atas belum termasuk biaya platform BSP & token LLM.*

**B. Tabel Sensitivitas Kohort 100 Instalasi (Rumus Hidup siminvest\_cac\_sensitivity\_model.xlsx — Bukan Prediksi)**

| Skenario (Δ / 100 install) | Total Tx | CAC Iklan Saja | CAC Lengkap (+ WA & LLM)\* | Turun CAC Iklan | Plafon C\_int / 100 | Plafon C\_int / Eligible |
| :---- | ----: | ----: | ----: | ----: | ----: | ----: |
| Low / BR3 (0,00) | 3,00 | Rp166.667 | Rp170.390 | 0,0% | Rp0 | Rp0 |
| Mikro (\+0,25) | 3,25 | Rp153.846 | Rp157.283 | \-7,7% | Rp41.667 | Rp7.246 |
| **Konservatif (\`+0,50\`)** | **3,50** | **Rp142.857** | **Rp146.049** | **\-14,3%** | **Rp83.333** | Rp14.493 |
| Moderat-Bawah (\+0,75) | 3,75 | Rp133.333 | Rp136.312 | \-20,0% | Rp125.000 | Rp21.739 |
| **Moderat (\`+1,00\`)** | **4,00** | **Rp125.000** | **Rp127.792** | **\-25,0%** | **Rp166.667** | Rp28.986 |
| **Optimis (\`+1,50\` — 38% plafon)** | **4,50** | **Rp111.111** | **Rp113.593** | **\-33,3%** | **Rp250.000** | Rp43.478 |
| Agresif (\+2,00 — 51% plafon) | 5,00 | Rp100.000 | Rp102.234 | \-40,0% | Rp333.333 | Rp57.971 |
| Plafon Teoritis (\+3,91) | 6,91 | Rp72.389 | Rp74.006 | \-56,6% | Rp651.190 | Rp113.251 |

 

*Asumsi konservatif Excel \`Inputs\_Assumptions\` (\`CTWA \= 0%\`): per orang eligible \= 2 pesan Utility (\`2 × Rp395,88\`) \+ 1 pesan Marketing (\`Rp650,83\`) \+ LLM (\`Rp500\`) \= \`Rp1.943\`/eligible → \`5,75 × Rp1.943\` \= \`Rp11.170\` per 100 instalasi. Rentang biaya pesan WA murni tanpa LLM: Rp4.553 (2 Utility) hingga Rp14.969 (4 Marketing).*

**C. Amortisasi Biaya Tetap Bulanan (C\_fixed) & Titik Impas Volume Instalasi**

Dengan ilustrasi biaya tetap bulanan **\`C\_fixed \= Rp30.000.000/bulan\`** (\[Simulasi — Input Brand\]: BSP \+ cloud Rp15 jt, amortisasi integrasi/legal 12 bln Rp10 jt, tambahan eskalasi CS Rp5 jt):

| Skenario (Δ / 100 install) | Nilai Akuisisi / 100 | Biaya Var. / 100 | Kontribusi Bersih / 100 | Min. Instalasi / Bulan (Impas) |
| :---- | ----: | ----: | ----: | ----: |
| **Konservatif (\`+0,50\`)** | Rp83.333 | Rp11.170 | Rp72.163 | **\`41.572\` install/bln** |
| **Moderat (\`+1,00\`)** | Rp166.667 | Rp11.170 | Rp155.497 | **\`19.293\` install/bln** |
| **Optimis (\`+1,50\`)** | Rp250.000 | Rp11.170 | Rp238.830 | **\`12.561\` install/bln** |

 

**Matriks Surplus / Defisit Nilai Akuisisi Bersih Bulanan (Monthly\_Scale\_Pilot)**

| Volume Instalasi / Bln | Eligible / Bln | Total Biaya (Var. \+ C\_fixed) | Net Value (Δ=+0,50) | Net Value (Δ=+1,00) | Net Value (Δ=+1,50) |
| ----: | ----: | ----: | ----: | ----: | ----: |
| 10.000 | 575 | Rp31.116.989 | \-Rp22.783.656 | \-Rp14.450.322 | \-Rp6.116.989 |
| 25.000 | 1.438 | Rp32.792.472 | \-Rp11.959.139 | **\+Rp8.874.195** | **\+Rp29.707.528** |
| 50.000 | 2.875 | Rp35.584.944 | **\+Rp6.081.722** | **\+Rp47.748.389** | **\+Rp89.415.056** |
| 100.000 | 5.750 | Rp41.169.888 | **\+Rp42.163.445** | **\+Rp125.496.778** | **\+Rp208.830.112** |
| 250.000 | 14.375 | Rp57.924.721 | **\+Rp150.408.612** | **\+Rp358.741.945** | **\+Rp567.075.279** |

 

| Batas Klaim Jujur (Anti-Overclaim) Proposal ini tidak mengklaim laba bersih / ROI tunai sebelum PT Sinarmas Sekuritas mengonfirmasi tiga input internal: (1) komisi bersih/LTV per investor aktif 90 hari, (2) tingkat kanibalisasi (pendaftar yang tetap bertransaksi tanpa chat WA), dan (3) volume instalasi bulanan aktual. |
| :---- |

 

**\[HALAMAN 9\] 7.3 (eks 8.3 & 7.2 bisnis) — Evaluasi Before vs After & Risiko Bisnis**

**A. Metodologi Evaluasi Before vs After: Pilot RCT A/B Test 30 Hari**

Pengukuran historis (*before vs after* mentah) rentan bias musiman pasar saham (mis. reli IHSG atau promo musiman). Karena itu, **\`SIMinvest Buddy\`** dievaluasi menggunakan **Randomized Controlled Trial (A/B Test) 30 hari** pada 10–20% kohort pendaftar baru yang telah memberikan *opt-in* (diacak hash(journey\_id) % 100):

• **Lengan Kontrol (50% — \*Non-AI Baseline\*):** Push/email eksisting \+ **template WA Utility statis** berisi kode alasan \+ *deep-link* biasa (untuk menguji **BR3** apakah AI benar-benar mengalahkan otomatisasi sederhana).

• **Lengan Uji (50% — \`SIMinvest Buddy\`):** Alur penuh 4 skenario (*Trust Handshake \`\#4829\`*, Q\&A *edge case* KYC, DLP anti-NIK, *WhatsApp Flow* SimGoal Rp10.000 \+ *Payday Snooze*, & *1-tap WA Voice Call CS*).

• **Pengujian Hipotesis:** Memverifikasi secara statistik H1 (alasan spesifik \> notifikasi umum), H2 (triage adaptif \> pengingat seragam), H3 (kode sesi & handoff meningkatkan rasa aman), dan H4 (nilai tambah AI nyata pada *edge case* bercabang).

**B. Matriks Risiko Bisnis & Mitigasi (Baris Bisnis — Dilengkapi Teknis oleh Aghis & Adopsi oleh Raja)**

| ID | Risiko Bisnis | Dampak Finansial | Mitigasi Terukur |
| :---- | :---- | :---- | :---- |
| **\`B1\`** | **Mayoritas 41% pasif adalah \*promo hunter\* / tanpa dana** | Konversi transaksi ke-1 tidak berkelanjutan (*one-off Rp10rb*) | Pilot RCT wajib mengukur **retensi transaksi ke-2 (H+60/H+90)** dan *net deposit*, bukan sekadar klik/beli perdana Rp10.000. |
| **\`B2\`** | **Kanibalisasi organik** (user sebenarnya tetap transaksi tanpa chat WA) | Δ inkremental terlalu kecil untuk menutup C\_fixed | Desain **A/B acak 50/50** menghitung *net incremental lift* (Uji dikurangi Kontrol), bukan total konversi mentah. |
| **\`B3\`** | **Template statis non-AI sama efektifnya (\`BR3\`)** | Biaya LLM/orkestrator tidak terjustifikasi | Jika setelah 30 hari Δ AI vs Kontrol tidak signifikan secara statistik, pangkas ke *template statis \+ Flows* demi efisiensi biaya. |
| **\`B4\`** | **Volume instalasi aktual di bawah titik impas** | Surplus nilai akuisisi tidak menutup C\_fixed \= Rp30 jt/bln | Gunakan skema *pilot lean* / kuota BSP bertingkat sebelum investasi integrasi penuh; validasi volume bulanan aktual di Minggu 1–2. |

 

**Appendix A — Daftar Pustaka & Referensi Resmi Terverifikasi**

| ID | Referensi / Sumber Resmi | Status | Poin yang Diverifikasi |
| :---- | :---- | :---- | :---- |
| P01 | Panitia 1ENGAGE × Meta, *Kick-Off Deck Martech Hackathon 2026* (25 hlm., h.3–25) | \[Brief\] | Funnel SIMinvest 100→3, CAC Rp166.667, struktur 8 bagian (h.24), & rubrik (h.25). |
| E06–E07 | Meta for Developers, *Meta Business Agent Overview*, https\://developers.facebook.com/documentation/meta-business-agent/overview | \[Fakta-V\] | Pengecualian vertikal Finance & batas 1 agen AI per nomor WA. |
| E11 | WhatsApp for Business, *Business Policy*, https\://whatsappbusiness.com/policy/ | \[Fakta-V\] | Larangan berbagi nomor kartu, rekening, & ID pribadi (KTP/NPWP) di chat WA. |
| E12 | Meta for Developers, *WhatsApp Flows*, https\://developers.facebook.com/documentation/business-messaging/whatsapp/flows | \[Fakta-V URL\] | Jalur legal formulir interaktif multi-layar pada Cloud API Finance. |
| E13 | Meta for Developers, *WhatsApp Business Platform Pricing*, https\://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/ | \[Eksternal-Snippet\] | Tarif \+62: Utility/Auth **Rp356,65** (Rp395,88 incl. PPN), Marketing **Rp586,33** (Rp650,83 incl. PPN), 1.000 Service gratis/bln, CTWA 72 jam gratis. |
| E14–E15 | PT Sinarmas Sekuritas, https\://siminvest.id/ & peringatan resmi grup WA palsu | \[Fakta-V\] | Rp10rb, SimGoal, SimCash, SimPlan, Morning Call, SimInvest Lab, SiMona 0887 5050 700, hotline (021) 150 555. |
| E16 | **KSEI** (*Statistik Pasar Modal 2025–2026*); **OJK–BPS** (*SNLIK 2024 & 2025*); **APJII** (*Survei Penetrasi Internet 2025–2026*) | \[Eksternal-Snippet\] | KSEI: 20,34 jt SID (2025) → **35,78 jt SID** (Des 2026), 52%–55,25% usia ≤30 th. SNLIK 2025: **66,46% vs 80,51%** (2024: 65,43% vs 75,02%). APJII 2026: **235,26 jt** (81,72%). |
| E17 | **UU Pasar Modal No. 8/1995** (jo. UU P2SK); **POJK No. 5/POJK.04/2019**; **POJK No. 22 Tahun 2023** | \[Eksternal-Snippet\] | Larangan saran/janji keuntungan pasti & kewajiban informasi digital akurat, jujur, tidak menyesatkan. |
| E25 | **POJK No. 8 Tahun 2023** (*APU-PPT & PPPSPM di SJK*), **Pasal 21 ayat (2)** & **Pasal 22** | \[Eksternal-Snippet\] | 3 mekanisme verifikasi e-KYC; syarat wajib PKS tertulis, PT/Koperasi berizin OJK, koneksi Dukcapil, & kepemilikan data penuh oleh PJK. |
| E26 | WhatsApp Business, *Bank Mandiri Customer Story*, whatsappbusiness.com | \[Eksternal-Snippet\] | **37%** total konversi, **\+56%** respons notifikasi verifikasi, **\+42%** *net margin interest income*. |
| E29 | **UU No. 27 Tahun 2022 (UU PDP)** — **Pasal 9, Pasal 20 ayat (1)–(2a), Pasal 21, & Pasal 40** | \[Eksternal-Snippet\] | Wajib dasar hukum/persetujuan eksplisit (Ps. 20), informasi transparan (Ps. 21), hak menarik persetujuan (Ps. 9), & wajib berhenti maks. **3×24 jam** (Ps. 40). |
| E19–E24, E28 | Klarifikasi resmi panitia (grup Admission 16–25 Des 2026\) & Catch Up Meeting Tim DC4C (17 Des 2026\) | \[Brief\] | \~70 tim/use case, kuota 4 tim/use case, format makalah, *Dual-Path* MBA, & WA Voice Call CS. |

 

**Appendix D (Porsi Rafa) — Asumsi Perhitungan KPI & Ringkasan Model Keuangan Excel**

**File Workbook Berumus Hidup:** reports/siminvest\_cac\_sensitivity\_model.xlsx (3 *sheet* terhubung otomatis):

**1\. \`Inputs\_Assumptions\` (Sel Input Berlatar Kuning):**

• Kohort F01–F09 \[Brief P01 h.15\]: 100 install, Rp5.000/install, funnel 100 → 42 → 9 → 7 → 5 → 3, gagal data *fixable* 25%, pasif tertulis 41%.

• Biaya pesan & LLM C01–C07: Utility Rp356,65, Marketing Rp586,33, PPN 11%, rata-rata 2 Utility \+ 1 Marketing, LLM Rp500/eligible, CTWA 0% (konservatif) → **\`D03 \= Rp1.443\`**, **\`D04 \= Rp1.943\`/eligible**.

• Biaya tetap bulanan X01–X04 \[Simulasi — Input Brand\]: BSP/cloud Rp15 jt \+ amortisasi integrasi/legal Rp10 jt \+ CS Rp5 jt \= **\`Rp30.000.000/bulan\`**.

**2\. \`Cohort\_100\_Sensitivity\`:**

• Populasi *eligible* \= (9 − 7\) \+ (0,25 × 7\) \+ (5 − 3\) \= **\`5,75\`**.

• Plafon Δ\_max \= 2×(5/7)×(3/5) \+ 1,75×(3/5) \+ 2 \= **\`3,9071\`**.

• CAC\_iklan \= Rp500.000 ÷ (3 \+ Δ) \| CAC\_lengkap \= (Rp500.000 \+ 5,75 × Rp1.943) ÷ (3 \+ Δ).

**3\. \`Monthly\_Scale\_Pilot\`:**

• Titik impas instalasi/bulan \= C\_fixed ÷ ((Δ × Rp166.667) − (5,75 × Rp1.943)) × 100.

• Hasil: 41.572 (Δ=+0,50), 19.293 (Δ=+1,00), 12.561 (Δ=+1,50).

**Catatan Audit Sinkronisasi untuk Editor (Sebelum Freeze v1)**

| PENTING — Bagian ini tidak dicetak ke PDF final 1\. Koreksi angka titik impas di PROPOSAL-SIMINVEST-BUDDY.md §7.2: Naskah master masih menulis C\_var \= Rp1.551/eligible dan impas ±40.300 / ±19.000 / ±12.400 instalasi/bulan. Wajib disinkronkan ke angka Excel aktual: C\_var \= Rp1.943/eligible (Rp11.170 / 100 install) dan impas 41.572 / 19.293 / 12.561 instalasi/bulan (lihat §7.2.C di atas). 2\. Pembaruan data makro 2025–2026 di 2.3: SNLIK 2025 (66,46% literasi vs 80,51% inklusi), APJII 2026 (235,26 juta / 81,72%), dan KSEI 2026 (35,78 juta SID, 52%–55,25% usia ≤30 th) sudah tersedia untuk memperkuat 2.3 (cek PDF siaran pers asli sebelum submit). 3\. Pembaruan nomor pasal di Appendix A & 5.3: POJK 8/2023 Pasal 21 ayat (2) & Pasal 22 serta UU PDP No. 27/2022 Pasal 9, 20 ayat (1)–(2a), 21, & 40 (batas 3×24 jam) siap dimasukkan secara presisi. 4\. Cek visual terakhir oleh Rafa: Buka halaman resmi pricing/ Meta di browser untuk memastikan tidak ada perubahan tarif \+62 terbaru sebelum ekspor PDF final SMH26-GZNX47\_Universitas Negeri Semarang\_SIMinvest.pdf. |
| :---- |

 

