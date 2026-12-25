# HM05 — Dua Kartu Ide Komparatif: MyRepublic vs SIMinvest

**Untuk:** Pemaparan & diskusi tim menuju keputusan use case (FR1, batas internal 16 Des 21.00 WIB / resmi 23.59 WIB)  
**Status dokumen:** Bahan perbandingan pra-diskusi berbasis `P01`, `HM03-report.md`, dan `HM04-plan.md`. **Bukan keputusan tim dan bukan submission final.** Pilihan akhir tetap di tangan tim.  
**Kondisi akses responden saat ini:** Akses dan jumlah calon responden untuk kedua segmen **belum diketahui** (`?`).

**Label bukti yang dipakai secara ketat:**
- **[Brief]** — Tertulis pada slide kick-off `P01` (`Screenshot 2026-12-14 151520.pdf`), bukan validasi lapangan.
- **[Fakta-V]** — Sudah dibaca penuh pada sumber primer (`Meta for Developers: meta-business-agent/overview`, dikutip `HM04-plan.md` `S-M1`).
- **[HM03-snippet]** — Berasal dari ringkasan pencarian `HM03-report.md` (tautan redirect); **halaman penuhnya belum diverifikasi**, sehingga harus diperlakukan sebagai indikasi awal, bukan fakta final.
- **[Inferensi] / [Asumsi]** — Turunan logis atau parameter kerja yang belum didukung data.

---

## 1. Pitch 45–60 Detik per Ide (Siap Dibacakan)

> **Catatan:** Jangan ucapkan angka atau persona sebagai hasil wawancara—nyatakan sebagai hipotesis dari brief yang akan diuji.

### Ide Utama Provisional — MyRepublic (`P01 h.11`)
> *"Saat internet rumah mati, pelanggan MyRepublic sering menghubungi banyak kanal, mengulang langkah reset dasar, lalu menunggu teknisi tanpa kabar jadwal. Itu masalah di brief yang akan kami uji lewat wawancara. Solusi kami: satu kasus gangguan di satu utas WhatsApp. Meta Business Agent lebih dulu memeriksa status gangguan area lewat sistem brand. Jika ada gangguan massal, pelanggan langsung mendapat kabar dan ETA tanpa disuruh troubleshooting sia-sia. Jika gangguan lokal, MBA memandu diagnosa sesuai kondisi modem dan membuat satu tiket yang membawa seluruh konteks. Setiap perubahan jadwal teknisi dikirim otomatis, dan kasus hanya ditutup bila sistem dan pelanggan sama-sama mengonfirmasi koneksi pulih. Jika belum pulih, petugas manusia menerima ringkasan utuhnya. Kami akan mengukur penurunan kontak ulang dalam 72 jam dan churn pasca-insiden dibanding notifikasi status biasa."*

### Ide Cadangan Bersyarat — SIMinvest (`P01 h.15`)
> *"Di brief, SIMinvest mengeluarkan Rp500.000 per 100 instalasi iklan, tetapi hanya 3 pengguna yang akhirnya bertransaksi pertama—sehingga biaya akuisisi membengkak ke Rp166.667 per pengguna bertransaksi. Kebocorannya terjadi di dua tempat: 25% KYC selesai gagal karena data yang bisa diperbaiki, dan 41% akun yang sudah disetujui tidak pernah transaksi pertama. Solusi kami: MBA di WhatsApp menjelaskan alasan penolakan KYC secara spesifik lalu mengirim tautan aman ke dalam aplikasi untuk memperbaiki dokumen—tanpa pernah meminta foto KTP atau NPWP di chat—dan memandu investor pemula sampai deposit atau order pertama. Namun ada satu syarat mutlak: dokumen resmi Meta saat ini mengecualikan vertikal Finance dari Meta Business Agent, jadi ide ini hanya layak dipilih bila mentor teknis besok mengonfirmasi jalur resminya untuk brand Finance."*

---

## 2. Rincian Desain Solusi Kedua Ide

