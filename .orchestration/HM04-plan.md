# HM04 — Rencana ide awal & kebutuhan data (planner)

**Peran:** Planner Claude Opus 5.5. **Status:** bahan diskusi, bukan keputusan tim. Pilihan form, brand, dan submission tetap keputusan tim (P01 h.5; `docs/04-SELEKSI.md`: BELUM MEMILIH).
**Tanggal kerja:** 15 Des 2026 WIB. **Penulis tunggal** berkas ini. Tidak ada berkas kerja/sumber lain yang diubah.

**Label status** (pemetaan ke `docs/05-BUKTI.md`: Fakta-V/HM03-snippet → eksternal; Inferensi/Asumsi/Belum-V → hipotesis; Brief → brief):
- **[Brief]** — tertulis di P01, bukan hasil validasi.
- **[Fakta-V]** — saya baca sendiri di halaman sumber primer.
- **[HM03-snippet]** — dikutip HM03 lewat URL redirect pencarian; halaman penuhnya belum diverifikasi.
- **[Inferensi]** — turunan logis dari sumber.
- **[Asumsi]** — angka atau keadaan kerja yang belum didukung data.
- **[Belum-V]** — klaim kemampuan atau perilaku yang belum terkonfirmasi.

---

## 0. Ringkasan (BLUF)

1. **Rekomendasi provisional: ide utama MyRepublic.** MBA menjaga satu "kasus gangguan" dari laporan pertama sampai pelanggan sendiri mengonfirmasi koneksinya pulih. **Cadangan bersyarat: SIMinvest**, yaitu pemulihan KYC yang macet atau ditolak dan aktivasi transaksi pertama. Jika mentor menyatakan vertikal Finance tidak punya jalur MBA, cadangan beralih ke **ESTABIZ**.
2. **Temuan penentu yang sudah saya verifikasi.** Dokumentasi resmi Meta menulis: *"all verticals are supported except Finance, Government, Health, Alcohol, Gambling, over-the-counter drugs, and matrimony services"*. Halaman yang sama juga mensyaratkan nomor itu *"not already running another AI agent"* [Fakta-V, S-M1].
   - Di sisi lain, P01 h.15 meminta SIMinvest memakai *"a compliant, AI-powered Meta Business Agent on WhatsApp"* [Brief].
   - Ketegangan ini **tidak bisa** saya selesaikan dari meja. Jawabannya datang di tech mentorship 16 Des 16.00, sebelum batas internal form 21.00.
3. **Skor berbobot tetap bertumpuk** setelah saya hitung ulang (§1.4). Jadi rekomendasi ini **bukan** soal "skor lebih tinggi". Dasarnya profil risiko:
   - Kelemahan MyRepublic (tidak ada angka baseline) bisa ditambal tim dengan rumus impas, proksi publik, dan desain pilot.
   - Kelemahan SIMinvest (eligibility platform) tidak bisa diperbaiki tim.
4. **Audit HM03.** Aritmetika dasar HM03 benar (CAC Rp166.667; 18 × Rp406 = Rp7.308). Tetapi ada empat kesalahan:
   - **Penyebut pesan salah.** HM03 memakai 9 orang yang mulai KYC, padahal penyebut yang tepat adalah ≈5,75 orang yang benar-benar eligible.
   - **Perbandingan beda satuan.** Penurunan CAC per pengguna dibandingkan dengan total biaya pesan per kohort.
   - **Biaya intervensi tidak masuk** pembilang CAC.
   - **Skenario +2 agresif.** Angka itu sama dengan ≈66% dari plafon cakupan versi HM03, atau ≈51% dari plafon penuh brief.

   Rincian di §5.

---

## 1. Rekomendasi provisional

### 1.1 Utama — MyRepublic: "satu gangguan, satu utas, ditutup oleh pelanggan"

**Alasan**
- **Platform bersih dan terverifikasi.** Telekomunikasi tidak masuk daftar pengecualian vertikal [Fakta-V, S-M1].
- **Pola yang dibutuhkan didukung dokumen resmi.** Halaman resmi menyebut *"your own APIs and webhook subscriptions so the agent can take actions and listen to events"* dan *"Hand off to your app"* [Fakta-V, S-M1]. Ini persis pola pemicu event status teknisi dan eskalasi.
- **Brief sudah mendefinisikan hasil yang terverifikasi.** P01 h.11 menulis: *"from instant diagnosis and live technician updates to verified resolution"* [Brief]. Ini cocok dengan prinsip `02-ARCHITECTURE.md`: jangan menyatakan sukses tanpa konfirmasi sistem.
- **Diferensiasi terhadap otomasi biasa jelas.** Konteks dibawa dari diagnosis sampai penutupan, dan loop ditutup oleh pengguna. Rubrik Solution berbobot 20%.
- **Calon responden kemungkinan luas**, karena pengguna ISP fiber mana pun pernah mengalami gangguan. Ini **[Asumsi]** dan harus dikonfirmasi Aghis (Q1).

