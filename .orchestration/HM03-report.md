# HM03 - Riset Komparatif Enam Kandidat Use Case (Pra-Diskusi Tim)

**Tanggal akses sumber eksternal:** 15 Desember 2026  
**Peran dokumen:** Bahan diskusi dan sintesis komparatif berbasis riset publik untuk rapat tim (FR1). **Dokumen ini bukan keputusan final dan bukan prediksi skor juri. Pilihan final tetap menjadi keputusan tim.**  
**Penanda status klaim yang digunakan di seluruh laporan:**
- **[Fakta]** — terverifikasi pada sumber publik primer/sekunder yang dikutip atau dokumen resmi panitia yang terbaca.
- **[Brief]** — tercantum dalam slide kick-off `P01` (`Screenshot 2026-12-14 151520.pdf`) atau ringkasan `W01` (`Ringkasan_ Martech Hackathon (1ENGAGE × Meta).docx`), **bukan hasil validasi tim**.
- **[Inferensi]** — kesimpulan logis dari gabungan fakta/brief yang masih harus diuji.
- **[Asumsi]** — perkiraan kerja atau sel yang belum memiliki data (`?`).

---

## 1. BLUF dan Rekomendasi Hipotesis Diskusi

1. **Temuan platform paling menentukan (harus dibawa ke Tech Mentorship 16 Des 16.00 WIB):**  
   Dokumentasi *eligibility* Meta memisahkan **Meta Business Agent (MBA / native Business AI)** pada WhatsApp Business Platform (Cloud API) dari penggunaan **WhatsApp Business Platform + agen AI pihak ketiga (3P)**. Pada pengecekan resmi `GET /{entity_id}/agent_eligibility`, **native MBA memblokir vertikal Finance, Health/Medical, dan Over-the-Counter (OTC) drugs** **[Fakta]** [S1, S2]. Sementara itu, **WhatsApp Business Messaging Policy** tetap mengizinkan institusi keuangan mengirim pesan layanan/peringatan jatuh tempo (*utility*), namun **melarang keras penagihan utang (*debt collection*)** dan **melarang pengiriman/permintaan nomor identitas sensitif (KTP, NPWP, kartu pembayaran, nomor rekening) langsung di chat** **[Fakta]** [S3, S4].  
   - **Implikasi:** Empat dari enam brief (**Sekuritas, SIMinvest, Multifinance, GWS Wellness**) berada di zona pembatasan vertikal atau PII. Hanya **MyRepublic** dan **ESTABIZ** yang bersih dari blokir vertikal tersebut **[Inferensi]**. Panitia menyatakan *"API MBA disediakan saat Hackathon Day"* (`P01 h.16`), sehingga tim wajib mengonfirmasi ke mentor Meta (Putra Arfiana) apakah *sandbox* hackathon mengizinkan vertikal keuangan/kesehatan atau menggunakan jalur Cloud API + 3P AI **[Asumsi/Tindakan Wajib]**.

2. **Tidak ada ranking pasti saat ini:**  
   Pada penilaian 8 kriteria `proposal/OUTLINE.md`, rentang sensitivitas keenam kandidat **saling bertumpuk** karena banyak sel masih bertanda `?` (butuh baseline internal brand, status API, dan wawancara pengguna). Mengurutkan peringkat tunggal sekarang akan menyesatkan **[Fakta metodologis]**.

3. **Rekomendasi maksimal dua kandidat sebagai hipotesis awal diskusi tim:**
   - **Kandidat Hipotesis A — MyRepublic (`P01 h.11`):** Unggul paling bersih di **kelayakan platform Meta** (non-restricted, tanpa PII sensitif/penagihan), memiliki **bukti keluhan publik nyata** (Media Konsumen, Kompas) mengenai gangguan *Loss of Signal* (LOS), jawaban CS yang dirasa *scripted*, dan jadwal teknisi yang molor, sudah memiliki kanal WhatsApp resmi (`08898 1500 818`), serta menawarkan **diferensiasi MBA yang jelas** (memori lintas-sesi insiden hingga konfirmasi pemulihan oleh pengguna). Akses responden pengguna ISP rumah relatif mudah dalam 48 jam **[Fakta + Inferensi]**.
   - **Kandidat Hipotesis B — SIMinvest (`P01 h.15`):** Unggul di **kuantifikasi dampak bisnis (`Business Model & Measurable Impact`, bobot 15%)** karena brief sudah memuat metrik funnel & CAC (`Rp5.000/instalasi`, `3%` transaksi, `CAC Rp166.000+`, `41%` disetujui belum transaksi, `25%` KYC gagal data buruk yang bisa diperbaiki), didukung pertumbuhan investor ritel KSEI (`20,35 juta SID` pada 2025) dan ulasan publik kendala e-KYC/RDN. Namun kandidat ini membawa **syarat mutlak**: vertikal Finance harus dikonfirmasi aman di Tech Mentorship 16 Des, alur perbaikan KTP/NPWP **wajib keluar ke 3P webview/deep-link** (meniru Movida `P01 h.21`), dan panitia perlu mengklarifikasi kesalahan salin kolom *Product* pada `P01 h.15` **[Fakta + Brief + Inferensi]**.
   - **Opsi cadangan bila vertikal Finance diblokir total oleh mentor:** **ESTABIZ (`P01 h.10`)** menggantikan SIMinvest sebagai pasangan diskusi kedua karena paling aman di kebijakan Meta, meskipun bukti masalah publiknya saat ini masih sangat tipis **[Inferensi]**.

---

## 2. Pembahasan Sumber Primer, Kebijakan Meta, dan Regulator

### 2.1 Perbedaan Meta Business Agent vs WhatsApp Business Platform + Agen 3P
| Aspek | Meta Business Agent (Native Business AI) | WhatsApp Business Platform (Cloud API) + Agen 3P | Konsekuensi bagi Kandidat |
|---|---|---|---|
| **Sifat layanan** | Asisten AI bawaan Meta di WhatsApp/Instagram yang dievaluasi per *phone number ID* via `GET /{entity_id}/agent_eligibility` **[Fakta]** [S1, S2] | Infrastruktur API pesan resmi (Cloud API) yang dihubungkan ke *orchestrator*/LLM pihak ketiga atau BSP **[Fakta]** [S1, S5] | Perlu tanya mentor apakah `API MBA` di `P01 h.16` memakai *native MBA* atau *Cloud API + 3P* |
| **Pembatas vertikal** | Memblokir **Finance, Government, Health/Medical, Alcohol, Gambling, OTC drugs, Matrimony** **[Fakta]** [S1] | Sektor keuangan diizinkan untuk *utility alerts* & layanan pelanggan; kesehatan dibatasi jika melanggar privasi medis/telemedicine **[Fakta]** [S3] | Native MBA berisiko menolak **Sekuritas, SIMinvest, Multifinance, GWS Wellness** |
| **Penagihan & Pinjaman** | Terblokir oleh kategori Finance **[Fakta]** [S1] | **Melarang keras** *payday loans, P2P lending,* dan **debt collection** (walau berizin lokal); pengingat jatuh tempo *utility* nasabah eksisting tetap butuh kehati-hatian agar tidak diklasifikasikan penagihan **[Fakta]** [S3, S4] | **Multifinance** paling rentan penolakan templat/banned WABA jika nadanya dianggap penagihan |
| **Data Sensitif / PII** | Terikat kebijakan messaging platform **[Inferensi]** | **Dilarang meminta/mengirim** nomor kartu pembayaran penuh, nomor rekening keuangan, atau **nomor ID pribadi (paspor/KTP/identitas nasional)** di chat **[Fakta]** [S3] | **Sekuritas & SIMinvest** tidak boleh meminta foto KTP/NPWP/selfie di thread WA; harus memakai *3P auth webview / deep-link* (`P01 h.21–22`) |
| **Produk Kesehatan/Wellness** | Terblokir kategori Health/Medical/OTC **[Fakta]** [S1] | **Commerce Policy** membatasi penjualan langsung perangkat medis/kit tes/produk kesehatan tertentu di katalog; klaim medis meningkatkan risiko penolakan/liabilitas **[Fakta]** [S6] | **GWS Wellness** (`wund+` wound spray HOCl & *scar gel* silikon medis) harus membatasi alur ke edukasi non-diagnosis dan *handoff* |

### 2.2 Regulator dan Statistik Resmi Indonesia (untuk Denominator & Kepatuhan)
- **POJK 22/2023 Pasal 62 (OJK):** Penagihan kredit/pembiayaan ke alamat penagihan/domisili konsumen hanya boleh dilakukan **Senin–Sabtu (di luar hari libur nasional) pukul 08.00–20.00 waktu setempat**, kecuali ada persetujuan/perjanjian konsumen sebelumnya. Dilarang memakai ancaman, kekerasan, mempermalukan, menghubungi selain konsumen (tanpa perjanjian), atau mengganggu terus-menerus **[Fakta]** [S7, S8].
- **Statistik Investor Pasar Modal (KSEI):** Total *Single Investor Identification* (SID) pasar modal Indonesia tumbuh dari **14,87 juta SID (2024)** menjadi **20,35 juta SID (2025, +36,82% yoy)** dan terus bertumbuh sepanjang 2026 **[Fakta]** [S9, S10].
- **Statistik Multifinance (OJK):** Piutang pembiayaan multifinance nasional mencapai **Rp521,07 triliun (Oktober 2026, +3,12% yoy)** dengan **NPF gross 2,94%** dan **NPF net 0,81%** **[Fakta]** [S11].
- **Penetrasi Internet & WhatsApp (APJII):** Penetrasi internet RI mencapai **79,5% (221,5 juta jiwa, 2024)** dan **81,72% (~235 juta jiwa, 2026)**; WhatsApp digunakan oleh **>98%** pengguna internet sebagai aplikasi percakapan utama **[Fakta]** [S12, S13, S14].
- **Jumlah UMKM Indonesia (Kemenkop UKM / SIDT-UMKM):** Estimasi makro total **64–65,5 juta unit usaha** (termasuk pertanian), sedangkan pendataan tunggal non-pertanian terverifikasi (**SIDT-UMKM**) per 31 Des 2025 mencatat **30.209.069 (~30,21 juta) unit usaha** (99,7% mikro) **[Fakta]** [S15, S16].
- **Tarif Pesan WhatsApp Business Platform Indonesia (`+62`):** pencarian menemukan estimasi sekunder sekitar **Marketing USD 0,0411** dan **Utility USD 0,0250** per pesan, dengan struktur biaya Meta/BSP yang perlu diperiksa di halaman pricing resmi sebelum dipakai untuk proposal. Angka ini **indikasi untuk sensitivitas kasar, bukan angka tervalidasi** [S5, S17].