| Komponen | MyRepublic — Kasus Gangguan Berkelanjutan (`P01 h.11`) | SIMinvest — Pemulihan KYC & Transaksi Pertama (`P01 h.15`) |
|---|---|---|
| **Use case inti** | Penanganan gangguan *after-sales* dari diagnosa hingga konfirmasi pulih di satu utas WA. | Pemulihan pendaftar KYC macet/ditolak data buruk dan aktivasi transaksi pertama pasca-RDN aktif. |
| **Segmen target** *(belum divalidasi wawancara)* | Pelanggan residensial MyRepublic Fiber yang mengalami gangguan (LOS/latensi), prioritas pada gangguan berulang atau menunggu teknisi. *(Label WFH/gamer baru berasal dari `[Brief]`, belum divalidasi).* | Pengguna baru dari iklan digital yang berada di salah satu dari 3 titik: mulai KYC lalu berhenti, KYC ditolak karena data bisa diperbaiki, atau RDN disetujui tetapi belum transaksi. *(Label Gen Z/Milenial pemula berasal dari `[Brief]`, belum divalidasi).* |
| **Pemicu (*Trigger*)** | (1) Pesan masuk pelanggan ("internet mati/lambat"). (2) Webhook/event backend: gangguan ODP/area, *maintenance* terjadwal, perubahan ETA teknisi, tiket ditandai selesai. | Event sistem aplikasi (hanya bila user sudah memberi *opt-in* WA): KYC macet X jam; KYC ditolak dengan kode alasan; RDN aktif belum deposit/order setelah D hari. |
| **Langkah MBA** | 1. Cocokkan nomor WA ke akun (tanpa minta ID sensitif).<br>2. Cek status gangguan area via API brand.<br>3. Jika gangguan massal: beri info & ETA; **hentikan** *troubleshooting* dan cegah tiket ganda.<br>4. Jika lokal: triase sesuai lampu modem → buat **1 tiket** dengan konteks utuh.<br>5. Kirim update jika ETA berubah (template *utility*, butuh *opt-in*).<br>6. Setelah teknisi selesai, verifikasi ke pelanggan "apakah sudah normal?". | 1. Untuk KYC macet/ditolak data: jelaskan alasan spesifik (mis. foto buram, nama rekening berbeda) dalam bahasa awam.<br>2. Kirim *deep link* / tautan aman *3P auth* ke langkah perbaikan di aplikasi (**tanpa meminta KTP/NPWP/selfie di chat**).<br>3. Untuk user pasif pasca-RDN: jawab pertanyaan dasar (cara top-up RDN, nominal minimum, izin OJK) sebatas edukasi mekanisme—bukan saran saham. |
| **Output terverifikasi** | Status tiket/gangguan dari sistem **ditambah** konfirmasi eksplisit pelanggan (diperkuat status ONT jika API tersedia `[Belum-V]`). | Event sistem backend: dokumen KYC terkirim ulang & disetujui, atau deposit/order pertama tercatat. |
| **Human handoff** | Eskalasi ke agen/teknisi dengan ringkasan konteks bila: 2× triase gagal, gangguan berulang N×/30 hari, komplain kompensasi/emosi tinggi, atau user meminta. | Eskalasi ke CS (`150 555` / SiMona `[HM03-snippet]`) bila: 2× gagal validasi, beda data bank butuh dokumen manual, sengketa, laporan dugaan penipuan, atau user meminta. |
| **Alternatif non-AI (pembanding wajib BR3)** | Blast WA/SMS per area gangguan + tautan *ticket tracker* + menu bot statis (bot Telegram `@myrepublicidbot` sudah ada `[HM03-snippet]`). | Notifikasi *push*/email berisi kode alasan spesifik + *OCR pre-check* di aplikasi + template WA statis berisi *deep link*. |

---

## 3. Perbandingan Adil (Bukti, Risiko, dan Pembatal Hipotesis)