**Bantahan terkuat**
- Brief tidak memuat satu angka pun.
- Business Model & Measurable Impact (15%) dan Market (10%) harus dibangun dari proksi dan asumsi.
- Juri bisa menilai ide ini sebagai "CS bot + status tracker" yang sudah umum.
- Fokus pada Post-Purchase membuat enam tahap loop terlihat tipis.
- Status lapangan yang disimulasikan bisa terkesan "janji integrasi". Padahal kualitas data teknisi asli justru penentu nilainya.
- Tanpa data brand, klaim penurunan churn hanya hipotesis.

**Bukti yang membalik rekomendasi**
- (a) Mentor mengonfirmasi ada jalur MBA resmi untuk vertikal Finance yang berlaku sampai deployment brand, bukan hanya demo. Dalam kasus ini SIMinvest naik menjadi utama karena funnel-nya terukur.
- (b) Aghis/tim melaporkan kurang dari 3 orang yang realistis bisa dihubungi dalam 48 jam untuk segmen ISP. Pada saat yang sama akses ke investor pemula lebih baik.
- (c) Mentor menyatakan event eksternal, webhook, atau pesan proaktif tidak tersedia di API hackathon.

**Caveat (berlaku untuk semua brand, bukan pembalik):** jika nomor WA brand sudah menjalankan agen AI lain, dokumen resmi menyatakan MBA terhalang [Fakta-V]. Ini masuk bagian kelayakan produksi, bukan blocker demo.

### 1.2 Cadangan bersyarat — SIMinvest (atau ESTABIZ)

**Alasan SIMinvest**
- Funnel brief paling terukur di antara keenam brief: 100 instalasi → 42 → 9 → 7 → 5 → 3, CAC Rp166.667 [Brief, aritmetika dicek §5].
- Pertanyaan brief menyebut eksplisit tiga titik intervensi: KYC yang *stalled*, KYC yang *data-rejected*, dan *first trade* [Brief].
- Slide Movida (P01 h.21) mencontohkan selfie lewat *"3P authentication"*. Tetapi slide itu ditandai *"Designs are illustrative"* [Brief].

**Bantahan terkuat**
- Vertikal Finance dikecualikan dari MBA di dokumen resmi [Fakta-V].
- Jalur pengganti "Cloud API + agen pihak ketiga" **bukan MBA**. Pada satu nomor pun keduanya tidak bisa berjalan bersama [Fakta-V]. Ini melemahkan aspek Meta Technology (15%) dan Feasibility (10%).
- Ada peringatan penipuan grup WA yang mengatasnamakan SIMinvest [HM03-snippet]. Pesan WA proaktif bisa dicurigai pengguna.
- Banyak tim mungkin tertarik ke brief berangka ini. Itu **[Asumsi]**: tidak ada data peminat, jadi jangan dijadikan alasan.

**Bukti yang membalik**
- Mentor menyatakan Finance tidak punya jalur MBA sama sekali. Ganti cadangan ke ESTABIZ.
- Sebaliknya, lihat butir (a) di §1.1.

**Mengapa ESTABIZ menjadi cadangan kedua**
- Vertikal aman [Fakta-V].
- Brief meminta seluruh *6-stage loop*, dan itu paling selaras dengan slide kapabilitas MBA: rekomendasi, *in-thread commerce*, *re-engagement* (P01 h.18–20) [Brief].
- Kelemahannya: bukti masalah publik tipis [HM03-snippet] dan responden UMKM pembeli ICT sulit dijangkau [Asumsi].

### 1.3 Aturan keputusan setelah tech mentorship (16 Des, usulan untuk tim)

| Jawaban mentor tentang Finance | Utama | Cadangan | Catatan form |
|---|---|---|---|
| Ada jalur MBA resmi untuk brand Finance, sampai produksi | SIMinvest atau MyRepublic, ditentukan akses responden (Q1) | Yang lain | Pilih dua hanya bila tim rela mengerjakan keduanya (P01 h.5) |
| Hanya sandbox/demo; produksi tetap terkecualikan | MyRepublic | SIMinvest, dengan bagian risiko eksplisit | Usulan: pilih **satu** |
| Tidak ada jalur | MyRepublic | ESTABIZ | Usulan: pilih **satu** |
| Mentor tidak menjawab tegas | MyRepublic | Tunda; jangan memilih Finance atas dasar dugaan | Usulan: pilih **satu** |

### 1.4 Skor berbobot dihitung ulang: koreksi terhadap HM03

Rumus `04-SELEKSI.md` dengan bobot P01 h.25. `?` diberi rentang 1–5. Ini nilai planner untuk desk research, **bukan** prediksi juri.

| Aspek (bobot) | MyRepublic | SIMinvest | ESTABIZ | Alasan koreksi |
|---|---:|---:|---:|---|
| Problem 15 | 3 | 4 | 2 | MyR diturunkan dari 4 karena keluhan publiknya masih [HM03-snippet]. SIM tetap 4 karena funnel brief konkret. |
| Solution 20 | ? | ? | ? | Belum ada uji pengguna. |
| Meta Tech 15 | 4 | 2 | 4 | SIM turun karena pengecualian Finance [Fakta-V]. MyR dan ESTABIZ didukung webhook dan handoff [Fakta-V]. |
| Market 10 | ? | ? | ? | HM03 memberi ESTABIZ 4 dari jumlah UMKM makro. Itu total pasar, bukan pasar terjangkau; dikoreksi menjadi `?`. KSEI untuk SIM juga [HM03-snippet]. |
| Impact 15 | ? | 4 | ? | Hanya SIM yang punya funnel dan CAC. |
| Adoption 10 | 3 | ? | ? | SIM terganggu risiko kepercayaan akibat penipuan WA. |
| Feasibility 10 | ? | ? | ? | Bergantung pada API hackathon. |
| Team 5 | 3 | 3 | 3 | Dianggap setara. |
| **Terisi** | 30,0 | 33,0 | 21,0 | |
| **Rentang (titik tengah)** | **41–85 (63)** | **43–83 (63)** | **34–86 (60)** | Semua bertumpuk; tidak ada ranking. |