### 2.3 Konflik Dokumen yang Ditemukan
1. **SIMinvest (`P01 h.15`):** Kolom *Product* tertulis produk Multifinance (*New & used car financing, BPKB collateral, Hajj financing*) yang sama persis dengan `P01 h.14`. Ini terkonfirmasi kesalahan salin pada slide panitia (`docs/00-analisis-referensi.md`); gunakan *Profile, Customer, Pain Points* SIMinvest dan konfirmasi ke mentor **[Fakta dokumen]**.
2. **SIMinvest (`P01 h.15` vs `E04`):** Brief menyebut 41% pengguna disetujui tidak bertransaksi pertama dan 25% KYC selesai gagal karena data buruk, sedangkan funnel bulat di kalimat sebelumnya menunjukkan 3 dari 5 disetujui bertransaksi (menyiratkan 40% belum transaksi) dan 2 dari 7 selesai KYC gagal (28,6%). Kemungkinan angka 41% dan 25% berasal dari kohort menyeluruh yang lebih besar **[Inferensi]**.

---

## 3. Matriks Perbandingan Enam Kandidat

Skala penilaian internal desk-research mengacu `docs/04-SELEKSI.md`: **1** = lemah/terhambat berat; **2** = lemah–sedang; **3** = masuk akal tetapi belum teruji; **4** = kuat dengan bukti eksternal/brief relevan; **5** = sangat kuat dengan bukti primer teruji; **`?`** = tidak cukup data tanpa riset pengguna/brand/mentor (rentang 1–5).

| Dimensi Perbandingan | ESTABIZ (`P01 h.10`) | MyRepublic (`P01 h.11`) | GWS Wellness (`P01 h.12`) | Sinar Mas Sekuritas (`P01 h.13`) | Sinar Mas Multifinance (`P01 h.14`) | SIMinvest (`P01 h.15`) |
|---|---|---|---|---|---|---|
| **Masalah inti [Brief]** | *Decision fatigue* katalog B2B & kanal digital/fisik terpisah | Gangguan berulang, dukungan terpecah, teknisi tanpa kabar | Malu bertanya topik sensitif & risiko salah SKU `wund+` | Drop-off di selfie/e-KYC, profil risiko, NPWP; tak ada follow-up per langkah | Lupa/kesulitan bayar cicilan; eskalasi mahal ke tele-collection/lapangan | Funnel bocor: CAC Rp166rb+, 25% KYC gagal data buruk, 41% approved pasif |
| **Kekuatan bukti publik [Fakta]** | **Lemah-sedang (2/5):** Situs `estabiz.xlsmart.co.id` & peluncuran resmi ada; keluhan UMKM spesifik nihil | **Kuat (4/5):** WA resmi ada; banyak keluhan publik konkret (Media Konsumen, Kompas) | **Sedang (3/5):** Produk `wund+` & `Oliv+` ada; keluhan publik salah SKU belum ditemukan | **Sedang (3/5):** Entitas resmi berizin OJK; kendala e-KYC/RDN muncul di ulasan ritel | **Sedang (3/5):** WA pengaduan & OJK/NPF ada; data porsi lupa vs gagal bayar nihil | **Kuat (4/5):** Funnel brief + ulasan Play/App Store (KYC/RDN) + risiko grup WA palsu + data KSEI |
| **Kelayakan platform Meta [Fakta/Inferensi]** | **Aman (4/5):** Vertikal B2B telko/SaaS tidak diblokir | **Aman (4/5):** Vertikal ISP tidak diblokir; tanpa PII sensitif | **Berisiko (2/5):** Blokir vertikal Health/OTC + Commerce Policy + risiko saran medis | **Tidak pasti (`?`):** Blokir vertikal Finance di native MBA + larangan PII KTP/NPWP di chat | **Berisiko (2/5):** Blokir Finance + larangan *debt collection* WA + aturan jam POJK 22/2023 | **Tidak pasti (`?`):** Blokir vertikal Finance di native MBA + larangan PII di chat (wajib 3P link) |
| **Diferensiasi MBA vs non-AI** | Sedang; rawan mirip form rekomendasi bertahap | **Tinggi;** memori konteks gangguan + update teknisi + tutup loop konfirmasi user | Sedang-tinggi; empati + penapisan tahap luka tanpa diagnosis, tapi risiko tinggi | Sedang; penjelasan istilah per langkah macet + pemicu ke 3P webview | **Lemah (2/5);** pengingat H-3/H-1 + VA mudah digantikan template Utility biasa | Sedang-tinggi; pemulihan *bad-data KYC* via 3P link + edukasi terarah ke order perdana |
| **Kesiapan angka dampak di brief** | Tidak ada baseline/target | Tidak ada baseline/target | Tidak ada baseline/target | Ada target (+15 pp), tanpa baseline/biaya | Ada target (+8 pp), tanpa baseline/biaya | **Ada funnel & CAC lengkap** (Rp5rb/install, 3% transaksi, 41%, 25%) |
| **Akses responden 48 jam [Asumsi/Belum diverifikasi]** | Sulit (pemilik UMKM pembeli B2B ICT spesifik) | **Mudah–sedang** (penghuni rumah/WFH/gamer pengguna fiber/ISP) | Sulit–sedang (pasien luka kronis/isu intim enggan terbuka) | Sedang–mudah (calon investor muda/mahasiswa) | Sulit–sedang (nasabah kredit/BPKB sering sensitif soal cicilan) | **Mudah–sedang** (pengguna app investasi ritel pemula/mahasiswa) |
| **Rentang skor 8 kriteria `OUTLINE.md`** | **40,0 – 84,0** (mid 62,0) | **46,0 – 90,0** (mid 68,0) | **31,0 – 83,0** (mid 57,0) | **38,0 – 86,0** (mid 62,0) | **43,0 – 63,0** (mid 53,0) | **50,0 – 86,0** (mid 68,0) |

---

## 4. Evaluasi Mendalam Keenam Kandidat

### 4.1 MyRepublic (by MoraRepublic) — *Kandidat Hipotesis A*
- **Pain point brief `[Brief]`:** Dukungan pasca-jual terpecah membuat pelanggan mengulang keluhan saat Wi-Fi putus/latency naik, serta tidak ada kabar proaktif saat *maintenance* fiber atau keterlambatan teknisi sehingga memicu churn ke ISP pesaing (`P01 h.11`).
- **Bukti eksternal `[Fakta]`:** MyRepublic mengoperasikan WhatsApp resmi `08898 1500 818`, Call Center `1500 818`, dan bot Telegram `@myrepublicidbot` [S18]. Di Media Konsumen dan Kompas, pelanggan secara terbuka mengeluhkan gangguan berulang/lampu merah LOS, jawaban CS yang dianggap normatif/*scripted* tanpa kepastian waktu, janji kunjungan teknisi yang meleset, serta tuntutan kompensasi tagihan [S19, S20]. Jumlah pelanggan aktif nasional MyRepublic tidak ditemukan dalam pencarian terbatas ini (`?`).
- **Segmen/responden yang mungkin dijangkau `[Belum diverifikasi]`:** Pekerja *work-from-home*, *gamer*, atau penghuni rumah/kos di kota berjaringan MyRepublic atau ISP fiber sejenis yang pernah mengalami gangguan internet >2 jam dalam 3 bulan terakhir.
- **Alternatif non-AI:** Portal cek status pemadaman per area berbasis ID Pelanggan di web/WhatsApp menu statis (`@myrepublicidbot`), SMS *blast* gangguan massal per ODP, dan *ticketing* otomatis dengan tautan pelacakan teknisi.
- **Peluang tindakan MBA yang berbeda:** Mempertahankan memori lintas-sesi sejak laporan awal (perangkat/lampu modem), memandu triase spesifik (membedakan masalah router rumah vs gangguan ODP area sebelum membuat tiket), mengirim pembaruan *event-driven* jadwal teknisi dengan persetujuan pengguna, dan **hanya menutup tiket setelah pengguna mengonfirmasi koneksi pulih**, lalu menawarkan kompensasi/opsi MyRepublic Air atau paket sesuai profil.
- **KPI & denominator masuk akal:** (1) *Repeat contact rate* dalam 72 jam per tiket gangguan unik; (2) *First-contact / diagnostic deflection rate* (gangguan terselesaikan tanpa teknisi atau telepon ulang) per total tiket gangguan 30 hari; (3) *Post-incident 60-day churn rate* pada kohort pelanggan terdampak gangguan vs kontrol.
- **Kendala integrasi/data:** Ketergantungan penuh pada ketersediaan API status jaringan/ODP, sistem tiket lapangan, dan pelacakan teknisi secara *real-time*. Tanpa data tersebut, MBA tidak lebih baik dari CS *scripted*.
- **Aturan/platform:** **Paling bersih.** Telekomunikasi tidak termasuk daftar blokir native MBA (`agent_eligibility`) dan tidak membutuhkan KTP atau penagihan utang di chat **[Inferensi]**. Tetap wajib menyediakan *opt-in* untuk pesan proaktif *Utility* di luar jendela 24 jam.
- **Alasan terkuat untuk tidak memilih:** (1) Brief tidak menyediakan baseline angka bisnis/biaya (berisiko lebih lemah di aspek *Business Model & Measurable Impact* dibanding SIMinvest bila data tidak diperoleh); (2) Fokus berat pada *Post-Purchase*, sehingga tahap *Awareness–Purchase* di 6-stage loop berisiko terasa dipaksakan jika tidak diikat ke *upsell*/retensi MyRepublic Air; (3) Integrasi data teknisi lapangan nyata sulit disimulasikan meyakinkan tanpa kepastian API.
- **Bukti yang akan menggugurkan hipotesis:** Jika wawancara dan data menunjukkan status gangguan/teknisi di backend MyRepublic memang tidak akurat atau tertunda sehingga WhatsApp hanya mengulang janji kosong, **atau** jika pelanggan hanya butuh satu tautan pelacakan statis tanpa percakapan AI.