| Aspek | MyRepublic (Utama Provisional) | SIMinvest (Cadangan Bersyarat) |
|---|---|---|
| **Bukti Brief (`[Brief]`)** | Tidak ada angka baseline, target persentase, maupun biaya di `P01 h.11`. | Funnel lengkap per 100 instalasi (`Rp5.000/install` → `42` beranda → `9` KYC → `7` selesai → `5` disetujui → `3` transaksi; CAC `Rp166.000+`), `41%` pasif, `25%` gagal data (`P01 h.15`). *Konflik:* kolom *Product* h.15 identik kata per kata dengan Multifinance h.14. |
| **Bukti Eksternal Terverifikasi (`[Fakta-V]`)** | Telekomunikasi **tidak** masuk daftar pengecualian vertikal Meta Business Agent; halaman resmi Meta mendukung webhook/API eksternal & *handoff to app* (`S-M1`). | Dokumen resmi Meta (`S-M1`) menyatakan **Finance dikecualikan** dari native MBA (`"all verticals are supported except Finance..."`), dan satu nomor WA tidak bisa menjalankan dua agen AI sekaligus. |
| **Indikasi Sekunder (`[HM03-snippet]` — *belum verifikasi halaman penuh*)** | Ada kanal WA resmi (`08898 1500 818`) dan bot Telegram `@myrepublicidbot`. Keluhan publik di Media Konsumen & Kompas menyoroti LOS berulang, jawaban CS terasa *scripted*, dan janji teknisi molor. | Ulasan app menyinggung kendala e-KYC/RDN; ada WA SiMona (`0887 5050 700`). Pasar KSEI tumbuh (20,35 juta SID 2025). **Peringatan penting:** marak penipuan grup WA/Telegram palsu mengatasnamakan SIMinvest. |
| **Asumsi Kerja (`[Asumsi]`)** | Pengguna ISP fiber relatif mudah dijangkau dalam 48 jam (belum dikonfirmasi); status gangguan/teknisi tersedia atau bisa disimulasikan jujur; memori lintas sesi (`P01 h.19`) didukung API hackathon. | Jalur khusus hackathon atau *3P auth* ala Movida (`P01 h.21`, bertanda ilustratif) didukung; laju lanjutan funnel (`5/7` dan `3/5`) tetap berlaku bagi user yang dipulihkan; pengguna mau merespons chat WA sekuritas. |
| **Keunggulan Utama** | 1. **Platform paling aman** (nol risiko blokir vertikal).<br>2. Diferensiasi MBA kuat vs bot statis (konteks lintas sesi + tutup loop oleh pelanggan).<br>3. Kelemahan "kurang angka" bisa ditambal dengan rumus impas + desain pilot. | 1. **Narasi bisnis/CAC paling tajam** untuk juri (`Business Impact 15%`).<br>2. Tiga titik intervensi eksplisit di brief.<br>3. Tidak perlu meyakinkan soal relevansi *Commercial Funnel* karena langsung menyentuh CAC. |
| **Kelemahan Utama** | 1. Tanpa angka baseline di brief (Market 10% & Impact 15% mengandalkan rumus & proksi).<br>2. Berat di *Post-Purchase*, sehingga perlu penataan cermat agar 6 tahap loop tidak terasa dipaksakan.<br>3. Risiko juri melihatnya sebagai "CS bot + status tracker". | 1. **Risiko kelayakan platform di luar kendali tim** (vertikal Finance dikecualikan di dokumen Meta; Cloud API + agen 3P bukan MBA).<br>2. Kepercayaan user terhadap chat WA rawan terganggu isu grup WA penipuan.<br>3. Larangan PII di chat (`[HM03-snippet]`) membatasi proses upload dokumen langsung di WA. |
| **Risiko Terbesar** | Jika data status ODP/teknisi di backend brand lambat atau tidak akurat, agen hanya mengulang janji kosong; atau notifikasi status non-AI ternyata sama efektifnya. | Jika mentor menyatakan Finance terblokir di produksi atau tidak ada jalur MBA, seluruh proposisi *Meta Technology Implementation (15%)* menjadi lemah/tertolak. |
| **Bukti yang Membatalkan** | 1. Wawancara membuktikan tautan status/blast non-AI sudah cukup menghilangkan kecemasan pelanggan.<br>2. Status lapangan ternyata tidak tersedia/tidak akurat.<br>3. Tim gagal menjangkau ≥3 responden ISP fiber dalam 48 jam sementara akses ke investor lebih mudah. | 1. Mentor mengonfirmasi Finance tidak punya jalur MBA sampai produksi.<br>2. Wawancara menunjukkan mayoritas dari 41% user pasif sebenarnya belum punya dana/sekadar berburu promo, serta menolak chat WA karena takut penipuan. |

---

## 4. KPI, Denominator, Periode, dan Guardrail