Contoh aritmetika MyRepublic: (15×3 + 15×4 + 10×3 + 5×3)/5 = 150/5 = 30. Bobot `?` = 55. Rentangnya 30 + 55×1/5 = 41 sampai 30 + 55 = 85.

Jika mentor mengonfirmasi Finance (Meta Tech SIM = 4), SIMinvest menjadi 49–89 (69). Rentangnya masih bertumpuk.

**Koreksi lain atas HM03**
- Kolom Product di h.15 disebut HM03 "terkonfirmasi kesalahan salin". Dokumen lokal hanya menulis "menyerupai … konfirmasi ke mentor". Statusnya **dugaan salin**. Saya membaca h.14 dan h.15: ketiga butir Product (pembiayaan mobil, pinjaman BPKB, pembiayaan haji) identik kata per kata. Faktanya identik; penyebabnya belum dikonfirmasi panitia.
- "Akses responden mudah" masih [Asumsi].
- Klaim "OJK melarang AI memberi saran saham" belum bersumber. Jangan masuk naskah sebelum diverifikasi.

---

## 2. Kartu ide (tiga alternatif)

### 2.1 MyRepublic — kasus gangguan berkelanjutan

| Komponen | Isi |
|---|---|
| Segmen | Pelanggan residensial MyRepublic Fiber yang sedang mengalami gangguan (LOS atau latensi), dengan prioritas pada gangguan berulang atau yang menunggu teknisi. Persona WFH/gamer berasal dari brief, belum dari wawancara. |
| Masalah | Kontak lewat banyak kanal, antrean, troubleshooting dasar yang diulang, tidak ada kabar soal maintenance atau keterlambatan teknisi, berujung kecemasan dan churn [Brief h.11]. Keluhan publik serupa [HM03-snippet]. |
| Pemicu | (1) Chat masuk "internet mati". (2) Event dari backend: gangguan area/ODP, maintenance terjadwal, ETA teknisi berubah, tiket ditandai selesai. |
| Intervensi MBA | 1. Cocokkan nomor WA dengan akun, tanpa ID sensitif. 2. Cek status gangguan area lewat API brand. 3. Jika gangguan massal: beri tahu dan beri ETA, **jangan** minta troubleshooting dan jangan buat tiket ganda. 4. Jika bukan: triase sesuai kondisi lampu modem, lalu buat **satu** tiket yang membawa konteks. 5. Kirim kabar saat ETA berubah (template utility, perlu opt-in). 6. Setelah teknisi selesai, tanyakan "sudah normal?". Tiket ditutup hanya bila **sistem dan pengguna** sama-sama mengonfirmasi. Jika tidak, buka ulang dengan konteks lengkap. |
| Hasil terverifikasi | Status tiket atau gangguan dari sistem ditambah konfirmasi pengguna. Bisa diperkuat status line/ONT bila API-nya tersedia [Belum-V]. |
| Fallback manusia | Diserahkan ke petugas beserta ringkasan bila: dua kali troubleshooting gagal, gangguan berulang N kali dalam 30 hari, permintaan kompensasi atau keluhan formal, emosi tinggi, atau pengguna meminta. |
| Alternatif non-AI | Blast SMS/WA per area gangguan, ditambah tautan pelacakan tiket dan menu bot statis (bot Telegram sudah ada [HM03-snippet]). **Uji BR3:** jika status gangguan dan tautan pelacak saja sudah menghapus kecemasan, AI tidak perlu ditambahkan. |
| KPI / penyebut / periode | **Utama:** kontak ulang ≤72 jam per **insiden unik** (30 hari). **Sekunder:** kunjungan teknisi yang sebenarnya tidak perlu per kunjungan; tiket dibuka ulang ≤7 hari per tiket ditutup. **Hasil lanjut:** churn 60/90 hari per **pelanggan unik terdampak**, pilot vs kontrol. **Guardrail:** waktu sampai ke manusia, opt-out, salah klaim "sudah pulih". |
| Dependensi / batas | API status gangguan/ODP, ticketing/field service, pemetaan nomor WA ke akun, opt-in untuk pesan proaktif. Webhook MBA ada [Fakta-V]; kemampuan spesifik API hackathon belum diketahui [Belum-V]. Nomor WA brand belum diketahui apakah sudah memakai agen AI lain. Data dummy diperbolehkan (P01 h.16). Memori lintas sesi bersumber dari slide marketing h.19, bukan dokumen developer [Belum-V]. |

### 2.2 SIMinvest — pemulihan KYC dan transaksi pertama