### 4.2 SIMinvest (PT Sinarmas Sekuritas) — *Kandidat Hipotesis B*
- **Pain point brief `[Brief]`:** Funnel bocor tajam—dari 100 instalasi (Rp5.000/install = Rp500.000), hanya 42 ke beranda, 9 mulai KYC, 7 selesai, 5 disetujui, dan 3 bertransaksi (CAC Rp166.000+ per user bertransaksi). Sebanyak 41% user disetujui tidak pernah transaksi, dan 25% KYC selesai gagal akibat data buruk yang sebenarnya dapat diperbaiki (`P01 h.15`). *(Catatan: abaikan teks produk Multifinance di kolom Product `P01 h.15` karena salah salin slide).*
- **Bukti eksternal `[Fakta]`:** SIMinvest adalah aplikasi ritel resmi PT Sinarmas Sekuritas (`siminvest.id`) dengan WhatsApp resmi **SiMona (0887 5050 700)** [S21]. Ulasan di App Store/Play Store dan informasi publik mencatat keluhan nyata terkait validasi foto e-KTP/*liveness check*, penundaan sinkronisasi RDN (bank RDN–KSEI), serta lambatnya performa/login saat ramai [S22]. Pasar makro KSEI sangat besar (**20,35 juta SID** pada 2025, tumbuh 36,82% yoy) [S9]. **Temuan kontra penting:** PT Sinarmas Sekuritas rutin memperingatkan maraknya **penipuan grup WhatsApp/Telegram palsu mengatasnamakan SIMinvest** [S21, S23]—artinya kepercayaan calon investor baru menerima chat WhatsApp bisa rendah!
- **Segmen/responden yang mungkin dijangkau `[Belum diverifikasi]`:** Mahasiswa, pekerja muda, dan investor pemula (usia 18–30 tahun) yang pernah mencoba daftar aplikasi sekuritas/reksa dana (SIMinvest atau kompetitor seperti Bibit/Stockbit/Ajaib) namun berhenti di tahap KYC/RDN atau ragu top-up perdana.
- **Alternatif non-AI:** *In-app checklist* perbaikan foto KTP/selfie otomatis dengan *OCR pre-check*, notifikasi *push* + email alasan penolakan KYC yang spesifik, serta halaman FAQ/kalkulator simulasi modal kecil (Rp100 ribu) di dalam aplikasi.
- **Peluang tindakan MBA yang berbeda:** Memisahkan dua alur berbasis status sistem: (a) untuk **25% gagal data**, MBA menjelaskan penyebab penolakan secara spesifik (mis. nama rekening bank beda ejaan atau foto buram) dan mengirim **tautan aman 3P/deep-link ke aplikasi** (pola Movida `P01 h.21`) tanpa meminta KTP di chat; (b) untuk **41% pasif pasca-RDN**, MBA menjawab keraguan pemula (cara top-up RDN, nominal minimum, keamanan OJK) dan mengarahkan transaksi pertama sesuai profil risiko resmi yang sudah diisi di app.
- **KPI & denominator masuk akal:** (1) *Bad-data KYC recovery rate* per total pendaftar KYC gagal data dalam 14 hari; (2) *First-trade activation rate* per total pengguna baru berstatus *approved RDN* dalam 30 hari; (3) Penurunan **CAC per pengguna bertransaksi** pada kohort uji vs kontrol.
- **Kendala integrasi/data:** Membutuhkan webhook status penolakan KYC per alasan, status aktif RDN bank/KSEI, event deposit/order pertama, dan mekanisme autentikasi 3P/deep-link agar tidak membocorkan PII.
- **Aturan/platform:** **Kritis.** (1) Vertikal **Finance** termasuk kategori yang diblokir oleh *native* Meta Business Agent (`agent_eligibility`)—perlu konfirmasi apakah sandbox hackathon atau Cloud API + 3P AI dipakai; (2) Meta Messaging Policy **melarang** pengiriman foto/nomor KTP, NPWP, dan rekening di chat WhatsApp [S3]; (3) Regulasi OJK pasar modal membatasi pemberian saran beli saham spesifik oleh AI tanpa izin penasihat investasi (MBA harus sebatas edukasi produk/mekanisme, bukan rekomendasi saham).
- **Alasan terkuat untuk tidak memilih:** (1) Risiko diskualifikasi/hambatan teknis jika Meta benar-benar menutup akses MBA untuk vertikal Finance di luar demo statis; (2) Penipuan grup WhatsApp palsu mengatasnamakan SIMinvest membuat pengguna baru waspada menerima pesan WhatsApp proaktif; (3) Konflik slide produk `P01 h.15` perlu diklarifikasi panitia dulu.
- **Bukti yang akan menggugurkan hipotesis:** Jika mentor Meta 16 Des menegaskan vertikal Finance tidak dapat memakai MBA/API hackathon, **atau** jika wawancara menunjukkan 41% user pasif sebenarnya hanya mendaftar demi promo/belum punya dana investasi (bukan bingung cara transaksi) dan tidak merespons chat WhatsApp karena takut penipuan.

### 4.3 ESTABIZ (by XLSMART)
- **Pain point brief `[Brief]`:** Pemilik UMKM kewalahan memilih produk dari katalog web tradisional (*decision fatigue*) serta terpisah antara pembelian produk digital instan (paket data/lisensi) dan pengiriman fisik (SIM korporat/starter pack), memicu *abandoned cart* (`P01 h.10`).
- **Bukti eksternal `[Fakta]`:** `estabiz.xlsmart.co.id` resmi diluncurkan XLSMART for Business pada *BRAVO 500 Summit* untuk konektivitas, cloud/keamanan, software kolaborasi (Google Workspace/Zoom), IoT/CCTV, dan digital rewards [S24, S25]. Skala makro UMKM besar (**30,21 juta usaha non-pertanian di SIDT-UMKM 2025**) [S16], namun **tidak ditemukan bukti keluhan publik** tentang *decision fatigue* di estaBiz maupun angka volume transaksi/pengunjungnya.
- **Segmen/responden `[Belum diverifikasi]`:** Pemilik/admin UMKM (5–50 karyawan) yang mengelola paket data tim, Wi-Fi toko, atau lisensi operasional kerja.
- **Alternatif non-AI:** Kuis kalkulator 4 pertanyaan di halaman web estaBiz ("jumlah staf + kebutuhan internet/software") atau paket *starter bundle* statis per tipe usaha (kafe, toko ritel, kantor kecil).
- **Peluang MBA:** Konsultasi kebutuhan operasional percakapan (*conversational procurement*) yang menyatukan aktivasi lisensi digital + pelacakan logistik SIM fisik dalam satu *thread* WhatsApp, lalu *re-engagement* saat kontrak/kuota tim mendekati habis.
- **KPI & denominator:** *Quote-to-paid conversion rate* per sesi konsultasi B2B unik (30 hari); *repeat order rate* paket/lisensi per akun UMKM aktif (90 hari).
- **Kendala integrasi/data:** Katalog harga B2B/diskon volume, sistem *provisioning* lisensi instan, dan pelacakan kurir SIM fisik.
- **Aturan/platform:** **Sangat aman** dari blokir Finance/Health MBA; perlu memperhatikan persetujuan pesan B2B untuk *re-engagement*.
- **Alasan terkuat untuk tidak memilih:** Minimnya bukti publik bahwa UMKM benar-benar mencari/mengalami *decision fatigue* di estaBiz, dan susahnya menjangkau responden pengguna estaBiz asli dalam 48 jam.
- **Bukti yang akan menggugurkan hipotesis:** Jika UMKM di lapangan memilih paket internet usaha murni berdasarkan **harga termurah dari agen/e-commerce biasa** dan tidak peduli dengan katalog solusi terintegrasi.

### 4.4 Sinar Mas Sekuritas
- **Pain point brief `[Brief]`:** Calon investor berhenti di tengah registrasi web/mobile saat *live selfie*/e-KYC, bingung istilah profil risiko (mis. "agresif"), dan NPWP; tidak ada follow-up per langkah, target naik **+15 poin persentase** penyelesaian akun (`P01 h.13`).
- **Bukti eksternal `[Fakta]`:** Entitas induk yang sama dengan SIMinvest (`PT Sinarmas Sekuritas`, berizin OJK), dengan kanal WhatsApp SiMona dan masalah industri serupa (keluhan e-KYC/RDN & risiko penipuan WA palsu) [S21, S22], namun **tidak memiliki angka funnel biaya/konversi di brief** seperti SIMinvest.
- **Segmen/responden `[Belum diverifikasi]`:** Investor ritel pemula dan profesional muda yang pernah menghentikan pembukaan akun sekuritas online.
- **Alternatif non-AI:** Tooltip penjelasan sederhana di UI form aplikasi ("Kenapa butuh NPWP?" / arti profil agresif) + pengingat email/WA statis berdasarkan langkah terakhir.
- **Peluang MBA:** Bantuan kontekstual tepat pada langkah yang macet (*step-aware Q&A*) lalu mengirim *deep-link* melanjutkan form aplikasi/e-KYC (bukan mengambil selfie/NPWP di chat).
- **KPI & denominator:** *Account opening completion rate* (%) = jumlah akun & RDN terbit / total pendaftar yang memulai e-KYC pada periode T (baseline & periode tidak tersedia di brief).
- **Kendala integrasi/data & aturan/platform:** Identik dengan SIMinvest (vertikal Finance di MBA + larangan PII KTP/NPWP di WhatsApp + butuh integrasi *step-level drop-off*).
- **Alasan terkuat untuk tidak memilih:** Dibanding **SIMinvest** (dari grup yang sama), brief Sekuritas tidak punya metrik CAC/kebocoran pasca-KYC sehingga lebih sulit membuktikan *Business Model & Measurable Impact* (15%) secara tajam, padahal risiko regulasi/platformnya sama persis.
- **Bukti yang akan menggugurkan hipotesis:** Jika sebagian besar drop-off terjadi karena gangguan teknis kamera/server e-KYC atau syarat wajib dokumen (mis. belum punya NPWP/e-KTP rusak) yang tidak dapat diselesaikan lewat edukasi percakapan.

### 4.5 Sinar Mas Multifinance
- **Pain point brief `[Brief]`:** Nasabah sibuk/lupa membayar atau tidak tahu kanal bayar digital, SMS/notifikasi aplikasi jarang dibuka, sehingga menunggak dan memicu penagihan telepon/lapangan yang mahal; target **+8 poin persentase** pembayaran tepat waktu dengan kepatuhan **POJK 22/2023 Pasal 62** (`P01 h.14`).
- **Bukti eksternal `[Fakta]`:** PT Sinar Mas Multifinance berizin OJK, anggota LAPS SJK, dan memiliki WhatsApp layanan/pengaduan resmi `0813 1789 9917` [S26]. Data OJK Okt 2026 menunjukkan pasar multifinance nasional Rp521,07 T dengan NPF gross 2,94% [S11]. Tidak tersedia data publik mengenai proporsi tunggakan dini akibat "lupa" vs "kesulitan dana" di Sinar Mas Multifinance.
- **Segmen/responden `[Belum diverifikasi]`:** Debitur pembiayaan mobil/multiguna BPKB/UMKM yang membayar cicilan bulanan secara digital.
- **Alternatif non-AI:** **Template WhatsApp Utility standar** (H-3/H-1) berisi nominal, tanggal jatuh tempo, dan tombol salin kode Virtual Account/QRIS + satu tombol "Butuh Bantuan / Ajukan Penjadwalan" menuju CS manusia.
- **Peluang MBA:** Membedakan cepat antara nasabah yang butuh panduan kanal bayar vs nasabah yang mengalami kesulitan arus kas sementara (*hardship triage*) untuk diteruskan ke petugas restrukturisasi sesuai jam resmi.
- **KPI & denominator:** *On-time payment rate* (%) pada kontrak aktif jatuh tempo periode bulanan; rasio kontak eskalasi ke *tele-collection* per 1.000 kontrak jatuh tempo.
- **Kendala integrasi/data:** Integrasi *core loan system*, status pembayaran *real-time* (agar tidak menagih orang yang sudah bayar!), catatan persetujuan komunikasi di luar jam kerja, dan sinkronisasi dengan tim penagihan.
- **Aturan/platform:** **Risiko ganda tertinggi.** (1) Vertikal **Finance** diblokir pada *native* MBA; (2) **WhatsApp Business Messaging Policy melarang keras debt collection** (berpotensi blokir templat/WABA jika melewati batas pengingat jatuh tempo sebelum menunggak); (3) **POJK 22/2023 Pasal 62** membatasi waktu penagihan **08.00–20.00 waktu setempat (WIB/WITA/WIT) Senin–Sabtu non-libur nasional** kecuali ada perjanjian sebelumnya, serta melarang pengulangan yang mengganggu [S3, S4, S7].
- **Alasan terkuat untuk tidak memilih:** Alternatif **non-AI (template Utility VA H-3/H-1) hampir sama efektifnya** dengan AI untuk masalah "lupa bayar" (`docs/01-PRD.md` BR3), sedangkan masalah "tidak punya uang" tidak selesai oleh chatbot—ditambah risiko besar pelanggaran kebijakan *debt collection* Meta.
- **Bukti yang akan menggugurkan hipotesis:** Jika mayoritas keterlambatan disebabkan penurunan daya bayar (bukan lupa/bingung kanal VA), **atau** jika templat Utility statis mencapai tingkat bayar tepat waktu yang setara dengan biaya jauh lebih rendah.