| Ide | KPI Utama & Sekunder | Denominator | Periode | Baseline Diketahui / Tidak Diketahui | Guardrail Wajib (Syarat Berhenti / Aman) |
|---|---|---|---|---|---|
| **MyRepublic** | **Utama:** Rasio kontak ulang ≤72 jam.<br>**Sekunder:** Rasio kunjungan teknisi tidak perlu; rasio tiket dibuka ulang ≤7 hari; *churn* pasca-insiden (pilot vs kontrol). | **Kontak ulang:** per *insiden gangguan unik*.<br>**Tiket ulang:** per tiket ditutup.<br>**Churn:** per *pelanggan unik terdampak* (bukan per tiket, karena 1 pelanggan bisa punya >1 tiket). | 30 hari (kontak/tiket); 60–90 hari (*churn*). | **Diketahui:** Nol (brief & sumber publik tidak memuat angka baseline).<br>**Tidak diketahui:** Volume insiden/bulan, rasio kontak ulang, biaya per kontak CS & kunjungan, *churn* terdampak vs normal, margin kontribusi per pelanggan. | 1. Waktu tunggu ke manusia saat eskalasi.<br>2. Rasio *opt-out* / blokir WA.<br>3. **Salah klaim "sudah pulih"** (tiket ditutup sebelum pelanggan setuju) mendekati 0. |
| **SIMinvest** | **Utama:** *First-trade activation rate* (30 hari); *Bad-data KYC recovery rate* (14 hari).<br>**Sekunder:** Penurunan **CAC per user bertransaksi**; penyelesaian KYC macet (7 hari). | **Recovery:** per pendaftar ditolak data buruk.<br>**Macet:** per pendaftar KYC macet.<br>**Activation:** per akun disetujui (RDN aktif).<br>**CAC:** per kohort 100 instalasi (atau kohort bulanan). | 7 hari (macet), 14 hari (tolak data), 30 hari (transaksi pertama). | **Diketahui `[Brief]`:** `100` install (`Rp5.000/install`) → `9` mulai KYC → `7` selesai → `5` disetujui → `3` transaksi (`CAC iklan Rp166.667`); `25%` gagal data; `41%` pasif.<br>**Tidak diketahui:** Instalasi bulanan, kontribusi bersih per investor aktif (90 hari), biaya LLM/BSP/integrasi, tingkat kanibalisasi. | 1. **Insiden PII di chat = 0** (tidak ada foto/nomor KTP/NPWP di thread WA).<br>2. Rasio laporan penipuan/blokir nomor WA.<br>3. Kepatuhan pesan edukasi (tidak memberi rekomendasi beli/jual saham spesifik). |

---

## 5. Perhitungan Keuangan & Ambang Impas (Mengikuti Audit `HM04`)

### 5.1 SIMinvest — Aritmetika dari Angka `P01 h.15` (Per Kohort 100 Instalasi)

**1. Penyebut populasi *eligible* yang benar (`5,75` orang, bukan `9`):**
- KYC macet di tengah jalan: `9 − 7 = 2,00` orang.
- KYC selesai tetapi gagal data yang bisa diperbaiki: `25% × 7 = 1,75` orang *(konsisten dengan total gagal `2` dari `7` = `28,6%`, di mana `1,75` di antaranya bisa diperbaiki—bukan konflik antar-angka)*.
- Disetujui tetapi pasif belum transaksi: `5 − 3 = 2,00` orang (`40%` pada angka bulat; brief menulis `41% = 2,05`).
- **Total *eligible* per 100 instalasi = `2 + 1,75 + 2 = 5,75` orang.**

**2. Batas plafon aritmetika tambahan user bertransaksi (`Δ_max = 3,907`):**  
Dengan `[Asumsi]` rasio lolos lanjutan mengikuti baseline (`5/7` disetujui dan `3/5` bertransaksi):
- Dari KYC macet: `2 × (5/7) × (3/5) = 0,857` user bertransaksi.
- Dari gagal data: `1,75 × (3/5) = 1,050` user bertransaksi.
- Dari disetujui pasif: `2,000` user bertransaksi.
- **Plafon maksimum Δ = `3,907` user bertransaksi** (total menjadi `6,907` user; CAC iklan saja pada plafon = `Rp500.000 / 6,907 ≈ Rp72.390`).  
*(Catatan audit: Skenario `+2` di HM03 setara `51%` dari seluruh plafon brief `3,907`—tergolong agresif jika tanpa bukti pilot).*