| Komponen | Isi |
|---|---|
| Segmen | Pengguna baru dari iklan digital (investor pemula Gen Z/Milenial) [Brief] di tiga titik: KYC macet, KYC ditolak karena data yang bisa diperbaiki, dan sudah disetujui tetapi belum transaksi. |
| Masalah | Funnel bocor. 25% KYC yang selesai gagal karena data buruk, tanpa jalur pemulihan; 41% yang disetujui tidak pernah bertransaksi [Brief h.15]. |
| Pemicu | Event aplikasi: KYC mulai tetapi diam X jam; KYC ditolak dengan kode alasan; akun/RDN aktif tetapi belum deposit setelah D hari. Hanya untuk pengguna yang memberi opt-in WA di aplikasi. |
| Intervensi MBA | Menjelaskan alasan spesifik (mis. "foto KTP buram", "nama rekening beda ejaan"), lalu memberi deep link ke langkah yang tepat di aplikasi. **Tidak meminta KTP/NPWP di chat** (lihat batas PII di HM03 [HM03-snippet]; pola Movida h.21 [Brief, ilustratif]). Untuk pengguna pasif: menjawab soal cara top-up RDN, nominal minimum, dan legalitas OJK sebagai edukasi, bukan rekomendasi efek. |
| Hasil terverifikasi | Event sistem: KYC dikirim ulang lalu disetujui; deposit atau order pertama. |
| Fallback manusia | Ke CS (call center/SiMona) bila: dua kali gagal validasi, ketidaksesuaian data bank yang butuh dokumen, sengketa, laporan penipuan, atau pengguna meminta. |
| Alternatif non-AI | Push/email dengan kode alasan spesifik, checklist dalam aplikasi atau OCR pre-check, template WA dengan deep link. **Ancaman terbesar:** template kode alasan bisa menghasilkan sebagian besar efeknya. |
| KPI / penyebut / periode | KYC pulih = dikirim ulang dan disetujui ≤14 hari / ditolak karena data yang bisa diperbaiki. KYC macet selesai ≤7 hari / macet. Transaksi pertama ≤30 hari / disetujui. CAC per pengguna bertransaksi per kohort. **Guardrail:** blokir/opt-out, laporan penipuan, insiden PII di chat = 0. |
| Dependensi / batas | **Eligibility vertikal Finance** [Fakta-V: terkecualikan]. Webhook kode alasan KYC, status RDN, event deposit/order, deep link, opt-in, centang hijau/akun bisnis resmi untuk melawan kesan penipuan. Rujukan regulasi OJK soal saran investasi masih [Belum-V]. |

### 2.3 ESTABIZ — konsultasi kebutuhan UMKM sampai order berulang

| Komponen | Isi |
|---|---|
| Segmen | Pemilik/admin UMKM yang membeli paket data, SIM korporat, atau lisensi [Brief h.10]. Ukuran usaha 5–50 karyawan berasal dari HM03 [Asumsi]. |
| Masalah | *Decision fatigue* pada katalog web; kanal digital (top-up) dan fisik (SIM) yang terpisah memicu keranjang ditinggal dan pembelian ulang yang hilang [Brief]. Bukti publik tipis. |
| Pemicu | Iklan click-to-WhatsApp atau entri dari web; keranjang ditinggal; kuota/lisensi hampir habis. |
| Intervensi MBA | 3–4 pertanyaan kebutuhan, 2–3 bundel dari katalog resmi, checkout atau tautan bayar, satu utas yang mengikuti aktivasi digital sekaligus pengiriman SIM fisik, lalu pengingat perpanjangan. |
| Hasil terverifikasi | Order lunas, aktivasi terkonfirmasi, dan/atau SIM diterima. |
| Fallback manusia | Account manager untuk pesanan besar, harga khusus, atau keluhan pengiriman. |
| Alternatif non-AI | Kuis 4 pertanyaan atau halaman bundel per tipe usaha; katalog WA ditambah template pengingat keranjang. |
| KPI / penyebut / periode | Konversi konsultasi ke pembayaran per **sesi konsultasi unik** (30 hari); pemulihan per keranjang ditinggal; order ulang per akun aktif (90 hari). |
| Dependensi / batas | Katalog dan harga B2B, provisioning, pelacakan kurir, pembayaran. Pembayaran di dalam utas belum terverifikasi untuk Indonesia [Belum-V]. |

Tiga brief lain tidak didalami. **Sekuritas** mirip SIMinvest tetapi tanpa funnel biaya, dan risiko Finance-nya sama. **Multifinance** menghadapi vertikal Finance, larangan penagihan, dan alternatif template utility yang hampir setara [HM03-snippet]. **GWS** kemungkinan besar masuk kategori Health/OTC [Inferensi; kategori bisnis WA-nya belum diketahui], yang ada di daftar pengecualian [Fakta-V], ditambah risiko klinis.

---

## 3. Concept brief / elevator pitch 60 detik — **HIPOTESIS, bukan hasil wawancara**