### 4.6 GWS Wellness
- **Pain point brief `[Brief]`:** Konsumen dengan masalah kulit/luka lambat/kebersihan intim malu bertanya terbuka dan berisiko salah memilih SKU pada rangkaian `wund+` (pembersih luka HOCl, krim regenerasi, gel bekas luka) sehingga membatalkan keranjang (`P01 h.12`).
- **Bukti eksternal `[Fakta]`:** Brand nyata di ekosistem Sinar Mas (`gwswellness.com`, `wundplus.co.id`, klinik `gwsmedika.id`) dengan SKU yang persis seperti brief (`wund+ Wound Spray` HOCl untuk luka terbuka/ulkus diabetik, `Regeneration Cream` MicroSilver, `Scar Gel` medical silicone + *Centella Reversa*, serta `Oliv+ care` area kewanitaan) [S27, S28]. Belum ditemukan bukti publik mengenai tingkat salah SKU atau keluhan pembeli.
- **Segmen/responden `[Belum diverifikasi]`:** Orang tua dengan anak aktif, perawat luka keluarga/pasien pasca-operasi, penderita kulit sensitif/eksim/diabetik, dan pembeli produk perawatan intim.
- **Alternatif non-AI:** Panduan kuis visual 3 langkah ("jenis masalah → tahap luka → rekomendasi SKU") di WhatsApp Flow/website + brosur QR di kemasan/klinik GWS Medika + chat privat langsung dengan apoteker/CS.
- **Peluang MBA:** Asesmen kebutuhan privat dengan nada empatik dan *guardrail* ketat **tanpa diagnosis medis**, memetakan fase luka (pembersihan vs regenerasi vs pemudaran bekas luka) menjadi bundel SKU + edukasi perawatan pasca-beli.
- **KPI & denominator:** *Consultation-to-checkout conversion rate* per sesi konsultasi unik; tingkat retur/keluhan salah SKU per 1.000 pesanan; *repeat purchase rate* 60 hari.
- **Kendala integrasi/data:** Basis pengetahuan klinis terverifikasi BPOM/Kemenkes, pembatasan keras terhadap halusinasi dosis/diagnosis, dan eskalasi cepat ke tenaga medis/CS bila ada tanda infeksi berat.
- **Aturan/platform:** **Risiko tinggi.** (1) Vertikal **Health/Medical & OTC** terblokir pada *native* MBA (`agent_eligibility`); (2) **Meta Commerce Policy** membatasi penjualan alat kesehatan/produk medis di katalog WhatsApp, dan **Messaging Policy** melarang penggunaan untuk telemedicine/data kesehatan sensitif jika melanggar aturan privasi kesehatan [S1, S3, S6]; (3) Beberapa produk `wund+` menyentuh perawatan luka kronis (ulkus diabetik/bekas operasi) yang berada di wilayah sensitif klasifikasi BPOM/Alkes Kemenkes.
- **Alasan terkuat untuk tidak memilih:** Risiko klinis dan kebijakan kesehatan Meta sangat tinggi, ditambah sulitnya mengakses responden autentik untuk isu luka kronis dan kebersihan intim dalam 48 jam.
- **Bukti yang akan menggugurkan hipotesis:** Jika pembeli memilih apoteker/dokter atau ulasan marketplace dibanding bot WhatsApp untuk masalah kesehatan sensitif, **atau** jika kebijakan Meta memblokir katalog/konsultasi produk `wund+`.

---

## 5. Penilaian Berbobot `proposal/OUTLINE.md` dan Rentang Sensitivitas

Menggunakan bobot resmi `proposal/OUTLINE.md` (total 100%) dan rumus `docs/04-SELEKSI.md`:  
$$\text{Skor} = \sum \left(\text{Bobot} \times \frac{\text{Nilai}}{5}\right)$$

Skor berlabel **[Desk-Research]** untuk sel yang memiliki bukti awal; **`?`** untuk sel yang wajib menunggu masukan anggota/responden/brand/mentor (dihitung dengan rentang `1` s.d. `5`, titik tengah `3`). Mutu tim/proposal (5%) diasumsikan setara (`3`) untuk semua kandidat agar tidak membiaskan perbandingan antar-brand.

| Kriteria (`OUTLINE.md`) | Bobot | ESTABIZ | MyRepublic | GWS Wellness | Sekuritas | Multifinance | SIMinvest |
|---|---:|---:|---:|---:|---:|---:|---:|
| Problem & User Insight | 15% | 2 | 4 | 3 | 3 | 3 | 4 |
| Solution & Value Proposition | 20% | ? (1–5) | ? (1–5) | ? (1–5) | ? (1–5) | 2 | ? (1–5) |
| Meta Technology Implementation | 15% | 4 | 4 | 2 | ? (1–5) | 2 | ? (1–5) |
| Market Opportunity | 10% | 4 | ? (1–5) | ? (1–5) | 4 | 3 | 4 |
| Business Model & Measurable Impact | 15% | ? (1–5) | ? (1–5) | ? (1–5) | ? (1–5) | ? (1–5) | 4 |
| Adoption Strategy | 10% | ? (1–5) | 4 | ? (1–5) | 3 | 3 | 3 |
| Feasibility & Implementation Plan | 10% | ? (1–5) | ? (1–5) | ? (1–5) | ? (1–5) | ? (1–5) | ? (1–5) |
| Team & Proposal Quality *(setara)* | 5% | 3 | 3 | 3 | 3 | 3 | 3 |
| **Kontribusi sel terisi (diketahui)** | — | **29,0** *(45%)* | **35,0** *(45%)* | **18,0** *(35%)* | **26,0** *(40%)* | **38,0** *(75%)* | **41,0** *(55%)* |
| **Bobot sel `?`** | — | **55%** | **55%** | **65%** | **60%** | **25%** | **45%** |
| **Rentang Total (Min `? = 1` – Max `? = 5`)** | **100%** | **40,0 – 84,0** | **46,0 – 90,0** | **31,0 – 83,0** | **38,0 – 86,0** | **43,0 – 63,0** | **50,0 – 86,0** |
| **Titik Tengah (`? = 3`)** | — | **62,0** | **68,0** | **57,0** | **62,0** | **53,0** | **68,0** |

**Aritmetika verifikasi (contoh 2 teratas dan 1 pembanding terendah):**
- **MyRepublic:** Terisi = `(15×4 + 15×4 + 10×4 + 5×3)/5 = (60+60+40+15)/5 = 35,0`. Untuk `?` (bobot 55%): Min = `35,0 + (55×1/5) = 46,0`; Mid = `35,0 + (55×3/5) = 68,0`; Max = `35,0 + (55×5/5) = 90,0`.
- **SIMinvest:** Terisi = `(15×4 + 10×4 + 15×4 + 10×3 + 5×3)/5 = (60+40+60+30+15)/5 = 41,0`. Untuk `?` (bobot 45%): Min = `41,0 + (45×1/5) = 50,0`; Mid = `41,0 + (45×3/5) = 68,0`; Max = `41,0 + (45×5/5) = 86,0`.
- **Multifinance:** Terisi = `(15×3 + 20×2 + 15×2 + 10×3 + 10×3 + 5×3)/5 = (45+40+30+30+30+15)/5 = 38,0`. Untuk `?` (bobot 25%): Min = `38,0 + 5,0 = 43,0`; Mid = `38,0 + 15,0 = 53,0`; Max = `38,0 + 25,0 = 63,0`.

**Kesimpulan metode:** Karena seluruh rentang bertumpuk (mis. MyRepublic `[46,0–90,0]` dan SIMinvest `[50,0–86,0]`), **tidak boleh disajikan sebagai ranking mutlak**. Namun **Multifinance** sudah memperlihatkan plafon sensitivitas terendah (`63,0`) akibat kombinasi keterbatasan platform dan alternatif non-AI.

---

## 6. Perhitungan yang Dapat Dilakukan dan Input yang Masih Dibutuhkan (Dua Teratas)

Mengacu `docs/02-ARCHITECTURE.md`:
$$\text{Dampak Bersih} = (N_{\text{eligible}} \times \Delta\text{rasio} \times \text{Kontribusi}_{\text{per sukses}}) - \text{Biaya Tambahan}_{\text{total}}$$
$$\text{Ambang Impas } \Delta\text{rasio} = \frac{\text{Biaya Tambahan}_{\text{total}}}{N_{\text{eligible}} \times \text{Kontribusi}_{\text{per sukses}}}$$

### 6.1 SIMinvest — Aritmetika Berbasis Data Brief & Tarif WhatsApp Indonesia
**Input bersumber `[Brief P01 h.15]` + `[indikasi tarif WhatsApp, belum diverifikasi langsung di halaman resmi]`:**
- Denominator batch akuisisi: `N_install = 100` instalasi dalam 1 kohort akuisisi.
- Biaya akuisisi iklan: `100 × Rp5.000 = Rp500.000`.
- Baseline funnel: `9` mulai KYC → `7` selesai KYC → `5` disetujui → `3` bertransaksi (`CAC = Rp500.000 / 3 = Rp166.666,67` per pengguna bertransaksi; `41%` pasca-RDN pasif, `25%` KYC gagal data buruk).
- Tarif pesan WhatsApp Indonesia (`+62`) [S5]: Utility `~Rp356–Rp406/pesan` (`~$0,0250`), Marketing `~Rp586–Rp667/pesan` (`~$0,0411`).

**Yang dapat dihitung tanpa mengarang kontribusi laba (`Sensitivitas CAC per 100 instalasi`, periode 1 kohort akuisisi):**
| Skenario Tambahan Pengguna Bertransaksi (per 100 instalasi) | Total User Bertransaksi | CAC Iklan Baru (`Rp500.000 / Total`) | Penurunan CAC iklan per user vs baseline Rp166.667 | Estimasi biaya pesan WA (asumsi 2 pesan untuk 9 mulai KYC = 18 pesan @ Rp406; tarif belum diverifikasi langsung di halaman resmi) |
|---|---:|---:|---:|---:|
| Baseline (`P01 h.15`) | 3 | Rp166.667 | 0% | Rp0 |
| Skenario Konservatif (+1 user = +1 pp dari 100 install) | 4 | Rp125.000 | -Rp41.667 (-25,0%) | Rp7.308 *(belum termasuk LLM/BSP/integrasi)* |
| Skenario Moderat (+2 user = +2 pp dari 100 install) | 5 | Rp100.000 | -Rp66.667 (-40,0%) | Rp7.308 *(belum termasuk LLM/BSP/integrasi)* |