**3. Rumus CAC yang benar (satuan konsisten, biaya intervensi `C_int` di pembilang):**
$$\text{CAC}' = \frac{\text{Rp500.000} + C_{\text{int}}}{3 + \Delta}$$
*Koreksi penting:* Jangan membandingkan penurunan CAC **per pengguna** (`Rp41.667`) dengan biaya pesan **per kohort** (`Rp7.308`) karena beda satuan. Selain itu, turunnya CAC bukan uang tunai yang dihemat kecuali belanja iklan memang dipangkas; biaya intervensi `C_int` mencakup pesan WA, biaya MBA/BSP, model LLM, CS eskalasi, dan porsi amortisasi integrasi.

**4. Ambang impas akuisisi (tanpa mengarang margin, dengan `[Asumsi]` CAC marjinal = `Rp166.667`):**  
Intervensi layak secara biaya akuisisi jika biaya per tambahan user bertransaksi lebih murah dari CAC iklan saat ini: **$\frac{C_{\text{int}}}{\Delta} < \text{Rp166.667}$**.

| Tambahan User Bertransaksi (`Δ` per 100 instalasi) *(sensitivitas, bukan prediksi)* | CAC Iklan Saja (`500.000 / (3+Δ)`) | Plafon Maksimum `C_int` per 100 Instalasi | Plafon Maksimum `C_int` per Orang Eligible (`÷ 5,75`) |
|---:|---:|---:|---:|
| `+0,25` user | Rp153.846 | Rp41.667 | Rp7.246 |
| `+0,50` user | Rp142.857 | Rp83.333 | Rp14.493 |
| `+1,00` user | Rp125.000 | Rp166.667 | Rp28.986 |
| `+2,00` user *(~51% plafon)* | Rp100.000 | Rp333.333 | Rp57.971 |

**5. Rentang biaya pesan WhatsApp terkoreksi (`5,75` orang eligible):**  
Memakai tarif `[HM03-snippet]` (`Rp356–Rp406` Utility; `Rp586–Rp667` Marketing, kurs tersirat Rp14.240–16.240/USD, **belum verifikasi halaman pricing Meta**):
- Jika `k = 2` pesan/orang eligible: `5,75 × 2 × Rp356–667 =` **Rp4.094 – Rp7.670** per kohort 100 instalasi.
- Jika `k = 4` pesan/orang eligible: `5,75 × 4 × Rp356–667 =` **Rp8.188 – Rp15.341** per kohort 100 instalasi.  
*(Catatan `[Inferensi]`: dorongan transaksi pertama berisiko masuk kategori Marketing yang lebih mahal daripada Utility).* **Kesimpulan:** biaya pesan jauh di bawah plafon `C_int`, sehingga penentu impas sebenarnya adalah **biaya tetap (integrasi, BSP, CS) dibagi volume instalasi bulanan**. **Laba/ROI belum boleh diklaim** sebelum mengetahui kontribusi bersih per investor aktif (90 hari), tingkat kanibalisasi, dan volume bulanan.

### 5.2 MyRepublic — Rumus dan Input Wajib (Tanpa Baseline Numerik)
Karena `P01 h.11` tidak memberi angka baseline, dilarang mengarang contoh angka impas. Rumus dampak bersih per bulan (30 hari):
$$\text{Dampak Bersih}_{\text{bulan}} = (N_{\text{insiden}} \times \Delta r_{\text{ulang}} \times C_{\text{kontak}}) + (N_{\text{kunjungan}} \times \Delta r_{\text{tidakperlu}} \times C_{\text{kunjungan}}) + (N_{\text{unik\_terdampak}} \times \Delta\text{churn} \times M_{\text{sisa}}) - C_{\text{total}}$$
$$\text{Ambang Impas } \Delta\text{churn} = \frac{C_{\text{total}} - \text{Penghematan Operasional (kontak + kunjungan)}}{N_{\text{unik\_terdampak}} \times M_{\text{sisa}}}$$
*(Catatan koreksi: `Δchurn` wajib dikalikan **pelanggan unik terdampak**—bukan jumlah tiket—dan dikalikan **margin kontribusi sisa umur pelanggan `M_sisa`** 6–12 bulan, bukan ARPU kotor; penghematan kontak dan kunjungan harus dihitung tanpa tumpang tindih. Jika penghematan operasional saja sudah `≥ C_total`, solusi impas bahkan dengan `Δchurn = 0`.)*