> "Saat internet rumah mati, pelanggan MyRepublic biasanya menghubungi beberapa kanal, mengulang langkah reset yang sama, lalu menunggu teknisi tanpa kabar. Itu masalah yang ditulis di brief, dan **akan kami uji lewat wawancara**. Usulan kami: satu kasus gangguan di satu utas WhatsApp. Meta Business Agent lebih dulu mengecek apakah ada gangguan di area pelanggan. Kalau ada, pelanggan langsung diberi tahu dan tidak disuruh troubleshooting sia-sia. Kalau tidak, MBA memandu langkah sesuai kondisi modem dan membuat satu tiket yang membawa seluruh konteks. Setiap perubahan jadwal teknisi dikirim otomatis. Kasus baru ditutup setelah sistem **dan** pelanggan sama-sama mengonfirmasi koneksi pulih. Kalau tidak pulih, petugas manusia menerima ringkasan lengkap. Kami akan mengukur kontak ulang dalam 72 jam per insiden dan churn pelanggan terdampak, dibandingkan dengan notifikasi status biasa. Kalau notifikasi biasa sama efektifnya, kami tidak akan memaksakan AI."

(±145 kata. Angka dan persona belum boleh diucapkan sebagai fakta.)

---

## 4. Data yang kurang dan pertanyaan, diurutkan

**Kode:** **D** = menentukan keputusan, dibutuhkan sebelum form 16 Des 21.00. **T** = bisa menunggu sampai setelah assignment 17 Des 12.00.

### (a) Tim/anggota
1. **D** — Jumlah calon responden yang realistis dalam 48 jam per segmen. Pisahkan "bisa dihubungi" dan "sudah bersedia". Tanpa nama. Segmennya: pengguna ISP fiber (MyRepublic atau sejenis) yang mengalami gangguan dalam 3 bulan terakhir; pengguna app investasi yang berhenti di KYC atau belum transaksi; pemilik UMKM yang membeli paket data/lisensi.
2. **D** — Apakah ada anggota yang punya pengalaman domain atau jalur resmi ke brand (telco/fintech)?
3. **D** — Siapa PIC form dan siapa cadangannya; aturan memilih satu atau dua.
4. **T** — Ketersediaan 17–30 Des (terutama 24–26 Des) dan kompetensi untuk lima bidang di `06-RENCANA`.

### (b) Mentor/panitia — tech mentorship 16 Des 16.00
1. **D** — Apakah "API MBA Hackathon Day" adalah Meta Business Agent native? Apakah nomor uji tunduk pada aturan vertikal (Finance/Health)? Untuk brief Sinar Mas, jalur produksi apa yang dianggap layak oleh juri?
2. **D** — Apakah event eksternal atau webhook bisa memicu pesan proaktif? Bagaimana template dan opt-in di sandbox? Apakah *handoff to app* bisa diuji?
3. **D** — Apakah memori lintas sesi (h.19) dan 3P auth/webview (h.21) adalah fitur resmi yang tersedia, atau hanya ilustrasi?
4. **D** — Apakah boleh memakai asumsi berlabel, rumus impas, dan desain pilot bila brand tidak memberi baseline? Apakah brand akan memberi data selama fase proposal?
5. **T** — Kolom Product di h.15: salah salin? Apakah enam tahap loop wajib berbobot sama? Apa aturan dan disclosure penggunaan AI generatif dalam proposal?

### (c) Brand/data owner — lewat panitia saja, setelah assignment, **T** kecuali disebut lain
- **MyRepublic:** volume tiket gangguan per bulan; kontak ulang ≤72 jam; porsi kunjungan teknisi yang tidak perlu; biaya per kontak CS dan per kunjungan; churn pelanggan terdampak vs tidak terdampak; margin kontribusi per pelanggan per bulan (bukan ARPU); ketersediaan API status ODP dan ETA teknisi; apakah nomor WA sudah memakai vendor AI lain; status opt-in.
- **SIMinvest:** instalasi per bulan; rincian kode alasan penolakan KYC; jumlah KYC macet; komisi atau kontribusi bersih per investor aktif dalam 90 hari; opt-in WA; status agen di nomor SiMona; jalur eligibility Finance.
- **ESTABIZ:** sesi, keranjang ditinggal, nilai pesanan rata-rata (AOV), margin kotor, order ulang.

### (d) Responden — setelah assignment, mengikuti panduan netral `05-BUKTI.md`
- **MyRepublic:** gangguan terakhir; kanal yang dicoba berurutan; berapa kali mengulang cerita; informasi apa yang paling ditunggu; apakah status saja sudah cukup; apakah pernah atau hampir pindah ISP; apakah nyaman menerima pesan proaktif.
- **SIMinvest:** langkah tempat berhenti; alasan sebenarnya (bingung, belum punya dana, takut); kecurigaan terhadap chat WA dari "sekuritas"; data apa yang **tidak** mau dibagikan di chat.
- Pertanyaan responden **T**: penting untuk tesis, tetapi tidak dibutuhkan untuk mengisi form.

---

## 5. Rencana hitung dampak

### 5.1 Formula umum (`02-ARCHITECTURE.md`)
- Dampak bersih per periode = N_eligible × Δr × kontribusi per tambahan sukses − biaya tambahan.
- Ambang Δr = biaya tambahan / (N × kontribusi), hanya bila penyebutnya positif.
- Δr dihitung **terhadap lengan non-AI**, bukan terhadap "tanpa apa-apa" (BR3).