**Batas sensitivitas:** Biaya pesan WhatsApp murni (`Rp7.308` untuk Utility, atau `Rp12.006` jika memakai Marketing) jauh lebih kecil daripada penghematan CAC iklan (`Rp41.667–Rp66.667`), **tetapi perhitungan laba bersih dan titik impas belum bisa diselesaikan** karena variabel berikut **belum tersedia dan harus diminta dari brand/tim**:
1. `N_eligible` bulanan aktual (jumlah pendaftar KYC gagal data & akun disetujui pasif per bulan).
2. `Kontribusi bersih rata-rata per investor bertransaksi` dalam periode pilot (mis. komisi broker 90 hari dikurangi beban operasional RDN).
3. Biaya tetap & variabel operasional: biaya token LLM, langganan BSP WhatsApp, eskalasi CS manusia, dan biaya pengembangan/integrasi API.
4. Tingkat kanibalisasi (berapa persen user pasif yang sebenarnya akan bertransaksi sendiri tanpa chat WhatsApp).

### 6.2 MyRepublic — Formula dan Variabel yang Wajib Diminta (Belum Ada Input Kuantitatif Brief)
Karena `P01 h.11` dan sumber publik yang diakses tidak mencantumkan baseline numerik MyRepublic, **tidak ada skenario angka impas yang dapat dihitung tanpa mengarang data**. Rumus yang disiapkan untuk fase sesudah assignment (periode 1 bulan = 30 hari, denominator = `N_tiket_gangguan` pelanggan unik yang melapor):
$$\text{Dampak Bersih}_{\text{bulan}} = \left(N_{\text{tiket}} \times \Delta r_{\text{deflect}} \times C_{\text{tiket CS/teknisi}}\right) + \left(N_{\text{tiket}} \times \Delta r_{\text{retensi}} \times \text{LTV}_{\text{sisa}}\right) - \left(B_{\text{WA}} + B_{\text{LLM/BSP}} + B_{\text{ops}}\right)$$
$$\text{Ambang Impas } \Delta r_{\text{retensi}} = \frac{B_{\text{WA}} + B_{\text{LLM/BSP}} + B_{\text{ops}} - \text{Penghematan Tiket}}{N_{\text{tiket}} \times \text{LTV}_{\text{sisa}}}$$

**Tujuh variabel yang wajib diminta dari brand/mentor untuk mengisi rumus:**
1. Volume tiket gangguan & keluhan berulang (`repeat contact`) per bulan (denominator `N_tiket`).
2. Biaya rata-rata penanganan satu kontak CS (`1500 818`/chat) dan biaya satu kunjungan teknisi sia-sia (*false dispatch*).
3. Tingkat *churn* bulanan pada kohort pelanggan yang mengalami gangguan >24 jam vs pelanggan normal.
4. ARPU rata-rata & margin kontribusi bulanan per pelanggan (untuk menghitung `LTV_sisa` atau nilai retensi 6–12 bulan).
5. Proporsi gangguan yang benar-benar punya status ODP/tiket digital secara *real-time*.
6. Biaya langganan BSP, token LLM, dan rasio pesan *Utility* (update status proaktif di luar 24 jam, `~Rp356–Rp406/pesan`).
7. Target internal SLA penyelesaian yang dianggap sukses oleh brand.

---

## 7. Bahan Pemaparan Singkat untuk Diskusi Tim (Semua Berlabel Hipotesis)

> **Catatan penyajian:** Seluruh materi berikut adalah **hipotesis awal pra-wawancara**, bukan hasil wawancara atau klaim dampak teruji.

### Kartu Pemaparan A — MyRepublic *(Hipotesis Diskusi 1)*
- **Ide satu kalimat:** Bagi pelanggan internet rumah MyRepublic yang mengalami gangguan berulang dan kehilangan kabar progres perbaikan, MBA di WhatsApp menyimpan konteks laporan dari diagnosa awal hingga pembaruan status teknisi *real-time* dan baru menutup tiket setelah pengguna mengonfirmasi koneksi pulih, dibandingkan jawaban CS normatif saat ini, untuk menekan laporan berulang dan *churn* pasca-insiden.
- **Poin bukti & konteks:**
  1. **[Fakta]** Keluhan publik di Media Konsumen dan Kompas menyoroti gangguan LOS berulang, jawaban CS yang terasa *scripted*, serta keterlambatan jadwal teknisi tanpa kepastian.
  2. **[Fakta]** MyRepublic sudah mengoperasikan WhatsApp resmi (`08898 1500 818`) dan bot Telegram `@myrepublicidbot`, menunjukkan kesiapan kanal percakapan.
  3. **[Fakta/Inferensi]** Telekomunikasi tidak masuk daftar blokir vertikal *native* Meta Business Agent (`agent_eligibility`) dan tidak memerlukan pengiriman dokumen ID sensitif di chat.
  4. **[Fakta]** Penetrasi internet RI 2026 mencapai 81,72% (~235 juta jiwa) dengan >98% pengguna internet memakai WhatsApp (APJII).
- **Pertanyaan pemantik tim:** Apakah kita punya akses wawancara ke minimal 3–5 pengguna MyRepublic/ISP fiber yang baru mengalami gangguan dalam 48 jam? Dan apakah sistem tiket/status teknisi MyRepublic bisa disimulasikan secara jujur tanpa mengklaim integrasi *real-time* yang belum ada?
- **Yang belum diketahui:** Baseline jumlah tiket, biaya per tiket/teknisi, tingkat *churn* pasca-gangguan, serta seberapa akurat data status lapangan di backend MyRepublic.

### Kartu Pemaparan B — SIMinvest *(Hipotesis Diskusi 2)*
- **Ide satu kalimat:** Bagi calon investor pemula SIMinvest yang tertahan di kegagalan KYC data buruk (25%) atau pasif setelah akun disetujui (41%), MBA di WhatsApp menjelaskan alasan hambatan spesifik dan mengarahkan perbaikan dokumen melalui tautan aman di aplikasi (*3P webview*) serta memandu transaksi perdana pasca-RDN aktif, tanpa meminta KTP di chat, untuk menurunkan CAC per pengguna bertransaksi.
- **Poin bukti & konteks:**
  1. **[Brief]** Funnel paling terukur di antara 6 brief: `Rp5.000/install`, `3%` bertransaksi (`CAC Rp166.000+`), `41%` user disetujui belum transaksi, `25%` KYC gagal data buruk (`P01 h.15`).
  2. **[Fakta]** Pasar modal ritel bertumbuh kuat mencapai 20,35 juta SID pada 2025 (+36,82% yoy, KSEI).
  3. **[Fakta]** Ulasan publik SIMinvest mengonfirmasi friksi e-KYC dan sinkronisasi RDN, sekaligus terdapat peringatan resmi mengenai maraknya grup WA/Telegram palsu mengatasnamakan SIMinvest.
  4. **[Fakta]** Dokumentasi eligibility Meta membatasi vertikal Finance pada native MBA; kebijakan WhatsApp melarang pengiriman/permintaan nomor identitas sensitif di chat.
- **Pertanyaan pemantik tim:** Jika besok di Tech Mentorship (16 Des 16.00 WIB) Meta menyatakan vertikal Finance diblokir dari API MBA bahkan di hackathon, apakah kita siap langsung mengalihkan pilihan ke MyRepublic + ESTABIZ?
- **Yang belum diketahui:** Kepastian kelayakan Finance di API MBA hackathon, alasan sebenarnya 41% user pasif tidak bertransaksi (bingung vs belum punya dana), klarifikasi salah salin kolom *Product* `P01 h.15`, dan nilai kontribusi pendapatan per investor aktif.

### Checklist Pertanyaan Kritis untuk Tech Mentorship (16 Des 16.00 WIB)
1. Apakah API MBA yang disediakan pada Hackathon Day menerapkan pemblokiran vertikal **Finance, Health/Medical, dan OTC** (`agent_eligibility`), atau berjalan di atas WhatsApp Cloud API + agen 3P tanpa blokir vertikal tersebut?
2. Untuk **SIMinvest/Sekuritas**, apakah alur autentikasi 3P/webview ala Movida (`P01 h.21`) atau *deep-link* ala Deliveroo (`P01 h.22`) didukung di API yang diberikan kepada peserta?
3. Pada `P01 h.15` (SIMinvest), konfirmasi bahwa kolom *Product* (yang bertuliskan produk Multifinance) adalah kekeliruan penulisan slide dan peserta tetap mengacu pada aplikasi investasi ritel SIMinvest.
4. Untuk kasus yang berat di *Post-Purchase* (**MyRepublic**), apakah keenam tahap *Customer Engagement Loop* wajib memiliki bobot setara atau boleh fokus pada tahap yang paling relevan dengan hambatan utama?

---

## 8. Batas Riset dan Ketidakpastian

1. **Batas akses web:** Sesuai batas operasional anti-hang pada tiket ini, riset memakai maksimal 12 pencarian web terstruktur tanpa membuka halaman penuh via peramban atau *network fetch* Python. Beberapa tautan sumber pada bagian 9 tercatat dalam format URL pengalihan hasil pencarian (`vertexaisearch.cloud.google.com/grounding-api-redirect/...`); verifikasi isi halaman penuh secara langsung perlu dilakukan sebelum dikutip dalam naskah proposal final.
2. **Belum ada riset primer:** Tidak ada wawancara responden, panggilan ke brand, atau uji pesan nyata yang dilakukan pada tahap ini. Seluruh segmen responden dan mekanisme perilaku berstatus **belum diverifikasi**.
3. **Ketiadaan data internal brand:** Volume pengguna aktif, baseline konversi/churn historis, struktur biaya operasional CS/teknisi, serta margin kontribusi per pelanggan untuk keenam brand tidak tersedia secara publik.
4. **Dinamika kebijakan Meta:** Kapabilitas teknis spesifik *"API MBA Hackathon Day"* baru akan dijelaskan pada Tech Mentorship 16 Desember 2026 pukul 16.00 WIB (`P01 h.4`, `P01 h.16`).

---

## 9. Daftar Sumber Lengkap (Diakses 15 Desember 2026)

### 9.1 Dokumen Proyek dan Sumber Panitia Internal
- `P01`: `Screenshot 2026-12-14 151520.pdf` (25 halaman slide kick-off 1ENGAGE × Meta Martech Hackathon, dibaca langsung 15 Des 2026).
- `W01`: `Ringkasan_ Martech Hackathon (1ENGAGE × Meta).docx` (ringkasan turunan internal, diekstrak lokal 15 Des 2026).
- Dokumen kerja lokal: `docs/00-analisis-referensi.md`, `docs/01-PRD.md`, `docs/02-ARCHITECTURE.md`, `docs/04-SELEKSI.md`, `docs/05-BUKTI.md`, `docs/06-RENCANA-PROPOSAL.md`, `proposal/OUTLINE.md`, `DESIGN.md`.

### 9.2 Sumber Eksternal (Hasil Pencarian 15 Desember 2026)
*(Catatan: URL redirect di bawah berasal langsung dari keluaran alat pencarian web; domain kanonik ditunjukkan bersama judul/cakupan yang didukung ringkasan pencarian. Verifikasi halaman penuh belum dilakukan dalam putaran ini.)*