---

## 6. Decision Gate Menuju Pilihan Final (Tech Mentorship 16 Des 16.00 WIB)

**Peringatan keputusan:** Dokumen ini **tidak menetapkan pilihan tim**. Gunakan matriks berikut pada saat/setelah *tech mentorship* 16 Des 16.00 WIB sebelum tenggat internal 21.00 WIB (batas form resmi 23.59 WIB):

### Pertanyaan Penentu ke Mentor (16 Des 16.00 WIB)
1. **Kelayakan Finance (`P01 h.15` vs `S-M1`):** Apakah *"API MBA Hackathon Day"* adalah native Meta Business Agent yang tetap memblokir vertikal **Finance**? Jika brand Sinar Mas Finance/Sekuritas/SIMinvest dipilih, jalur produksi apa yang dianggap sah oleh Meta & juri?
2. **Kapabilitas teknis API hackathon:** Apakah webhook/event eksternal pemicu pesan proaktif, template *utility* dengan *opt-in*, dan *handoff to app* tersedia di *sandbox*?
3. **Status fitur slide:** Apakah *cross-session memory* (`P01 h.19`) dan *3P auth/webview* (`P01 h.21`) benar tersedia di API atau sekadar ilustrasi konsep?
4. **Aturan baseline & slide h.15:** Apakah diperbolehkan memakai rumus impas dan desain pilot bila brand tidak memberi angka baseline? Dan apakah kolom *Product* pada `P01 h.15` memang kesalahan salin slide?

### Aturan Decision Gate (`HM04-plan.md` §1.3)
| Kondisi Jawaban Mentor tentang Finance / API | Rekomendasi Provisional | Keterangan Pengisian Form (`P01 h.5`) |
|---|---|---|
| **Pertanyaan belum terjawab / mentor tidak tegas (*unresolved*)** | **MyRepublic** (Utama provisional); **SIMinvest hanya sebagai wacana cadangan jika kelak platform & data lolos** | Jangan memilih vertikal Finance atas dasar dugaan. Usulan: pilih **1** (`MyRepublic`). |
| **Mentor konfirmasi Finance tidak punya jalur MBA** | **MyRepublic** (Utama); cadangan beralih ke **ESTABIZ** | Pilih **1** (`MyRepublic`) agar tidak tertugaskan ke opsi yang terblokir. |
| **Finance hanya jalan untuk demo/sandbox; produksi tetap diblokir** | **MyRepublic** (Utama); SIMinvest hanya cadangan dengan risiko eksplisit | Usulan: pilih **1** (`MyRepublic`). |
| **Mentor konfirmasi ada jalur MBA resmi untuk Finance sampai produksi** | **MyRepublic atau SIMinvest** — diputuskan oleh **akses responden 48 jam** & ketersediaan data | Pilih **2** hanya jika seluruh tim siap mengerjakan salah satunya secara acak oleh panitia. |

---

## 7. Daftar Kebutuhan Data Paling Berguna (Diurutkan)

**Kode urgensi:** **[D]** = menentukan keputusan sebelum isi form `16 Des 21.00 WIB`; **[T]** = untuk penyusunan tesis/proposal setelah assignment `17 Des 12.00 WIB`.

### Urutan 1 — Dari Anggota Tim (`[D]` sebelum 16 Des 21.00)
1. **Akses calon responden (status saat ini: belum diketahui):** Perkiraan jumlah orang yang realistis bisa dihubungi dalam 48 jam (17–19 Des)—pisahkan antara *"bisa dihubungi"* dan *"sudah bersedia"*, tanpa nama/nomor—untuk dua segmen:
   - Pengguna ISP fiber (MyRepublic atau sejenis) yang mengalami gangguan internet dalam 3 bulan terakhir.
   - Pengguna aplikasi investasi ritel yang berhenti di KYC/RDN atau sudah disetujui tetapi belum transaksi.