**Definisi low/base/high** (dipakai untuk semua ide):
- **Low** = Δr = 0 relatif terhadap lengan non-AI (AI tidak menambah apa pun di atas template biasa). Ini batas bawah yang jujur sebelum ada data.
- **Base** = estimasi titik dari pilot atau benchmark bersumber.
- **High** = batas atas bukti, tidak boleh melebihi plafon aritmetika populasi eligible.
- Sebelum ada pilot atau benchmark bersumber, **jangan isi angka**. Tampilkan plafon dan ambang impas saja.

### 5.2 SIMinvest: audit dan hitungan yang didukung brief (per 100 instalasi, satu kohort)

**Penyebut eligible** [Brief h.15, Inferensi]
- Macet = 9 − 7 = **2**.
- Ditolak karena data yang bisa diperbaiki = 0,25 × 7 = **1,75**. Ini sejalan dengan total penolakan 2 dari 7 = 28,6%: porsi "bisa diperbaiki" adalah 1,75 dari 2. **Jadi bukan konflik**, seperti yang ditulis HM03, tetapi tetap konfirmasi definisinya.
- Disetujui tetapi pasif = 5 − 3 = **2**, yaitu 40%. Brief menulis 41% = 2,05; selisihnya pembulatan atau beda kohort.
- **Total ≈ 5,75 orang.**

**Plafon tambahan pengguna bertransaksi** (100% pulih; tingkat lanjutan memakai baseline [Asumsi]: disetujui 5/7, bertransaksi 3/5)
- Macet: 2 × 5/7 × 3/5 = 0,857.
- Ditolak: 1,75 × 3/5 = 1,05.
- Pasif: 2.
- **Plafon Δ = 3,907.** CAC iklan pada plafon = 500.000 / 6,907 ≈ **Rp72.390**.
- Plafon dalam cakupan HM03 (ditolak + pasif) = 3,05. HM03 tidak menghitung yang macet.

**Koreksi rumus CAC**
- CAC' = (Rp500.000 + C_int) / (3 + Δ), dengan C_int = total biaya intervensi kohort (pesan, biaya MBA/BSP bila ada, model, CS eskalasi, porsi integrasi).
- HM03 membandingkan penurunan CAC **per pengguna** (Rp41.667) dengan biaya pesan **per kohort** (Rp7.308). Itu beda satuan.
- Belanja iklan tidak turun. "Hemat CAC" bukan kas yang dihemat, kecuali anggaran iklan memang dipangkas.

**Ambang impas yang bisa dihitung tanpa margin**

Intervensi layak secara akuisisi bila **C_int / Δ < Rp166.667**, yaitu biaya per tambahan pengguna bertransaksi lebih murah daripada CAC berbayar saat ini. Asumsinya CAC marjinal = CAC rata-rata [Asumsi; sering tidak benar karena iklan biasanya makin mahal saat diskalakan].

| Δ per 100 instalasi (sensitivitas, bukan prediksi) | CAC iklan saja | Batas C_int per 100 instalasi | Batas C_int per orang eligible (÷5,75) |
|---:|---:|---:|---:|
| 0,25 | Rp153.846 | Rp41.667 | Rp7.246 |
| 0,5 | Rp142.857 | Rp83.333 | Rp14.493 |
| 1 | Rp125.000 | Rp166.667 | Rp28.986 |
| 2 | Rp100.000 | Rp333.333 | Rp57.971 |

**Audit biaya pesan HM03**
- 18 × Rp406 = Rp7.308 dan 18 × Rp667 = Rp12.006: **aritmetikanya benar**.
- **Penyebutnya salah**: 9 orang yang mulai KYC, padahal sasarannya 5,75 orang eligible.
- **Kurs tidak dicantumkan.** Kurs tersirat Rp14.240–16.240/USD.
- **Tarif USD 0,025/0,0411 masih [HM03-snippet].**
- **Kategori pesan belum pasti.** Dorongan transaksi pertama kemungkinan masuk *marketing*, bukan *utility* [Inferensi]. Pesan di dalam jendela layanan dan biaya MBA belum diverifikasi.
- **Rentang yang benar**: 5,75 × k pesan × Rp356–667.
  - k = 2 → **Rp4.094–7.670**.
  - k = 4 → **Rp8.188–15.341**.
- **Kesimpulan:** biaya pesan jauh di bawah batas impas, jadi **tidak menentukan**. Biaya tetap (integrasi, BSP, CS) dan volume instalasi bulanan (untuk amortisasi) yang menentukan. Keduanya tidak ada di brief.

**Tidak boleh diklaim:** laba atau ROI. Butuh kontribusi bersih per investor (komisi dikurangi biaya), tingkat kanibalisasi (pengguna yang akan bertransaksi sendiri), dan volume bulanan.

### 5.3 MyRepublic: hanya formula (brief tidak memuat angka)

- Bersih per bulan = N_insiden × Δr_ulang × C_kontak + N_kunjungan × Δr_tidakperlu × C_kunjungan + **N_pelanggan_terdampak_unik** × Δchurn × M_sisa − (C_var × N_insiden + C_tetap/periode).
- **Koreksi atas HM03:** churn harus dikalikan **pelanggan unik**, bukan N_tiket. Satu pelanggan bisa punya banyak tiket.
  - M_sisa adalah margin kontribusi untuk sisa umur pelanggan (6–12 bulan), bukan ARPU.
  - Penghematan kontak dan kunjungan harus diukur dalam satuan yang tidak tumpang tindih.