- **[S1]** Dokumentasi & rangkuman resmi Meta Business Agent / Business AI eligibility (`facebook.com` / `whatsappbusiness.com` / `ominiflow.com` / `cm.com`):
  - Judul/Cakupan: Ketentuan kelayakan per *phone number ID*, pemblokiran vertikal (Finance, Government, Health/Medical, Alcohol, Gambling, OTC drugs, Matrimony), kapabilitas konektor API & handoff.
  - URL: [facebook.com (MBA overview & connectors)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHNH49FqncvY4P6mFMa9bHXiwpt9njhd5xpvuNZji2cN5-2JDICc8mvH5HKMffIlA3Hys6pin43gJ3N60VF-AGodgX6P3NFaQeVguEESM0UTEhWLu4-IdHnvDeZ4HIrwP1J0Zn7nITDL2mC5-FeExE2eUKY57dDzW5c_y6IlbMayrW9w0Q=) | [facebook.com (eligibility)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGwbSEVL6fxHkAOoN6_V2bKkOJT-k8UYVj4qdNKj3SlHtLV0QrULYEYACS__Y8V4T1iI5NaL7Dh_GqsSdt3Oge90t-LTEIZOHbiCv_kielnzpQejeKrW3kJjbIIbcSMY_J9p42NBm1TC4wAhr_LlK2rU1iccH0WOpzS4Mj3G6Yeqg==) | [ominiflow.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEhwWxt5E2fv2kf9sNmHwWlHKegKncMEY4abC9eDrFygF1W_C9wVcNmjuEpvsWlweR38VRMGVeFH81SJ7bLlqsJ6vu4i9DPaQjr_x3tqKvRdqbXy21tAhJxP4QGcv9tvJfcU3cum7IrTqLGVYK3ZJqu)
- **[S2]** Dokumentasi Graph API `GET /{entity_id}/agent_eligibility` (`facebook.com`):
  - Judul/Cakupan: Endpoint pemeriksaan kelayakan MBA per Phone Number ID (`is_eligible`, `ineligibility_reason`, izin `whatsapp_business_messaging` / `bizai_wa_enterprise_api_3p_access`).
  - URL: [facebook.com (agent_eligibility endpoint)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF4K1aT8qWd0BcGfo3gaWItvu9y6ybluTbcC5WxK1nTgNnMbSNPU5ptdAPumnzMKkWLI0cpHleO5zFMxhc0tLi7Xoj0tSKFIt-EVo_Ly4xhoUUsETw0Faj8zKSQjuCP1t7emja3ufn2JgWteWEBTZf25zHk8CfJp--nadgruwekKCRlzzaDqXBbWObIPant1IvM9jNJ6siWLCnDhA==)
- **[S3]** WhatsApp Business Messaging Policy (`whatsappbusiness.com` / `facebook.com`):
  - Judul/Cakupan: Larangan berbagi/meminta ID sensitif (kartu pembayaran, rekening, paspor/ID nasional), pembatasan telemedicine/kesehatan, izin pesan *utility* finansial, serta risiko suspensi/ban WABA.
  - URL: [whatsappbusiness.com (Messaging Policy / PII & Health)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGg_qEpth4ED3UZ06Wxdj0gBOJ-IxLJQwhD8SqXUmM4J85SpOz5bZeP2a4YNgqB_o7HPueq4DppOPOKcMBowpGonsRU-N2eXihXwn7nEwpGivDD5Pyzf-kv48Y=) | [whatsappbusiness.com (Financial alerts)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEGsZmDlgzZ1XxkxWzhh64_KPsupI5KPg2yf0V56RyDC-lssibZTBxDRVwvy_uGKyQNbmfXf9cyytN2dRu0LhtUARlx1am5uwG7RNYVmNQHjjuhg2cby3TwuLhLITg2UE5Tykedp5qF5-2O5vFCJ_iYcFZvX4wtOr4=) | [facebook.com (Enforcement)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHjRtTqShta4S8hB1n5JTZbLkMvW6JN9bvBHqrOUhgYdhJH75NStBjakM-Koj_9g4wftyduAAqgzoE4NL5kHn1I2XycMrxDlvi1upD328c_2gMrIrjO8U_Yxvmh1DbB1KtuVQJRem-8GDLM6KLtqfEPrUNKXnTSaPOYEx7qHSSlKGeAlSt74Zvv29NjmDmRwqF08g==)
- **[S4]** Pembatasan Debt Collection pada WhatsApp Business Messaging Policy (`starify.cn` / `getpathpilot.com` / `resmi.id` — sekunder):
  - Judul/Cakupan: Larangan eksplisit penggunaan WhatsApp untuk *debt collection*, *payday loans*, *P2P lending* terlepas dari izin lokal, dan pembedaan dengan pengingat jatuh tempo (*utility*) berizin opt-in. *(Catatan: rujukan sekunder; konfirmasi ke kebijakan teks resmi Meta direkomendasikan).*
  - URL: [starify.cn](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFttLYZPKjNp71ExYI-ONL6HK0viK64pYftI9bj1ut9o9I_gnvc-vIA1ZWGqVzbuHDfgcg91vfzjeG2WkYa6ui0d-q01W-_Jk9fAoyPQRriaZ1m5BE28fi0zv9e1tVz-RyGor9QmEwRmNMUqVTdRVcNsDY=) | [resmi.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE6_Ej1fSS6jTTxRmXZnRCqgV6hygQzvG6rczaIQ9CD_vW7e8HbdC74GKg-Ft3BItxj2LhZNtf3LrC78rYevFgC2Oasu2f1xXdL6-rzQH5ubv03ghi8FvngJRu0Hb22auTo5Ujk9JKaxVAYO5QBOXqKBmhd_Px18w0RqrPsNFQdw8vHrM3ykX0=)
- **[S5]** WhatsApp Business Platform Pricing Indonesia (`facebook.com` / `whatsappbusiness.com` / `convia.id` / `qontak.com` / `calypso.so`):
  - Judul/Cakupan: Struktur harga per pesan kategori Marketing (`~$0,0411`), Utility (`~$0,0250`), Authentication (`~$0,0250`), Service (`~$0,0250` pasca 1.000 gratis/bulan), serta pemisahan biaya Meta vs BSP.
  - URL: [facebook.com (Pricing docs)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGMdhW7i2eOA7aaxkQycTIsc78aFKDsqUVnuhDBhuYpyH_S8F_xGN-nvl__DWzJVivNMa1fkZOBfoxVotidoJrwE0C5gF-kGbv2YvrvyxQ4kesV64qtU2FguPJX7Wv_6uX4wRBoghoJ58WtFpkhblvetEddQFZkX3J_TISRU8UEEeqPDHuS1A==) | [whatsappbusiness.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE013NZquhzh3oGlZ_dANBR-DgHsMlu8ceMByd-pAxr_gGW1BDNnZ9MudfIugx1W7SMtMchZ3PGmCsrUcoZ2gmFO7VcB8ZYO4WzvklxbpYUozbYwdPL0KTfJy5jQbdCinGnYV4QB1dKc8QCHbY=) | [convia.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFwiNHa4FjNraiD6lj92rF3n6sUn8722xoB3NTqWntHL4lTmME9YnMlec76cI36H8C6-AKz4_3oiJ4teg62DUEQy8eYpZiOnMBW7fVAGbZNHPSrJXoA1ihvLdbOLuBbOTai5Niam5V7XLlCC-_nsoM=) | [qontak.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG65h0O6s5l7VFIbTY1141N7paBUWWHo2kH6p_o3u2pNhFmIjgnj7SwzO5Tw8eSLP_7HCOAACr0lav0H_B3nOaxi9Aitz9uvQfPXBnfHqXCPlLwBgD9_bsS6twp7FC8-Vk9Yey1JgBpqExRneh8vbSAg8D5iUy-u72_rpDG3BR8CFFb2wE-GiyDpNUVK61fQvRxb5bxxKpXPWXTJGhhtC-A3w==)
- **[S6]** Meta Commerce Policy terkait produk kesehatan (`facebook.com`):
  - Judul/Cakupan: Pembatasan penjualan produk medis/kesehatan (*medical devices, testing kits, OTC/prescription*) di katalog WhatsApp/Meta.
  - URL: [facebook.com (Commerce Policy)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFMeYNki2KK-YR45OWMUvyo3rJDZ5DvsXx2-INhosgV5_OxSRba-K3e1qg-gmG6wEIkb9yb1WLZZVSQOQE5GaARMKNrzgtjLy8a9D2f0avobvt1fo5IKL1PKlyg62htzZAiJkISAkgX859j01yKvO1brUBzsTGNXmTLpAFnZD5AMkTWrIdKUE2Q874TTSocm-K9u-7jl1_-0PqpOuQI)
- **[S7]** OJK — POJK Nomor 22 Tahun 2023 Pasal 62 (`ojk.go.id` / `kontan.co.id` / `ddtc.co.id`):
  - Judul/Cakupan: Aturan waktu penagihan (Senin–Sabtu di luar libur nasional, pukul 08.00–20.00 waktu setempat kecuali disepakati konsumen) dan larangan kekerasan, ancaman, mempermalukan, menghubungi pihak lain, dan penagihan terus-menerus yang mengganggu.
  - URL: [ojk.go.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRKCo3l4XLrvy980qhygrdEYt7-dR3S6aNCWy3LNpAvGigf84OfWsWW2D27bCzQP1o6euFY8ZcHNdYSJeqNho2UNGJ9hvZBpP-kVLSS5zkttaBVD5fY-7-eMWmZy7aI3utlSjhp2m1F7M7B-aCPNzAjxx3KAqJKrqnTLJlzCCgE18fdDBzu5seDtgxRMhfI7v3yV-EXtumeA699R6QOQU1Baw7crmcYyWjPaHezQtsu_oZDvps6H6dgwBU7OUrBuew7p3etqmbPpK18ARAEk2Yp3HXgbOWDw==) | [kontan.co.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFY5rJExO2sVuqkXQyuf4fNE2niA3OTfbI0bto6cB9QN5lEpTR7UlcCkWzQ40KlwpcsJMgG3B4PNXexOVl6WXFxSTSseDayREyHTG_MCxbrvSSH01jcsVqxn8Wwj0lE1_OoD8rrBSWqW9g1Qk60BrAhKoQG4t2emNunbm4WQDzP1t2zkx2xfxUUFvpGwirdWSH9b_CGYjIg4nhn8yJImUumMMaYwvXGUg==) | [ddtc.co.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE2qR_ohFguyfaPhvlzl-K4mLEeknzh3q5cj0uIDeHUDyQe_rTe9JAUoRncxwu1sNCRQO_ORfZHi0x-Db2dTtwYVBwByTq6fhDy1Jl-F8Qq4IjTq4a9Vt9KjxjM4wLQ0vDpIjQSd-ZG-TgqYEdsqwyJmm1E7We8m7_qXB-MmrMKLpN_epzT1UhOG0jsgAG1_X8NVLIn8b2VUcgyUW8OFGYYG00=)