2. **Akses domain/jalur brand & catatan mentorship 15 Des:** Adakah anggota yang punya pengalaman domain atau kontak resmi (tanpa PII), serta apakah ada catatan tertulis dari *business mentorship* 15 Des 16.00 WIB?
3. **Tata kelola form & ketersediaan kerja `[D/T]`:** Penentuan PIC pengisi form + cadangan, kesepakatan memilih 1 atau 2 opsi, serta jadwal ketersediaan anggota 17–30 Des (khususnya 24–26 Des).

### Urutan 2 — Dari Mentor / Panitia (`[D]` pada Tech Mentorship 16 Des 16.00)
1. Kepastian kelayakan vertikal **Finance** pada API MBA hackathon dan status produksinya.
2. Dukungan event eksternal/webhook, pesan proaktif/*opt-in*, *handoff to app*, memori lintas sesi, dan *3P auth webview*.
3. Penerimaan juri terhadap model rumus impas + proksi jika baseline brand tidak disediakan, serta klarifikasi kolom *Product* `P01 h.15`, bobot 6-stage loop untuk *after-sales*, dan aturan pemakaian/disclosure AI untuk naskah proposal `[T]`.

### Urutan 3 — Dari Brand / Data Owner (hanya lewat panitia, setelah assignment `[T]`)
- **Jika MyRepublic:** Volume insiden/tiket bulanan, rasio kontak ulang ≤72 jam, porsi kunjungan teknisi sia-sia, biaya per kontak CS & per kunjungan, *churn* pelanggan terdampak vs normal, margin kontribusi per pelanggan/bulan (`M_sisa`), status API ODP/ETA teknisi, apakah nomor WA resmi sudah memakai agen AI lain (`E08`), status *opt-in*.
- **Jika SIMinvest:** Jumlah instalasi/bulan, rincian kode penolakan KYC, jumlah KYC macet, komisi/kontribusi bersih per investor aktif 90 hari, status agen AI pada nomor SiMona, status *opt-in* WA, dan jalur kepatuhan Finance.

### Urutan 4 — Dari Responden (setelah assignment `[T]`, mengikuti panduan netral `docs/05-BUKTI.md`)
- **MyRepublic:** Kronologi gangguan terakhir, urutan kanal yang dihubungi, berapa kali mengulang cerita, info paling ditunggu, apakah tautan status non-AI saja sudah cukup, niat pindah ISP, kenyamanan menerima kabar proaktif di WA.
- **SIMinvest:** Titik berhenti terakhir saat daftar, alasan sebenarnya (bingung langkah, belum punya dana, atau ragu), tingkat kecurigaan terhadap pesan WA mengatasnamakan sekuritas, dan data apa yang **tidak** bersedia dibagikan lewat chat.

---

## 8. Langkah Claude Berikutnya Setelah Ide Dipilih Tim (Ringkas)

Sesuai protokol `.orchestration/ROUTING.md` dan `HM04-plan.md` §7, **jangan jalankan reviewer sekarang**; setelah tim mengunci ide dan assignment diumumkan (`17 Des 12.00 WIB`), alur kerja dengan Claude berjalan bertahap sebagai berikut:
1. **Penyusunan & *Planner Review* (`HM04` + input baru):** Setelah jawaban mentor dan hasil verifikasi sumber kanonik (`HM05-report` eksekutor pasca-assignment, panduan wawancara netral, serta model dampak/xlsx) terkumpul, **Planner Claude** meninjau konsistensi tesis, pemetaan 6 tahap loop, dan struktur 8 bagian `proposal/OUTLINE.md` sebelum penulisan draf utuh.
2. **Pembekuan Draf (*Freeze*):** Editor tunggal tim menggabungkan naskah 9 halaman isi + appendix (`DESIGN.md`) menjadi **versi beku (`v1`)** — tidak ada lagi perubahan di balik layar saat audit berjalan.
3. **Review Independen pada Sesi Baru Claude:** Buka **sesi Claude baru yang terpisah** (bukan sesi planner sebelumnya, tanpa melihat rasional pembuat/penulis) dengan membawa **naskah beku + rubrik `P01 h.25` + `P01` + sumber kanonik** untuk mengaudit label bukti (`[Fakta-V]` vs `[HM03-snippet]` vs `[Asumsi]`), aritmetika, penyebut KPI, dan klaim kepatuhan platform Meta, lalu menghasilkan daftar temuan per halaman dan maksimal tiga koreksi terbesar sebelum revisi final tim.