- **Ambang Δchurn** = (C_total − penghematan operasional) / (N_unik × M_sisa), bila penyebutnya positif. Jika penghematan operasional ≥ biaya, ide ini impas tanpa efek churn sama sekali. Ini argumen yang kuat bila datanya ada.
- **Variabel dan sumbernya:** semua dari brand, kecuali proksi publik.
  - Volume insiden, kontak ulang, kunjungan tidak perlu.
  - Biaya kontak dan biaya kunjungan.
  - Churn terdampak vs tidak terdampak.
  - Margin per pelanggan.
  - Tarif pesan dari halaman resmi pricing Meta (verifikasi langsung).
  - Proksi publik hanya untuk rentang berlabel: harga paket dari situs resmi untuk *batas atas* ARPU.

### 5.4 ESTABIZ: hanya formula
- Bersih = N_sesi × Δkonversi × margin kotor per order + N_akun × Δorder_ulang × margin − biaya.
- Semua input dari brand.

---

## 6. Pertanyaan grill untuk Aghis (maks 5; masing-masing dengan rekomendasi jawaban)

Setiap pertanyaan dipilih karena jawaban yang berbeda **mengubah** pilihan utama/cadangan atau rencana.

1. **[D, sebelum 16 Des 21.00] Dalam 48 jam (17–19 Des), berapa orang yang realistis bisa tim hubungi untuk: (a) pengguna ISP fiber yang mengalami gangguan dalam 3 bulan terakhir, (b) pengguna app investasi yang berhenti di KYC atau belum transaksi? Pisahkan "kenal" dan "sudah bersedia".**
   *Rekomendasi:* jawab dengan angka kasar per segmen. Jika (a) ≥5 dan (b) <3, MyRepublic semakin kuat. Jika sebaliknya, ini memicu pembalik (b) di §1.1.
2. **[D] Saat form diisi, tim memilih satu atau dua use case?**
   *Rekomendasi:* **satu**, kecuali mentor membuka jalur Finance dan tim benar-benar rela mengerjakan pilihan kedua. Dua pilihan berarti panitia bisa memberi yang mana saja (P01 h.5).
3. **[D] Apakah ada catatan business mentorship 15 Des 16.00 tentang data brand, baseline, atau eligibility vertikal?**
   *Rekomendasi:* jika tidak ada catatan tertulis, anggap belum ada jawaban dan bawa pertanyaan (b)1–4 ke tech mentorship. Jangan memakai ingatan lisan sebagai bukti.
4. **[D] Apakah ada anggota yang punya jalur resmi, pengalaman kerja, atau pengalaman pribadi kuat dengan salah satu brand atau domain (ISP, sekuritas, B2B telco)?**
   *Rekomendasi:* catat ada atau tidak saja, tanpa data pribadi. Jalur resmi ke data brand akan menaikkan brand itu, karena kelemahan utama semua kandidat adalah ketiadaan baseline.
5. **[D] Jika harus memilih, tim lebih rela menerima "angka brief kuat tetapi risiko platform di luar kendali" (SIMinvest), atau "platform bersih tetapi angka dibangun sendiri lewat rumus impas dan pilot" (MyRepublic)?**
   *Rekomendasi:* **MyRepublic.** Kekurangan angka bisa ditambal dengan kerja tim; eligibility tidak bisa. Jawaban sebaliknya hanya masuk akal bila mentor mengonfirmasi jalur Finance.

**Planner berhenti di sini dan menunggu jawaban Aghis lewat koordinator.** Tidak ada pertanyaan yang dikirim langsung ke siapa pun.

---

## 7. Rencana kerja setelah jawaban Aghis (handoff)

| # | Kapan (WIB) | Pemilik | Tugas | Input → output | Kriteria selesai |
|---|---|---|---|---|---|
| 1 | Begitu Aghis menjawab | Koordinator (langsung) | Perbarui §1.3 dengan jawaban Q1–Q5. Siapkan daftar pertanyaan mentor (§4b) untuk tim. | HM04 + jawaban → pesan ringkas ke tim (oleh manusia) | Pertanyaan D1–D4 ada di tangan peserta mentorship sebelum 16.00 |
| 2 | 16 Des ~17.30 | Koordinator + tim | Catat jawaban mentor **verbatim** dan terapkan aturan §1.3 | Catatan mentor → draf keputusan di `04-SELEKSI.md` (disetujui manusia) | Jawaban resmi dan dugaan dibedakan |
| 3 | 16 Des ≤21.00 | **PIC manusia** | Isi form. Anggota kedua memeriksa | — | Ada tanda terima. Agen tidak mengirim apa pun |
| 4 | Setelah tiket koordinator | Koordinator | Terapkan blok "Usulan entri 05-BUKTI" (§8) setelah memeriksanya | §8 → `docs/05-BUKTI.md` | ID stabil, satu klaim per ID |
| 5 | 17 Des 12.00+ | **Executor agy (HM05)** | Paket verifikasi sumber untuk brand yang ditugaskan: ganti semua URL redirect HM03 dengan URL kanonik + kutipan + tanggal akses; halaman pricing resmi Meta untuk ID; dokumen MBA tentang template/opt-in, handoff, webhook | HM03 §9 + HM04 → `.orchestration/HM05-report.md` | Setiap klaim yang dipakai berlabel Fakta-V atau dicoret; maks 12 pencarian |
| 6 | 17 Des | Executor agy (HM06) | Panduan wawancara netral + screener dari `05-BUKTI.md` dan §4d | → `.orchestration/HM06-report.md` | Tanpa pertanyaan menggiring; wawancara dilakukan oleh manusia |
| 7 | 18–19 Des | Executor agy (HM07, skill xlsx) | Model dampak dengan rumus §5. Sel input kosong atau berlabel sumber. Plafon dan ambang impas otomatis | → spreadsheet + laporan | Reviewer menghitung ulang satu skenario sampai cocok |
| 8 | Setelah 5–7 dibekukan | **Reviewer Claude sesi baru** (bukan sesi ini) | Audit label status, aritmetika, penyebut, dan klaim platform terhadap P01 + sumber kanonik | Versi beku + rubrik, tanpa rasional planner | Temuan per lokasi + tindakan koreksi; maks dua revisi |