- **[S8]** Sumber pelengkap penjelasan Pasal 62 POJK 22/2023 (`alkhairaat.id`):
  - URL: [alkhairaat.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHu_14R0_Qr_b-rl_vPY0Z2ZA3L272yAv8-EcPTheAl43h4ejWKdN49Pf1-qsm-y780FnITWhE1wVgy3wjS9akFrE91ipVpfkJOvAJPEjg0rbwz0EDG_vTvnBAwFg8OJH7TqOHoVf3565LS3uzlRQ1mnADHw9peXvCTi10k8HWQLffiMxbNbX3XntSxVCj79Fmujgv_D-lWB8YpbfAzC64Y9Hbep3psHkBi)
- **[S9]** KSEI — Statistik Publik Pasar Modal Indonesia (`ksei.co.id`):
  - Judul/Cakupan: Total SID pasar modal 2025 mencapai 20,35 juta (+36,82% dari 2024) dan tren kenaikan 2026.
  - URL: [ksei.co.id (SID 2025/2026)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE1m109ogsjMkW_1MGbZlZ5Q7dUuLO9LvBJe-JMunyhBR2uJ5EwJQhvceSRZYw5JDmengIK3U9ZzVv_HcgyNpUp-OdPbf-UBL_6F_HlCnRLW2PU7hNHwecJpHTGBg4xp-kPb6e9x2IPaUzOMR7cWDVPfuDwaV_Mu4rKlA==) | [ksei.co.id (SID 2025)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGjG8vqThLueowwUk9SwXNLErBlCuBIxlhKOFe8d1s5G8Nag-fyYXtRJha5PRE6RPPhi49F9eUsN8qJiGWWpDqnsOS5xiEuJDz6BcmYfUhMMGMY-Q5oDjOENFHvBlvhKe4oKE5294nr5LPorDYZr44kJj-PrbY=)
- **[S10]** OJK — Laporan Perkembangan Sektor Keuangan 2024 (`ojk.go.id`):
  - Judul/Cakupan: 14,87 juta SID (2024, +22,22% yoy) dan pertumbuhan piutang pembiayaan multifinance 6,92% yoy pada TW IV 2024.
  - URL: [ojk.go.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHx9jmUseeWtO_A1QMr86vvwS_tV6kK7HnVMF-Wgg7geprRnKKpuHJD3dNZnTS0y6LqBujLyTBMDCtywOh9ilxjHNXsoBVSegdA0Nn4rKjGvHcO3yKN-tUy3dxDA51ma0nu5XhpfjI6SvluTsgIhmAJVUOjRFrs40okuFOWd1nPL3w9oZzQDKFT0G5Mo6-OKxI-gu_KB7X8SBsiy_PGUoPSwQ==)
- **[S11]** OJK / APPI / Kontan — Piutang Pembiayaan dan NPF Multifinance 2026 (`appi.id`, `kontan.co.id`):
  - Judul/Cakupan: Piutang pembiayaan Agustus 2026 Rp514,08 T (NPF gross 3,04%, net 0,83%) dan Oktober 2026 Rp521,07 T (+3,12% yoy, NPF gross 2,94%, net 0,81%).
  - URL: [kontan.co.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGLUK09TOFJJ2a7S0BYzZMZ8fut5aa7An8RwFgeKqqUQ1vbis1j8zRyToV4ZxwLXqZVhEQTAoTTeleW5Lc2pkXn36sEYJquR3TpGhgKhS9zH0JrWXSk0NpqMR8AdduNm5UPfjJSmv3pbtwxmIbKHxukvqT3G-Y6N5IwYwEtj-Yx7-jGuT3ksXG9RmGDJh_SdkpMvp7yRDyZt4nZv8hQJktLG1yS7g==) | [appi.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHF12JKcURBlJQanij4leDUxBO7NFiHK6KXwAxADJHSwYPlFhjZ598yKWKfeeTv7cuttVVJu9tmNK9LimygB75wI3fGmco7SNvcWCs2mjsdYuXXO0ZA9DjqWxtd8A==)
- **[S12]** APJII — Survei Penetrasi Internet Indonesia 2024 (`apjii.or.id`):
  - Judul/Cakupan: Penetrasi internet 2024 sebesar 79,5% (221,5 juta jiwa).
  - URL: [apjii.or.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG3x4OgLDduVvOBRc-MDCcJ1gqOzd09jXUSxHf0TnFe2deevPlIDM0M1c6IMFvetTTc4b_g2gzEboRKvCysaiN0t_TwJEZX8va5FNAOq4lbsRzII_mKTDHdGJaJvwGmvfiFL2PZKw_Rt3gwUspxIeuYN1hBRRGw6fHv7HsvyvbCEaMZHy5RyhiY2LuAmaBPIISG)
- **[S13]** Penetrasi Internet 2026 (`goodstats.id`, sekunder merujuk survei APJII):
  - Judul/Cakupan: Penetrasi internet 2026 sebesar 81,72% (~235 juta jiwa).
  - URL: [goodstats.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFoGu1Y2ujfd-JnIHOp5SJcmhMheg4pghXGd-MqtuDc0BXYPfOePn3RpLnn_5uvvSzO3iGC7hRs-0sdh-sAErLFXtBvFMY8JjnnRdntZDs-_INVfkDqeAWNC_YXkQAEzL-8JDF5T67YTpy_wyRkuzR9WEv8Se42CllSPwPy0NwOTNe5wC-eJKkgTW7NtCDp182ngnVxIXu4PWwJYUBtFPMeC1FBB1MtRbBjBH4nng==)
- **[S14]** Dominasi WhatsApp Indonesia (`cnnindonesia.com`, sekunder merujuk APJII):
  - Judul/Cakupan: WhatsApp menduduki peringkat pertama aplikasi chat di Indonesia (>98% pengguna internet).
  - URL: [cnnindonesia.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGkpvdS9YE7b6zOyrMtq5WemTlYd1UOabPjlq_5oNlKqIRkSWU3W_AFmdAQZ7qzZ95QWDxNNPyO00Mwpobmyf1s0H_pSrOPRZW-y2eYZrW8H996PPIMX5m03xqypeSoysaTwD9ahLbvXU1-zXxy8953mU0CutBtyVb8y73KfqYU3CN9dEO0NYC8qyBS6G6mEcVKzqAGBFo5kPPzr4G80XTkwxLTOj4eBA==)
- **[S15]** Kemenko Perekonomian / KSP — Data Makro UMKM (`ekon.go.id`, `ksp.go.id`):
  - Judul/Cakupan: Estimasi makro total ~64–65,5 juta UMKM, penyerapan ~97% tenaga kerja, kontribusi >60% PDB.
  - URL: [ekon.go.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGztUHDbzvPjA5AeYRh7zT8UEwoA5kjXXQXGMSlJaq8dWezpgXvZ870FryQt49Z9YZ9BCFI6v9e52UkgcFp5fGkRurxx81OB4QRvfJ6OjvW_Ft2hpJzJryMsgvuDY-G5eGRnJ0ieuY2TgyH_g6T4b_QB3Q7ya4QuXJYWzgyHr2lfR8t-rSdmqpe8qe_2zCIwDS1ux_LFtY0GQN4Zm90re8WJMhPuxKBMliims8_uHsdePH8Ofs=) | [ksp.go.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFZkDw5t0jkHgce6r1OCHtlHXKMSg97tIQoicljpaVC7FSzE3UATsqD1CGGdB25CjYiDQDGYPbxYzEv9OQRQ5D8UBrFIe5aHhR1rhc0ZKC8iIDWuOILDG3moNMPNioMtF9iEkxBZBLYFmJyMNSnQSzTUT6MH0UwiS-sfXCwByawAnhjyCE3Cxdb02jlyUlHSsEhUh989uoFvM5srqjXEYMU-nFSmBdZDVms)
- **[S16]** Kadin Indonesia / SIDT-UMKM (`kadin.id`):
  - Judul/Cakupan: Data terverifikasi SIDT-UMKM sektor non-pertanian per 31 Des 2024 (30.178.617 unit) dan 31 Des 2025 (30.209.069 / ~30,21 juta unit, ~99,7% mikro).
  - URL: [kadin.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhvuOIIPBfEwItVYOnVHSygskCwu1gneHhUc_ritYkHR5h6SXs1Ev9qN1QXsWiQy_kY33ZlfpxyJPbAUm3M5sEunxiCjlgeXrK51IxFqcfckYI9Qqx2h7NEG1Ng5ziwtJasUG6DBqKX4A=)
- **[S17]** Rincian Tarif & Kategori Pesan WhatsApp (`leadpattern.com` / `cekat.ai`, sekunder):
  - URL: [leadpattern.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH6LMOjDv9ok7TnHh7FrLq8BENML0iIx1AWTSVxS_VLn8U2-P_VXYgW8NDcDn5pya5k3v_pQk0EtePXu9RgN4rKQ9ppvau0VGptGoEk6LU73aJnwSfmwWc1rdoL6ZbW7yR_XsJ0niEpYIk0iA==) | [cekat.ai](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFQTaHoPEoBFBLWsMaZlo77txBCtQh3-t7cZgDf9jSwsivQ51naI19u50R3Av5A7DM6vLXIowcTtWkK_ElkGovEenTCp5oF7I3zT3imN2b3DiLmK-nBwmcIGZ3r9GEcKrazaNeOlx6m9oE9yQhO2czyxosTkww_Vlj4hBXp3az-GBY_maoNb0qGpJVu)
