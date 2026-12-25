# FR1 — lembar keputusan use case

Status: RESMI DITUGASKAN — **SIMinvest (`P01 h.15`)**. Konfirmasi assignment resmi oleh pengguna pada 25 Des 2026. (Catatan aturan awal `P01 h.5`: maksimal dua, satu berarti ditugaskan ke pilihan itu, kosong berarti acak; tanda terima form dan catatan verbatim Tech Mentorship tetap perlu dilampirkan bila tersedia.)

| Brand / P01 | Hambatan brief | Hipotesis pembeda untuk diuji | Bukti yang dapat menggugurkan |
|---|---|---|---|
|ESTABIZ 10|Pilihan berlebih, digital dan fisik terpisah|Mulai dari kebutuhan operasi UMKM, bukan katalog|Hambatan utama ternyata harga, bukan pilihan|
|MyRepublic 11|Mengulang laporan, teknisi tanpa kabar|Pertahankan konteks sampai pengguna mengonfirmasi pulih|Status lapangan tidak tersedia atau tidak tepercaya|
|GWS Wellness 12|Malu bertanya, salah SKU|Konsultasi privat dengan batas aman tanpa diagnosis|Pengguna enggan berbagi bahkan lewat chat|
|Sekuritas 13|Selfie, profil risiko, NPWP|Bantuan pada langkah yang macet, bukan pesan umum|Kendala mayoritas tidak bisa diatasi edukasi|
|Multifinance 14|Lupa atau kesulitan membayar|Bedakan butuh petunjuk vs bantuan manusia|Kendala daya bayar dominan atau jalur bantuan tidak ada|
|SIMinvest 15|KYC ditolak dan aktivasi rendah|Pisahkan pemulihan data dari edukasi pascapersetujuan|Status penolakan tidak tersedia atau pengguna belum siap investasi|

## Cara membandingkan, bukan prediksi skor juri

Masing-masing anggota menilai mandiri sebelum diskusi. Pakai 8 bobot di proposal/OUTLINE.md. Untuk setiap aspek beri 1 = lemah, 3 = masuk akal tetapi belum teruji, 5 = kuat dengan bukti relevan; 2/4 antara keduanya. Tulis sumber atau ? jika belum tahu. Hitung Σ(bobot × median nilai anggota / 5). Jika ada ?, tampilkan rentang 1–5 untuk aspek kosong; jangan urutkan secara pasti bila rentang bertumpuk. Mutu tim/proposal diasumsikan sama kecuali ada bukti khusus.

Untuk dua teratas, bandingkan akses responden 48 jam, beban regulasi, kebutuhan integrasi, alternatif non-AI dan sensitivitas jika asumsi terlemah salah. Jangan simpulkan brand sepi peminat tanpa data.

### Catatan keputusan

- Nilai per anggota: brand | aspek | nilai | bukti | alasan | keraguan
- Finalis A/B dan argumen terkuat menentang masing-masing: **MyRepublic** (platform bersih, tetapi tanpa baseline numerik di brief) vs **SIMinvest** (funnel & CAC paling terukur, tetapi vertikal Finance dikecualikan pada native MBA dan ada risiko scam WA). *(Arsip kartu banding pra-seleksi tersimpan di git commit `8bc3c39`.)*
- Pilihan tim + alasan + waktu + konfirmasi pengiriman: **SIMinvest (`P01 h.15`)** — dipilih tim **DC4C** (`SMH26-GZNX47`, **Universitas Negeri Semarang**) pada 16 Des 2026 karena funnel & CAC paling terukur dan cocok dengan 6-stage loop.
- Assignment resmi + sumber: **SIMinvest (`P01 h.15`)** — broadcast konfirmasi panitia **17 Des 2026 pukul 07.51 WIB** untuk Tim **`DC4C`** (`SMH26-GZNX47`, **Universitas Negeri Semarang**), tenggat proposal **31 Des 2026 23.59 WIB** (kuota lolos Top 24: **4 tim per use case**, `E28`).
- Pembagian riset internal tim (keputusan rapat 23 Des 2026 menuju review Jumat ~19.00 WIB): **3 problem sisi SIMinvest/pengguna** + **2 problem sisi Meta/kanal**, disatukan dalam proposal **`SIMinvest Buddy`** dengan arsitektur dua jalur & pagar kepatuhan (Meta Zero-PII, POJK 8/2023, 5/2019, 22/2023, UU PDP 27/2022).

### Pertanyaan mentor sebelum keputusan *(Status: Terjawab sebagian via `E19`–`E24`, `E28`; fase seleksi ditutup)*

1. Apakah enam tahap wajib sama dalamnya untuk kasus after-sales? Apa definisi sukses yang dipakai brand dan periode baseline?
2. Apakah MBA menerima event eksternal, memanggil backend, meneruskan konteks ke manusia dan mendukung deep link? Apa yang boleh disimulasikan?
3. Apa batas follow-up, persetujuan pelanggan, penggunaan AI untuk proposal, dan kewajiban disclosure? Apakah ada pembaruan brief atau template?