**Format tiket** mengikuti `ROUTING.md`: ID, input, satu pertanyaan, batas, kriteria, path absolut laporan, marker `<ID> DONE`.

---

## 8. Usulan entri 05-BUKTI (untuk koordinator; **belum diterapkan**)

Kolom dan nilai status mengikuti `05-BUKTI.md`. URL meta-overview = https://developers.facebook.com/documentation/meta-business-agent/overview ("Build an AI agent for your business", Meta for Developers).

| ID | Klaim | Status | Sumber | Batas / tindakan | Tujuan |
|---|---|---|---|---|---|
| E06 | MBA tidak tersedia untuk vertikal Finance, Government, Health, Alcohol, Gambling, OTC drugs, matrimony | eksternal | meta-overview, bagian eligibility; diakses 15 Des 2026 | Endpoint eligibility adalah cek otoritatif; berlaku tidaknya di sandbox hackathon belum diketahui → tanya tech mentorship | Seleksi, Arsitektur |
| E07 | MBA dapat memakai API/webhook milik bisnis dan handoff ke aplikasi | eksternal | meta-overview; diakses 15 Des 2026 | Detail payload, template dan opt-in belum dibaca | Arsitektur |
| E08 | MBA tidak bisa berjalan di nomor yang sudah memakai agen AI lain | eksternal | meta-overview, bagian eligibility; diakses 15 Des 2026 | Status nomor WA brand belum diketahui → tanya brand via panitia | Arsitektur, Kelayakan |
| E09 | Brief SIMinvest meminta "compliant, AI-powered Meta Business Agent on WhatsApp" | konflik | P01 h.15 vs E06 | Klarifikasi di tech mentorship 16 Des | Seleksi |
| E10 | 25% gagal karena data buruk konsisten sebagai bagian dari 2/7 penolakan (≈1,75 dari 2) | hipotesis | P01 h.15 (aritmetika HM04 §5.2) | Konfirmasi definisi dan kohort ke brand | Masalah, KPI |
| E11 | Selfie lewat 3P authentication (Movida) | brief | P01 h.21 | Slide bertuliskan "Designs are illustrative"; bukan bukti kapabilitas API | Arsitektur |
| E12 | Memori lintas sesi (cross-session memory) | brief | P01 h.19 | Slide marketing; tidak disebut di meta-overview → verifikasi di dokumen developer | Solusi, Arsitektur |

---

## 9. Sumber dan limitasi

**Lokal**
- P01 `Screenshot 2026-12-14 151520.pdf`, dirender dan dibaca langsung: h.5, 10, 11, 14, 15, 16, 17, 18, 19, 20, 21, 25. Halaman 12–13 dan 22–24 tidak dibaca ulang; isinya diambil dari peta `00-analisis-referensi.md` dan HM03.
- W01 tidak dibaca (sumber turunan).
- `.orchestration/HM03-report.md`, `docs/00–06`, `proposal/OUTLINE.md`, `DESIGN.md`, `HANDOFF.md`, `.orchestration/ROUTING.md`.

**Eksternal** (1 pencarian, 1 halaman dibaca penuh)
- **S-M1** — Meta for Developers, "Build an AI agent for your business" (Meta Business Agent overview), https://developers.facebook.com/documentation/meta-business-agent/overview, diakses 15 Des 2026. Halaman tidak menampilkan tanggal pembaruan. Kutipan memakai teks di halaman.
- Hasil pencarian pendukung (tidak dibaca penuh): https://developers.facebook.com/documentation/meta-business-agent/quickstart, https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing/

**Limitasi**
- Klaim eksternal HM03 lainnya ([HM03-snippet]) tidak saya verifikasi.
- Tidak ada data brand atau riset primer.
- Seluruh skor adalah penilaian planner.
- Laju lanjutan funnel (5/7, 3/5) diasumsikan berlaku juga untuk pengguna yang dipulihkan.
- Akses responden belum dikonfirmasi Aghis.
- Skill grill-me tidak tersedia di sesi ini; formatnya ditiru manual.

**Stopped writing.**