- **[S18]** MyRepublic Indonesia — Saluran Dukungan Resmi (`myrepublic.co.id`, `wa.me/6288981500818`, `kumparan.com`):
  - Judul/Cakupan: WhatsApp resmi `08898 1500 818`, Call Center `1500 818`, cabang lokal, dan prosedur pelaporan.
  - URL: [myrepublic.co.id (Kontak)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEblOLPPOfuHhlLFp-rdIxHscxeWO15FTPKoCN7RpOW-jV6asBX_FpHO0rCvsfLpNjONJeqLfgtULhlspQZrY1jusfM3xFr7gagydb_2rs460oLxNNqElY=) | [myrepublic.co.id (Bantuan)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFA_30DFAYNVhqzgdLoFdlOVi-t9RQJ7Y5h1FfyVRjs0ioimEWTlTypzAJiND4oyXDOIlTwGtWKUpsHqvVFW1iIS5wA1MTFzEAOBGmA_37LOQ2-bleCbsGbDH_vRyWbPcOwdTcWkVZSjA==) | [wa.me/6288981500818](https://wa.me/6288981500818)
- **[S19]** Media Konsumen — Keluhan Pelanggan MyRepublic (`mediakonsumen.com`):
  - Judul/Cakupan: Keluhan gangguan LOS lampu merah berulang, durasi penanganan lambat, tuntutan kompensasi/SLA, dan jawaban normatif CS serta tanggapan resmi manajemen.
  - URL: [mediakonsumen.com (1)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFOj1TNcggR523O48zTN8fFPFKzcmNuZWUprv3qUbta4jzEc_RF70V94VLTv0LltdCAaoF-R7pDep3wA97zS-qGXCFh-7zt-XU1JiOyvePI42Lal-2XiYNcdjOve518g_ijxNy3pmehMApcKj519gZBft3w5s1BEvUOy5IhixD62W924XBy9sgyH3ayJ7qd2X2vsQLETvxTplDysn7JcGQ77PW8LwnvBE-b4NiThwIWo70r9Lnq--_EiWLKUPfNzVjKzg==) | [mediakonsumen.com (2)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQF3ziTmPL8F93y9Us-B-miW449HnqveV25InzJh65-j58moxnMWOKHSGRn5DtX2-sFUFt8pWukpLkqW7Agg2FNuuSdyjfmTY6HRak6e1rGL2uHSJdATXy_G0C9PE9VDeXEJjlNRHMR8EdyUuI0GxjldVKnArnKZRal6ewRSpfcdxSzV70HoAExeZgek72Z6zctuS4iIP6viHc4B_1vvsAGJBvGc) | [mediakonsumen.com (3)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQG06UsyvfP8Qaww13VB1eGWhTbQ0ooNMRTofuxoEyDS0_HheIjfWU8UDvcEcZz-8HmLqf_irQ8IsjZ-Xj_EKCzTBmvxnF-vrP9oMWHmtcaXMP6k3r63GVRSxWBbcVLZXkAl)
- **[S20]** Kompas — Keluhan Layanan & Jadwal Teknisi MyRepublic (`kompas.com`):
  - Judul/Cakupan: Keluhan keterlambatan realisasi kunjungan teknisi dan respons CS normatif.
  - URL: [kompas.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEfvlwhwssK5-qYqhd-RGH6muHH3CZNdbpRsSzTnXQk9ivGxl2AABoKL0q13w5N_C2LgdWrq5C0aXzpyrqYHRnb2bMDN6iQ67vFShc_FxZuAaCLkikEX7VtTRC47KRS-hn0BR2CO941d-bE33kIQMnOwzncFNpluJKmeEQ74nYnflLU4MZpQ6soEYMetbsHwcD7BNEPdNgCTMfTcgOFKpzHEDmbTcj_nxWfikUDUNbk30BdnzqQcAFWaUgI_mk=)
- **[S21]** PT Sinarmas Sekuritas & SIMinvest — Pendaftaran & Peringatan Penipuan (`siminvest.id`, `sinarmas.com`, `cekfakta.com`):
  - Judul/Cakupan: Prosedur pembukaan akun e-KYC & RDN (`cs@sinarmassekuritas.co.id`), WhatsApp resmi SiMona `0887 5050 700`, Call Center `150 555`, serta peringatan grup WA/Telegram palsu mengatasnamakan SIMinvest.
  - URL: [siminvest.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQE819aC5_GyQqseodn-OsWnG2AqYj8DxypgWdfK22H4abOM_2iWSK8b5Xk2rDFCFdGsEALG8br6NEmHoeyZ7b5RhLIDeMFNo7qb6k3H7kT7) | [sinarmas.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGGvxRc9SLb53SLAhwZWHZbGPVLD10Q0oR4I-dUDQ-CaSvC2S4eETK0flGTvN_gBE0Ptkoc60-xNLWi9qC_TMf6wsALVO105kwX-quBzrZJv-6jB4IgSRNyI8fm) | [cekfakta.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHLEYG7zyFC5ufa-A7_RumLMnPSDRb4upmiJY7VgLR8FMmWvlFE7NGMjSSdqaTs6mG30epwoWXWg-fuZmU_OLuhlic6_HuCSNjv47YcD4t2lzifGtgtvQ==)
- **[S22]** Ulasan Aplikasi SIMinvest (`apple.com` App Store + ringkasan ulasan publik):
  - Judul/Cakupan: Ulasan pengguna seputar kestabilan login/aplikasi serta kendala e-KYC dan sinkronisasi RDN.
  - URL: [apple.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQH4gw6mJa-rxSQM9GrkWMpQcsX3qLtHJIKST1l6P_zuBxJzb0RKDAFB-upFzzjq8eMxgj-gu8DLcaffu2MoLfXWogMJqNfn70_wbEHd-tV2tiUk0jLNICwUoKWLAdm0LsNPJvYauZDqaQWpksm5zp7ujJyjfdZM6blPNLuI7HmtElLYJA==)
- **[S23]** (Digabung ke S21 — `cekfakta.com` terkait penipuan mengatasnamakan SIMinvest).
- **[S24]** XLSMART — Produk & Solusi B2B (`xlsmart.co.id`):
  - Judul/Cakupan: Solusi kolaborasi & digital rewards XLSMART for Business.
  - URL: [xlsmart.co.id (Collaboration)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHiIzSoWh0hzeKU0LVZ-ewd7Ipb7j1YC2ZNF4d8RxbAsgyFdDHExIULIiQ7uj6kNE1gxxFAonc5GBZVoAyudjkf-lXS1JBaoK3TxFNY4_lQJuI_zD8NsQ==) | [xlsmart.co.id (Digital Rewards)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEfOa75pUps13KeWNNQ54lVUl9uFFxztZFk_O_tW2RZ4-5BXUJhwDKGojgtweI_kBEIzzd0U1qTuBUFZ3JIzoeLR6CLIrqe9XZ84-CoUibOgv1Rx4Dm-GTJCFCamj-8iXmiQWHyF6GiqyfAzKVPrg==)
- **[S25]** Peluncuran estaBiz (`estabiz.xlsmart.co.id`) pada BRAVO 500 Summit (`indexsumut.com`, `sewaktu.com`, sekunder):
  - URL: [indexsumut.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQELP_KlXkDtmu4Pa2PntJupTi2vXRLk--sokjcU6k3VkGcfz-LuanRSnhvUMrJ-ewpzhXMrskrEEAx1npc1J1zS7MQGITGAiO_qmWM8M2RKw7Hwxcv-L8-jbeU8mofWpTVZgL2x2WLi52fRSyA_7dnR6-gHDcSKqXYV6LRP6CzycjxmKuhu4wpUXzQXpxAa370tOX9Gl5FSnrgUK7XOnjZh6Ruun6qZFfYXWLaLP4dNc751CA==) | [sewaktu.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGXdUZuF-8KnSDs8hmjT-BiawYaVncGN8oDeqbC6fkDqo7tIX2A_JE4mcDHhJ6uHfWDp9JpgNm0FyDpdBfrWo7eQdR1uhkOhdicdhremXzVwG3FpOf1C0Ki7E5zwPrBXOjuLHtqejyKPjAFlfYHdU3_kzF5TiQqQLi10iDxfIfOrgrDHpFe9fe7u7ZeZ8W6YL6MB8aN_9OFGd9rgaek7m_dMeGsvVtLa9HCbImvTCnTXH-Jb9dzs_JoRFuEUaZ3NUyHgBP-FDO5SQ==)
- **[S26]** PT Sinar Mas Multifinance — Kontak Resmi, OJK/LAPS SJK, Laporan Tahunan (`simasfinance.co.id`):
  - Judul/Cakupan: WhatsApp pengaduan/layanan `0813 1789 9917`, Call Center `(021) 5058-8888`, email `simascare@simasfin.id`, status berizin OJK & anggota LAPS SJK.
  - URL: [simasfinance.co.id (Layanan)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQEXHtvrAt5phblpjLCBpGQ7V4J19Ju4C5z7sHMTiY5G4HyzeX1P0R7kRih3-eGXLggayltz92iPTZL8bBG_tHeaANYF7T-htcvzbiOsHhwnOS5p3pHj6tlVzWVz00j1H97ydgPEaRr1) | [simasfinance.co.id (Pengaduan/OJK)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFD2dmu4cD7ThwZ48-KCIHAK7CMqBnqzR-bhw698eN4EErND-4kEE-th3lYo7C5zpfuZsr1L9wUFRvqldsPDQGsQSYFLkPcfZFyu8GvqrKQXyZy8xWKmtH6cFJwunqgk0CjF6ECaFar) | [simasfinance.co.id (Annual Report)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHihISMopXR3yVB77N-SUblrGpOZSuhKC1DjdAMhw431PdolenmoQkTmIViOj7mrlY28cxnri31o3vB6FDTXUwCdxCTUcz1BmGwl_kLtIe2UFwKSbBj7NXOlI81Q51vM61F6YU0P4w=)
- **[S27]** GWS Wellness, `wund+`, `Oliv+`, GWS Medika (`gwswellness.com`, `wundplus.co.id`, `gwsmedika.id`, `sinarmas.com`):
  - Judul/Cakupan: Spesifikasi produk `wund+ Wound Spray` (HOCl), `Regeneration Cream` (MicroSilver), `Scar Gel` (medical silicone + *Centella Reversa*), serta `Oliv+ care` intimate hygiene.
  - URL: [gwswellness.com (wund+)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGtfV2pefwnkOUw7J7h-QaOskX6yYns-zNQH5-d4jQLjaR-HiAcAWawrSZBDaraySVSuYQ7KAIJUwWf_1Ll6Zc_pLRpf8O_E894_ExtCWi7rn_9gk5p9jrzIBCX-yc7_H_MfgHPEeoyee--_WVZteehVUOHE4i4A5-m9jLoXQ==) | [gwswellness.com (Oliv+)](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHRVZqG0HSzUFsOPC5dFx0li5zK1N67V26qEBX2NRfMo5aoBU2giwD0zt7lzbR1RS4hSf8U0BftcoTD0FFZOJeRpBsukWmg72HRrdhB0PMgaO3krNMQcV4otw==) | [wundplus.co.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQGLIrx-z3-wwgGeDL2dn9jxkqlUqN9Xy_qPPBna86PpWtMd7tlcJF4N-mTBM_fWDLKp77_bGi6BL47-9o3BgqdqNNYI43qv0x5urhSCHw==) | [gwsmedika.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFcW_MaLZ-WQHt_Oy6mYz1esS9Ejxmx2R_xH9KAzlfovvVUUAfvnYc7k98VnuwUShVWO4xi-G049a0BSfR0EKc9xiy62iYWri3hbnz_B012-lo39nUGLTEArUTHMbfMTbxrFKGXDtmIJ3Vcehvpt4xkA_wWT9Y87-8MP0_u5BQaWBzUKb5oduqA) | [sinarmas.com](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQFd91OWMAG5BNHFr-CH2Tbldcov7WePDO7quN9iDLDepJZgv5tPhP8kzWqMtZe-E5BJX7LxoWH5lzBlB-i0I2hUPOmBZgANGbFHlCupwsP_-RroFgrdVMnKfWbRDirMvC6hceHbCT4wUSKDKN2CsTWHYjTbvtMLoYmQwrByJs4-ZUdz3xGDFw9Odqjz_QlfD7iZKy39FCjJL9hjVZzH3VMHFRAXnJ6Rc8dRqg==)
- **[S28]** Kemenkes RI — Pengawasan Alat Kesehatan & PKRT (`kemkes.go.id`):
  - Judul/Cakupan: Kewajiban izin edar resmi bagi alat kesehatan/PKRT maupun produk perawatan kesehatan topikal di Indonesia.
  - URL: [kemkes.go.id](https://vertexaisearch.cloud.google.com/grounding-api-redirect/AUZIYQHhNkPtvym7esTK8XxQja7tckaSbvFQorsxEcskXWeO1ps5y5TNIAtGQceAus2F5rVmD3IQcYhHUdGhl_00c-SOLs9u1oG3nQLPUiwH4Ld3WrNoKx4kkXkcIoN3rGFlSOUblg==)
