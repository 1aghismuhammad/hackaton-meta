# Martech Hackathon 2026 (1ENGAGE x Meta)

## Proposal Bisnis: Use Case SIMinvest (PT Sinarmas Sekuritas)

### SIMinvest Buddy
**Pemulihan KYC dan Aktivasi Transaksi Pertama Investor Pemula melalui WhatsApp Resmi SiMona**

| Identitas Tim | Keterangan |
|---|---|
| Nama Tim | DC4C |
| Kode Tim | SMH26-GZNX47 |
| Institusi | Universitas Negeri Semarang |
| Use Case | SIMinvest (PT Sinarmas Sekuritas, assignment 17 Des 2026) |
| Nama File Final | SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest.pdf |
| Tanggal Pengumpulan | [Isi Tanggal Submit, batas resmi 31 Desember 2026 pukul 23.59 WIB] |

**Anggota Tim (lengkapi nama lengkap sebelum ekspor PDF):**
1. [Nama Lengkap - Dhifansa] (Business Strategy dan Project Lead)
2. [Nama Lengkap - Aghis] (AI, Technology, dan System Development)
3. [Nama Lengkap - Ghani] (Product Research dan UX Design)
4. [Nama Lengkap - Raja] (Marketing, Customer Engagement, dan GTM)
5. [Nama Lengkap - Rafa] (Business Analyst dan Financial Strategy)

*Catatan sumber: Cover dan Bab 8 (Appendix) berada di luar hitungan 8 sampai 10 halaman isi utama (P01 h.24). Label [Brief] merujuk pada data panitia, [Fakta-V] pada pengecekan langsung, [Eksternal-Snippet] pada ringkasan sumber resmi, dan [Simulasi] pada perhitungan parametrik.*

<!-- PAGE_BREAK -->

# 1. Executive Summary

Dari Rp500.000 biaya iklan untuk 100 instalasi aplikasi (Rp5.000 per instalasi), SIMinvest hanya mendapat 3 pengguna yang sampai ke transaksi pertama (P01 h.15 [Brief], E03). Sisanya 97 orang berhenti di tengah jalan. Akibatnya, biaya akuisisi (CAC) naik ke Rp166.667 per pengguna bertransaksi.

Masalah paling mahal ada pada 9 orang yang sudah mau repot memulai verifikasi identitas (e-KYC). Dua orang berhenti di tengah formulir. Sebanyak 25% dari 7 orang yang selesai mengisi (1,75 orang) ditolak karena kesalahan data yang sebenarnya bisa diperbaiki. Lalu 41% dari akun yang sudah disetujui (2 orang bulat) tetap tidak pernah membeli produk apa pun (E04). Menambah anggaran iklan sebelum menambal tiga kebocoran ini hanya membuat biaya akuisisi makin boros.

Pengecekan tim di lapangan menguatkan pola tersebut. Dari 50 ulasan terbaru bintang 1 sampai 3 di Google Play Store ([Fakta-V]), 40% keluhan berpusat pada gagal verifikasi KTP/wajah dan urusan RDN/bank. Saat tim menguji langsung akun WhatsApp resmi SiMona (0887 5050 700) pada 28 Desember 2026, bot menu statis hanya mengulang daftar 10 FAQ ketika ditanya soal gagal KTP. Lebih parah lagi, saat ditanya apakah nomor tersebut resmi dari SIMinvest, bot justru mengirim file Form_Perubahan_Data_Individu.pdf yang meminta pengisian alamat dan nomor KTP dengan tinta hitam.

Kami mengusulkan **SIMinvest Buddy**, yaitu pembaruan pada kanal WhatsApp resmi SiMona (0887 5050 700) agar bisa menghubungi dan membantu pendaftar secara aktif di luar aplikasi ([Fakta-V] E15). Tugasnya sederhana. Pertama, memakai Kode Sesi 4 digit (#4829) dari dalam aplikasi agar pengguna yakin chat itu resmi, bukan penipuan. Kedua, menjelaskan alasan gagal KYC dengan bahasa biasa dan memberi tautan langsung ke layar perbaikan di aplikasi tanpa meminta foto KTP atau NIK di chat. Ketiga, membantu 41% akun pasif lewat formulir WhatsApp Flows singkat menuju pilihan belajar mulai Rp10.000 di SimGoal, ditambah tombol telepon suara WhatsApp gratis ke petugas CS jika masalah mentok (E24).

Agar aman untuk perusahaan efek di Indonesia, sistem ini memakai lima batas aturan. Jalur demo hackathon memakai sandbox Meta Business Agent dari 1ENGAGE, sedangkan produksi memakai WhatsApp Cloud API dan WhatsApp Flows karena aturan Meta mengecualikan sektor Finance pada native MBA (E06, E12, E22). Filter otomatis memblokir input NIK dan foto KTP di chat (E11). Verifikasi e-KYC tetap berjalan penuh di aplikasi resmi SIMinvest sesuai POJK 8/2023 (E25). Bot dilarang memberi saran beli atau jual saham sesuai POJK 5/2019 dan 22/2023 (E17). Seluruh pesan proaktif hanya dikirim ke pengguna yang memberi izin, dan berhenti seketika saat pengguna mengetik STOP sesuai UU PDP 27/2022 (E29).

| Indikator Utama (Tersinkronisasi Excel) | Kondisi Awal [Brief] | Rentang Uji Sensitivitas [Simulasi] | Catatan Penting |
|---|---|---|---|
| Pengguna sasaran intervensi | 5,75 orang / 100 instalasi | 63,9% dari pendaftar KYC (5,75 / 9) | 2 macet KYC + 1,75 gagal data + 2 pasif (E10) |
| Tambahan pengguna transaksi (Δ) | 3,00 orang / 100 instalasi | +0,50 s.d. +1,50 orang (bukan prediksi) | Batas atas hitung teoritis Δ_max = +3,9071 |
| CAC iklan saja per transactor | Rp166.667 | Rp142.857 s.d. Rp111.111 (-14,3% s.d. -33,3%) | Dihitung dari Rp500.000 dibagi (3 + Δ) |
| CAC lengkap (+ biaya WA dan LLM) | Rp166.667 (tanpa WA) | Rp146.049 s.d. Rp113.593 (-12,4% s.d. -31,8%) | Termasuk Rp11.170 per 100 instalasi, belum C_fixed |
| Biaya pesan WA murni (+ PPN 11%) | Rp0 | Rp4.553 s.d. Rp14.969 / 100 instalasi | Hanya 0,9% sampai 3,0% dari biaya iklan (E13) |

**Usulan keputusan:** SIMinvest tidak perlu langsung menerapkan sistem ini ke semua nasabah. Cukup uji dulu lewat Pilot A/B Test selama 30 hari pada 10% sampai 20% pendaftar baru yang memberi izin, lalu bandingkan hasilnya dengan pesan template statis biasa. Jika ada 1 saja kebocoran data pribadi, 1 pelanggaran aturan saran saham OJK, atau tingkat blokir mencapai 3%, uji coba langsung dihentikan.

<!-- PAGE_BREAK -->

# 2. Problem Statement & Market Opportunity

## 2.1 Funnel Akuisisi SIMinvest dan Populasi Bocor

Dari 100 orang yang menginstal aplikasi SIMinvest lewat iklan (biaya Rp500.000), 42 orang membuka beranda dan hanya 9 orang yang mulai mengisi e-KYC. Dari 9 orang berniat tinggi ini, 5,75 orang (63,9%) berhenti sebelum bertransaksi pertama (P01 h.15 [Brief], E10). Catatan transparansi (E09): kolom Product pada slide SIMinvest (P01 h.15) sama persis dengan slide Multifinance (P01 h.14), sehingga analisis ini hanya memakai data Profile, Customer, Pain Points SIMinvest, dan pengecekan langsung siminvest.id (E15).

| Tahap Funnel (per 100 Instalasi) | Jumlah [Brief] | Kebocoran | Fokus Penanganan SIMinvest Buddy |
|---|---:|---|---|
| Instalasi iklan (Rp5.000/install) | 100 | - | Kanal awal opsional lewat iklan Click-to-WhatsApp |
| Membuka beranda aplikasi | 42 | -58 orang | Jawab pertanyaan dasar soal OJK dan modal Rp10.000 |
| Memulai proses e-KYC | 9 | -33 orang | Izin pesan WA di aplikasi dan Kode Sesi #4829 |
| Menyelesaikan pengisian KYC | 7 | -2,00 orang (macet) | Target 1: pengingat dan panduan lanjut KYC (>2 sampai 6 jam) |
| Disetujui / RDN aktif | 5 | 1,75 gagal data (25% x 7) | Target 2: penjelasan kode error dan tautan perbaikan |
| Transaksi pertama selesai | 3 | -2,00 orang (brief: 41%) | Target 3: bantuan top-up RDN dan pilihan belajar Rp10.000 |

## 2.2 Lima Akar Masalah dan Hasil Pengecekan Lapangan

Kebocoran di atas berasal dari tiga kendala di sisi produk dan pengguna SIMinvest, ditambah dua kendala di sisi kanal komunikasi:

1. **Gagal KYC dan kualitas data (M1).** Foto e-KTP buram atau silau, verifikasi wajah (VerMuk) gagal, ejaan nama di rekening bank berbeda dengan KTP, rekening bank tidak aktif (dormant), serta mahasiswa bingung saat melihat kolom NPWP (E27).
2. **Berhenti setelah akun disetujui (M2).** Sebanyak 41% pemilik RDN aktif hanya melihat-lihat aplikasi karena bingung memilih dari ratusan saham, takut rugi, dan tidak paham cara mengisi saldo RDN (E04).
3. **Fitur pemula kurang terlihat dan curiga penipuan (M3).** SIMinvest sebenarnya sudah punya fitur modal Rp10.000, SimGoal, dan SimInvest Lab ([Fakta-V] E15), tetapi info ini sering tidak muncul saat pemula sedang ragu. Di sisi lain, banyaknya grup WhatsApp dan Telegram palsu membuat orang mudah curiga pada pesan proaktif (E14).
4. **Kanal terputus saat pengguna keluar aplikasi (M4).** Begitu pengguna menutup aplikasi karena gagal KYC atau bingung cara setor dana, bantuan di dalam aplikasi tidak bisa lagi menjangkau mereka.
5. **Pesan satu arah yang mudah diabaikan (M5).** Notifikasi aplikasi dan email tidak bisa menjawab pertanyaan khusus tiap orang. Sementara pesan di WhatsApp punya aturan ketat soal larangan data pribadi dan kategori Finance (E06, E11).

**Temuan langsung tim DC4C di lapangan ([Fakta-V], rincian dan 3 tangkapan layar tersensor ada di Appendix B):**

Pertama, dari koding 50 ulasan terbaru bintang 1 sampai 3 di Google Play Store (9 Mei sampai 24 Desember 2026, dari rating umum 4,62 atas 21.080 ulasan), sebanyak 40% keluhan jatuh pada urusan verifikasi identitas e-KYC/VerMuk (18%, 9 ulasan) dan kendala RDN/rekening/top-up (22%, 11 ulasan). Sisanya soal login/performa aplikasi (22%), fitur transaksi (12%), dan layanan pelanggan/lainnya (26%). Menariknya, ada pengulas pada 31 Agustus 2026 yang menulis respon CS cepat dan ramah, tetapi tetap memberi bintang 2 karena status verifikasinya macet tanpa kejelasan. Jadi kecepatan CS saja tidak cukup tanpa info status dan cara perbaikannya.

Kedua, pada 28 Desember 2026 pukul 14.09 sampai 14.10 WIB, tim mencoba mengirim pesan ke akun WhatsApp resmi SiMona (+628875050700). Sapaan awal hanya dibalas daftar 10 FAQ dengan batas waktu 3 menit. Saat ditanya "kenapa verifikasi KTP saya gagal terus yaa", bot mengulang menu yang sama tanpa penjelasan. Saat ditanya "Apakah nomor ini resmi dari SIMInvest", bot justru mengirim Form_Perubahan_Data_Individu.pdf yang menyuruh pengguna mengisi nama, alamat, dan nomor KTP dengan tinta hitam. Uji ini membuktikan langsung masalah M4 dan M5. Sebagai catatan keterbatasan, sampel bintang 1 sampai 3 mencerminkan kelompok yang mengeluh (bukan seluruh nasabah), dan wawancara langsung pengguna (R01 sampai R05) dijadwalkan masuk pada tahap Pilot 30 hari.

<!-- PAGE_BREAK -->

## 2.3 Peluang Pasar, Benchmark Industri, dan Posisi Kompetitor

Jumlah investor muda di Indonesia terus naik dan hampir semuanya memakai WhatsApp setiap hari. Masalahnya, pemahaman keuangan belum secepat pertumbuhan jumlah akun. Artinya, yang kurang bukan akses ke aplikasi, melainkan bantuan yang mudah dimengerti saat orang baru mulai mendaftar.

| Lapisan Pasar | Estimasi Data (2024 sampai 2026) | Sumber dan Status | Arti bagi SIMinvest |
|---|---|---|---|
| TAM (Pengguna Digital RI) | 235,26 juta pengguna internet (81,72%, APJII 2026) dan lebih dari 98% memakai WhatsApp. SNLIK OJK-BPS 2025 mencatat literasi keuangan 66,46% melawan inklusi 80,51% (selisih 14,05 poin, naik dari 65,43% vs 75,02% pada 2024). | [Eksternal-Snippet] APJII, OJK-BPS (E16) | Pengguna tidak perlu memasang aplikasi tambahan. WhatsApp jadi tempat paling wajar untuk menutup celah pemahaman pemula. |
| SAM (Investor Ritel Muda) | 20,34 juta SID di akhir 2025 (naik 36% sampai 37% dari 14,87 juta pada 2024) dan terus tumbuh mencapai 35,78 juta SID di akhir 2026. Sekitar 52% sampai 55,25% berusia 30 tahun ke bawah. | [Eksternal-Snippet] KSEI (E16) | Anak muda mendominasi jumlah akun, tetapi porsi dana kelolaannya masih di bawah 4%. Aktivasi transaksi pertama jadi kunci. |
| SOM (Pendaftar Sasaran) | 5,75% dari total instalasi iklan (63,9% dari pendaftar KYC). Pada simulasi 100 ribu sampai 500 ribu instalasi per tahun, ada 5.750 sampai 28.750 orang sasaran setiap tahun. | [Brief] P01 h.15 + [Simulasi] E10 | Menyelamatkan pendaftar yang sudah terbayar biaya iklannya jauh lebih murah daripada membeli trafik baru. |

**Kenapa WhatsApp bekerja lebih baik dari notifikasi biasa.** Notifikasi aplikasi sering dimatikan dan email jarang dibuka. Keduanya juga satu arah. Di sektor keuangan Indonesia, studi kasus resmi WhatsApp Business bersama Bank Mandiri ([Eksternal-Snippet] E26) mencatat bahwa alur pesan verifikasi di WhatsApp menyumbang 37% dari total konversi dan menaikkan respon nasabah terhadap notifikasi verifikasi sebesar 56% (ditambah kenaikan 42% pada pendapatan bunga bersih program cicilan). Angka ini adalah pembanding eksternal dari perbankan, bukan janji hasil otomatis untuk SIMinvest.

**Tarif publik SIMinvest dan perbandingan dengan kompetitor.** Dari informasi publik ([Eksternal-Snippet], untuk dicek ulang di S&K aplikasi saat finalisasi), SIMinvest menerapkan minimal deposit Rp0, reksa dana mulai Rp10.000, bebas biaya admin bulanan, serta biaya beli saham sekitar 0,14% sampai 0,15% dan jual 0,24% sampai 0,25%. Posisi SIMinvest terhadap pesaing ritel tampak di tabel berikut.

| Aspek Layanan | SIMinvest (Saat Ini) | Bibit | Stockbit Sekuritas | Ajaib | Nilai Tambah SIMinvest Buddy |
|---|---|---|---|---|---|
| Perbaikan gagal e-KYC | Pemberitahuan umum, belum ada alur pemulihan di WA | Sinkronisasi NIK/HP dan RDN Bank Jago | Perbaikan di dalam aplikasi dan Live Support | Email alasan penolakan, panduan dormant, Live Chat | Kirim alasan kode error di WA, jawab kendala khusus, dan tautan langsung ke layar perbaikan |
| Aktivasi transaksi ke-1 | Fitur Rp10.000 dan SimGoal kurang terlihat (41% pasif) | Robo-advisor profil risiko langsung ke RDPU | Komunitas Stream dan virtual trading | Tampilan ringkas dan promo di dalam aplikasi | Formulir WA singkat, panduan top-up sesuai bank, pilihan SimGoal Rp10.000, dan tunda pengingat gajian |
| Rasa aman di kanal chat | Punya SiMona 0887 5050 700, tapi terganggu grup palsu | Dominan di dalam aplikasi | Dominan di dalam aplikasi | Dominan di dalam aplikasi dan email | Kode Sesi #4829, blokir NIK otomatis, dan tombol telepon suara WA CS gratis |

<!-- PAGE_BREAK -->

# 3. Strategic Solution: SIMinvest Buddy

## 3.1 Konsep dan Tiga Fungsi Utama

SIMinvest Buddy bukan akun bot baru yang terpisah, melainkan pembaruan langsung pada nomor WhatsApp resmi SiMona (0887 5050 700). Dari sisi pemasaran, fungsinya menjaga agar anggaran iklan yang sudah dibayar tidak terbuang saat pendaftar macet. Dari sisi pengguna, bantuannya datang sesuai kondisi akun saat itu tanpa meminta data pribadi di chat.

Cara kerjanya bertumpu pada tiga fungsi utama:

1. **Verifikasi kanal dengan Kode Sesi (Anti-Scam).** Saat pengguna mulai mendaftar e-KYC di aplikasi, mereka bisa mencentang izin kabar lewat WhatsApp dan langsung melihat Kode Sesi 4 digit (contoh: #4829). Pesan pertama dari SiMona wajib memuat kode yang sama, disertai pengingat bahwa SIMinvest tidak pernah meminta foto KTP, OTP, PIN, atau transfer ke rekening pribadi (E14).
2. **Bantuan perbaikan KYC tanpa data pribadi di chat.** Saat pendaftaran berhenti lebih dari 2 sampai 6 jam (kyc_stalled) atau ditolak karena data bisa diperbaiki (kyc_rejected, seperti foto KTP silau, gagal VerMuk, nama bank beda, rekening dormant, atau NPWP mahasiswa), bot menerjemahkan kode kendala itu ke bahasa sederhana. Jika pengguna telanjur mengetik 16 digit NIK atau mengirim foto KTP, filter otomatis langsung memblokir dan tidak menyimpannya (E11). Pengguna lalu diberi satu tombol tautan langsung ke layar perbaikan di aplikasi agar tidak perlu mengulang formulir dari nol.
3. **Tangga aktivasi transaksi pertama mulai Rp10.000.** Untuk 41% akun aktif yang belum bertransaksi (E04), pada H+1, H+3, dan H+7 bot mengirim formulir WhatsApp Flows 2 layar (sekitar 10 detik) guna menanyakan hambatan utama. Jika bingung isi saldo, bot memberi langkah top-up sesuai bank pengguna tanpa menampilkan nomor RDN lengkap. Jika takut rugi atau bingung memilih produk, bot menjalankan Opsi C yang membandingkan reksa dana pasar uang atau SimGoal mulai Rp10.000 ([Fakta-V] E15) dengan kisaran harga 1 lot saham indeks likuid (LQ45/IDX30) beserta penjelasan singkat soal lot dan siklus T+2. Untuk peminat saham, Opsi A (setelah izin legal) merangkum Morning Call resmi bertanggal dengan disclaimer OJK, dan menolak menampilkan daftar saham naik harian agar pemula tidak terjebak FOMO. Jika belum punya dana dingin, pengguna bisa memilih tunda pengingat 1 kali ke tanggal gajian atau mengetik STOP untuk berhenti seketika.

## 3.2 Pembagian Kerja dengan Aplikasi SIMinvest dan Uji Kebutuhan AI (BR3)

Agar biaya terkendali dan AI tidak dipakai untuk hal yang tidak perlu, aturan keamanan dikerjakan oleh kode pasti (deterministik). Model AI berbasis dokumen resmi hanya dipakai untuk menjawab pertanyaan bebas yang gagal dijawab menu statis SiMona.

| Bagian Aplikasi SIMinvest | Tugas SIMinvest Buddy di WhatsApp | Pembagian Kode Pasti vs AI dan Batas Aman |
|---|---|---|
| Modul e-KYC dan Dukcapil | Menjangkau 25% gagal data dan pendaftar macet (Profil 1: Nadia) | Kode pasti (100%): cek Kode Sesi #4829, perintah STOP, dan filter blokir NIK sebelum masuk AI. Unggah KTP tetap di aplikasi (POJK 8/2023). |
| SimGoal, SimCash, SimPlan, Morning Call | Memilah hambatan 41% akun aktif pasif (Profil 2: Raka) | Gabungan WhatsApp Flows dan aturan: tanpa pembayaran atau nomor RDN di chat, dan menolak memberi rekomendasi saham mandiri. |
| SimInvest Lab dan Help Center | Menjawab pertanyaan bebas yang gagal dijawab menu 10 FAQ (bukti tes 28 Des) | AI berbasis dokumen resmi (RAG): jawaban dikunci pada materi bertanggal. Nilai tambah AI diuji langsung melawan template statis pada Pilot A/B (BR3). |
| Layanan CS dan Hotline 150 555 | Menyaring kendala awal dan mengalihkan kasus rumit (Profil 3: Maya) | Bot berhenti otomatis, kirim ringkasan non-pribadi ke petugas CS, dan tampilkan tombol 1-Tap WA Voice Call CS gratis tanpa pulsa (E24). |

<!-- PAGE_BREAK -->

# 4. Target Persona & User Journey Blueprint

## 4.1 Kelompok Pengguna, Persona Utama, dan Prinsip Desain

Dari data funnel dan ulasan Play Store, pengguna dibagi menjadi tiga kelompok (rincian di Appendix B.4). Kelompok pertama adalah **Nadia** yang tertahan atau gagal saat KYC (prioritas MVP). Kelompok kedua adalah **Raka** yang akunnya sudah disetujui tetapi belum bertransaksi (prioritas MVP). Kelompok ketiga adalah **Maya**, investor aktif yang butuh bantuan setelah transaksi (tahap lanjutan).

**Persona fokus MVP (Raka, 23 tahun, pemula Gen Z).** Mahasiswa tingkat akhir atau pekerja baru yang memakai WhatsApp setiap hari. Tujuannya mencoba menyisihkan Rp10.000 sampai Rp100.000 di aplikasi resmi OJK. Kendalanya sederhana: takut uang hilang, bingung dengan istilah lot, bid/offer, dan T+2, tidak yakin cara transfer ke RDN, serta curiga pada pesan investasi di WhatsApp karena sering mendengar kasus penipuan (E14). Yang ia butuhkan adalah bukti kanal resmi, panduan top-up sesuai banknya, dan pilihan mulai dari Rp10.000 lewat SimGoal.

**Tiga prinsip desain UX yang dipegang:**
1. Pakai status sistem sebagai petunjuk awal, tetapi selalu biarkan pengguna mengonfirmasi sendiri kendalanya.
2. Jangan pernah menebak kemampuan finansial atau profil risiko pengguna hanya karena akunnya masih pasif.
3. Selalu sediakan tiga tombol kendali yang jelas: "Belum sekarang", "Lihat panduan", dan "Hubungi petugas".

## 4.2 Alur Perjalanan Pengguna di WhatsApp

| Tahap | Pemicu Sistem | Balasan SIMinvest Buddy di WhatsApp | Langkah Pengguna | Hasil Tercatat |
|---:|---|---|---|---|
| 1 | Klik iklan CTWA atau izin di aplikasi | Sapaan resmi SiMona, Kode Sesi #4829, info OJK dan modal Rp10.000 | Menyetujui izin kabar WA | session_matched |
| 2 | Status kyc_rejected (kode error) atau macet | Penjelasan alasan dengan bahasa biasa, tanya jawab kendala khusus, dan blokir NIK | Mengetuk tautan ke layar perbaikan di aplikasi | kyc_resubmitted lalu rdn_active |
| 3 | RDN aktif, transaksi masih 0 (H+1) | Kirim WhatsApp Flows 2 layar (hambatan, bank utama, nominal belajar) | Memilih kendala, bank, dan nominal | preferred_bank |
| 4 | Pilih Bingung RDN atau Takut Rugi | Panduan top-up bank (tanpa nomor RDN) dan perbandingan SimGoal Rp10.000 + info T+2 | Isi saldo RDN dan beli produk pertama di aplikasi | first_trade (pengingat berhenti) |
| 5 | Pilih Belum Ada Dana atau ketik STOP | Tunda pengingat 1 kali ke tanggal gajian atau hentikan pesan seketika | Pilih tanggal gajian atau ketik STOP | Nol pesan mengganggu (UU PDP) |
| 6 | Gagal perbaikan 2 kali atau rekening dormant | Bot berhenti, kirim ringkasan non-pribadi ke CS, munculkan tombol telepon WA CS | Menelepon CS gratis via WA atau Live Chat | Tiket selesai ditangani |

## 4.3 Aturan Pengalihan ke Petugas Manusia (3 Lapis)

Agar bot tidak memaksakan jawaban pada masalah rumit dan data nasabah tetap aman, penanganan dibagi menjadi tiga lapis:

1. **Lapis 1 (Bot SIMinvest Buddy di WhatsApp).** Menjawab FAQ dasar, menerjemahkan kode gagal KYC, menjawab kasus khusus yang aman (seperti NPWP mahasiswa), memberi panduan transfer bank, menjelaskan istilah lot/T+2/reksa dana, dan mengatur pengingat tanggal gajian.
2. **Lapis 2 (Aplikasi Resmi SIMinvest lewat tautan langsung).** Menangani semua langkah sensitif, yaitu unggah ulang KTP/swafoto, melihat dan menyalin nomor RDN lengkap, membuka halaman Stock Picks, dan menjalankan transaksi jual-beli dengan PIN.
3. **Lapis 3 (Petugas CS dan 1-Tap WA Voice Call gratis).** Jika perbaikan gagal 2 kali atau lebih, rekening bank berstatus dormant, antrean verifikasi lewat 3 hari bursa, ada tanda penipuan, atau pengguna meminta petugas manusia, bot langsung berhenti. Sistem mengirim ringkasan non-pribadi (Kode Sesi, tahap, kode error) ke petugas CS agar pengguna tidak perlu mengulang cerita, lalu menampilkan tombol telepon suara WhatsApp bebas pulsa (E24) sebagai ganti hotline berbayar (021) 150 555.

<!-- PAGE_BREAK -->

# 5. Technical Feasibility & Ecosystem Architecture

## 5.1 Kapabilitas Resmi Meta dan Arsitektur Dua Jalur

Dokumentasi resmi Meta (meta-business-agent/overview, [Fakta-V] E06 dan E07) mendukung konektor API/webhook serta pengalihan ke aplikasi, tetapi mengecualikan sektor Finance pada native Meta Business Agent dan membatasi satu agen AI per nomor WhatsApp. Mengikuti arahan panitia (E22, E23), sistem memisahkan dua jalur di atas satu mesin pengaman yang sama (diagram lengkap ada di Appendix D):

- **Jalur A (Demo Phase 3 Hackathon Day, 28 sampai 29 Januari 2027).** Aplikasi tiruan (dummy app) SIMinvest dan simulasi iklan CTWA dihubungkan ke API MBA serta nomor WhatsApp uji dari 1ENGAGE. Semua pesan melewati Middleware Guardrail (filter NIK, aturan OJK, RAG mini, SQLite tanpa PII) menuju webhook simulasi dan dasbor KPI.
- **Jalur B (Produksi Sekuritas di Indonesia).** Menggunakan WhatsApp Business Cloud API dan WhatsApp Flows yang diizinkan bagi institusi keuangan (E12), lalu dihubungkan ke orkestrator AI di infrastruktur PT Sinarmas Sekuritas sesudah audit konfigurasi nomor SiMona (0887 5050 700).

## 5.2 Pemetaan Komponen untuk Industri Sekuritas

| Komponen Sistem | Penerapan pada SIMinvest | Aturan Keamanan dan Kepatuhan |
|---|---|---|
| CRM dan Event Webhook | Sistem pendaftaran e-KYC, status RDN, dan tiket CS SIMinvest | Hanya mengirim sinyal status anonim (kyc_stalled, kyc_rejected + kode error, rdn_active, first_trade) memakai wa_hash, tanpa NIK atau foto KTP. |
| Referensi Produk Pemula | Data SimGoal, reksa dana pasar uang Rp10.000, indeks LQ45/IDX30 | Memakai kisaran harga referensi internal untuk Opsi C, tanpa melanggar lisensi distribusi data real-time bursa. |
| Penyetoran Dana | Bukan pembayaran di chat, melainkan tautan langsung top-up RDN | Aturan pasar modal mewajibkan dana disetor ke RDN atas nama nasabah sendiri. Tautan membawa penanda atribusi UTM. |
| Basis Pengetahuan (RAG) | Materi resmi SimInvest Lab, SOP KYC, dan Morning Call bertanggal | Jawaban AI dikunci pada dokumen resmi bertanggal untuk mencegah halusinasi dan salah kirim file seperti pada tes SiMona 28 Des. |
| State Database Minimal | SQLite (MVP) atau PostgreSQL (produksi): tabel journey, event, action | Menyimpan kunci unik dedupe_key (cegah pesan ganda), batas 1 pesan per jendela, dan aturan berhenti otomatis (ERD di Appendix D). |

## 5.3 Lima Gerbang Keamanan dan Kepatuhan Regulasi

Setiap sinyal dan pesan masuk melewati lima pemeriksaan berurutan sebelum balasan dikirim ke pengguna (diagram alur ada di Appendix D):

1. **Gerbang 1 (Izin dan Anti-Scam, UU PDP No. 27/2022 Pasal 9, 20 ayat 1 sampai 2a, 21, dan 40, E29).** Mengecek status izin aktif, menampilkan Kode Sesi #4829, membatasi maksimal 1 pesan proaktif per jendela pemicu, dan memproses perintah STOP di luar model AI agar berhenti seketika (jauh di bawah batas hukum 3x24 jam).
2. **Gerbang 2 (Filter DLP Zero-PII, WhatsApp Business Policy, [Fakta-V] E11).** Mendeteksi pola 16 digit NIK, nomor rekening/kartu, serta lampiran foto identitas sebelum menyentuh model AI (0 byte tersimpan di log) lalu mengarahkan pengguna lewat tautan langsung ke aplikasi.
3. **Gerbang 3 (Aturan Efek dan Anti-FOMO, UU PM 8/1995, POJK 5/2019 dan 22/2023, E17).** Menolak permintaan rekomendasi saham mandiri dan daftar saham naik harian, melarang penebakan profil risiko dari akun pasif, dan mewajibkan disclaimer OJK pada ringkasan Morning Call bertanggal.
4. **Gerbang 4 (Tata Kelola e-KYC dan Anti-Halusinasi, POJK No. 8/2023 Pasal 21 ayat 2 dan Pasal 22, E25).** Validasi KTP dan biometrik Dukcapil tetap 100% di sistem resmi SIMinvest. Jika skor kecocokan jawaban terhadap dokumen resmi rendah, AI berhenti menjawab dan mengalihkan ke panduan atau CS.
5. **Gerbang 5 (Eskalasi Manusia dan SLA).** Pada gagal perbaikan 2 kali atau lebih, rekening dormant, antrean di atas 3 hari bursa, atau permintaan langsung pengguna, bot berhenti dan mengirim tiket ringkasan non-pribadi plus tombol telepon suara WhatsApp CS gratis.

<!-- PAGE_BREAK -->

# 6. Go-To-Market (GTM) & Customer Journey

Strategi peluncuran memakai WhatsApp sebagai kanal utama konversi, sementara Instagram dan Facebook menjadi kanal pendukung untuk menjaring minat awal (E21). Peluncuran dibuat bertahap mulai dari titik kebocoran yang paling dekat dengan transaksi.

## 6.1 Pemetaan 6 Tahap Customer Engagement Loop

| Tahap Loop | Kanal | Aksi SIMinvest Buddy | Target Kebocoran / KPI Tahap |
|---|---|---|---|
| 1. Awareness | Iklan IG/FB (CTWA) dan tombol di aplikasi | Iklan edukasi modal Rp10.000 dan tombol "Bantu Daftar via WA" (membuka jendela gratis 72 jam jika dibalas kurang dari 24 jam, E13) | Menangkap pengguna berniat tinggi (Click-to-Chat Rate) |
| 2. Discovery | WhatsApp (SiMona) | Menjawab keraguan legalitas OJK dan beda saham vs reksa dana dari materi SimInvest Lab | Mengurangi bingung awal (Start-KYC Rate) |
| 3. Consideration | Aplikasi ke WhatsApp | Kode Sesi #4829 dan pemulihan pendaftar macet atau 25% gagal data lewat tautan langsung | Menekan gagal KYC (KYC Recovery Rate) |
| 4. Purchase | WhatsApp Flows ke Aplikasi | Memilah hambatan 41% akun pasif, memberi panduan bank, dan opsi belajar SimGoal Rp10.000 | Menekan akun pasif (Approved-to-1st-Tx Rate) |
| 5. Post-Purchase | WhatsApp dan WA Voice Call | Konfirmasi order, penjelasan singkat T+2, dan 1-Tap WA Voice Call CS jika ada kendala | Menjaga rasa aman transaksi pertama (Resolution Rate) |
| 6. Re-Engagement | WhatsApp (dengan izin) | Pengingat tanggal gajian 1 kali, rencana rutin SimPlan, cegah RDN dormant >90 hari, dan Morning Call (setelah izin legal) | Transaksi berulang dan tingkat berhenti (Opt-Out < 3%) |

## 6.2 Urutan 4 Kohort Adopsi dan Peta Jalan Implementasi

Peluncuran membagi pengguna ke dalam empat kelompok prioritas. **Kohort 1 (25% gagal KYC yang bisa diperbaiki)** dan **Kohort 2 (41% akun aktif belum transaksi)** dikerjakan duluan karena biaya iklannya sudah keluar. Baru setelah itu masuk ke **Kohort 3 (berhenti sebelum KYC lewat tombol "Bantu Daftar via WA")** dan **Kohort 4 (akuisisi baru lewat iklan CTWA)**. Semua pengiriman pesan memakai izin eksplisit, batas maksimal 1 pesan proaktif per jendela waktu (H+1, H+24, H+72 jam), berhenti otomatis begitu transaksi pertama selesai atau saat pengguna mengetik STOP, dan memakai penanda UTM per tahap agar hasil bisa dihitung terpisah dari konversi organik.

| Tahap dan Gelombang | Fokus Kohort dan Pekerjaan Pemasaran serta Teknis | Syarat Lanjut ke Tahap Berikutnya |
|---|---|---|
| Tahap 0: Phase 3 Hackathon (28 sampai 29 Jan 2027) | Hubungkan dummy app SIMinvest dan 5 gerbang pengaman (DLP, OJK, RAG mini, SQLite non-PII) ke API MBA dan WA uji 1ENGAGE beserta dasbor metrik. | Demo 4 skenario (Nadia, Raka, blokir NIK, Voice Call CS) berjalan lancar dengan 0 kebocoran PII. |
| Fase 1: Fondasi dan Audit Kepatuhan (Bulan 1) | Siapkan Jalur B (Cloud API dan Flows) di infrastruktur SIMinvest, cek konfigurasi nomor SiMona (E07), rapikan materi SimInvest Lab, dan daftarkan template Utility. | 0 kebocoran PII dan 0 rekomendasi saham dari 50 skenario uji pancingan, ditambah persetujuan tertulis tim Legal. |
| Fase 2: Gelombang 1, Pilot Pemulihan dan Aktivasi (Bulan 2 sampai 3) | Jalankan Pilot A/B Test 30 hari pada Kohort 1 dan 2 (10% sampai 20% kohort baru berizin, dibagi 50:50 kontrol vs AI) dengan dedupe_key dan aturan berhenti otomatis. | Waktu respon di bawah 3 detik, ketersediaan minimal 99,5%, PII = 0, tingkat blokir di bawah 3%, dan kenaikan konversi menutup biaya variabel. |
| Fase 3: Gelombang 2 dan 3, Skala Penuh (Bulan 4 ke atas) | Buka Kohort 3 (tombol pra-KYC), Kohort 4 (iklan CTWA), Profil 3 (Maya), migrasi ke PostgreSQL, integrasi penuh WA Voice Call CS, dan laporan mingguan tim Growth/CS. | Volume instalasi bulanan melewati titik impas biaya tetap (Bab 7.2) dan selisih pencatatan atribusi di bawah 2%. |

<!-- PAGE_BREAK -->

# 7. Business Impact (KPIs)

## 7.1 Audit Penyebut, Batas Atas Hitung, dan Rumus CAC

Agar tidak salah mengklaim penurunan biaya akuisisi, perhitungan memakai penyebut pasti dari kohort **100 instalasi iklan (Rp500.000)** pada P01 h.15 ([Brief], E10, tersinkronisasi dengan file Excel reports/siminvest_cac_sensitivity_model.xlsx):

- **Jumlah pengguna sasaran adalah 5,75 orang**, terdiri dari 2,00 orang macet KYC, 1,75 orang gagal data yang bisa diperbaiki (25% x 7), dan 2,00 orang disetujui namun pasif (63,9% dari 9 pendaftar KYC).
- **Batas atas hitung teoritis (Δ_max)** jika rasio lolos lanjutan mengikuti baseline (5/7 disetujui dan 3/5 transaksi) adalah 2 x (5/7) x (3/5) + 1,75 x (3/5) + 2 = **3,9071 tambahan transaksi** (CAC iklan paling rendah Rp72.389).
- **Rumus CAC efektif:** `CAC' = (Rp500.000 + C_int) / (3 + Δ)`. Solusi ini layak secara biaya akuisisi bila biaya per tambahan transactor lebih murah dari CAC sekarang, yaitu `C_int / Δ < Rp166.667`.

## 7.2 Sensitivitas Kohort 100 Instalasi dan Titik Impas Biaya Tetap

| Skenario Tambahan Transaksi (Δ / 100 install) | Total Tx | CAC Iklan Saja | CAC Lengkap (+ WA & LLM) | Turun CAC Iklan | Batas Maks C_int / 100 |
|---|---:|---:|---:|---:|---:|
| Tanpa efek / BR3 (0,00) | 3,00 | Rp166.667 | Rp170.390 | 0,0% | Rp0 |
| Konservatif (+0,50) | 3,50 | Rp142.857 | Rp146.049 | -14,3% | Rp83.333 |
| Moderat (+1,00) | 4,00 | Rp125.000 | Rp127.792 | -25,0% | Rp166.667 |
| Optimis (+1,50, 38% plafon) | 4,50 | Rp111.111 | Rp113.593 | -33,3% | Rp250.000 |
| Batas Atas Teoritis (+3,91) | 6,91 | Rp72.389 | Rp74.006 | -56,6% | Rp651.190 |

*Catatan simulasi: Semua baris di atas adalah uji sensitivitas [Simulasi], bukan ramalan hasil. Asumsi konservatif Excel (CTWA = 0%, tarif indikatif +62 [Eksternal-Snippet] E13 untuk dicek ulang di halaman Meta Pricing sebelum ekspor PDF): tiap orang sasaran memakai 2 pesan Utility (2 x Rp395,88) + 1 Marketing (Rp650,83) + LLM (Rp500) = Rp1.943, atau Rp11.170 per 100 instalasi. Biaya pesan WA murni tanpa LLM berkisar Rp4.553 sampai Rp14.969 (dan Rp0 pada jendela CTWA 72 jam).*

**Titik impas biaya tetap bulanan (C_fixed).** Karena biaya pesan WA sangat kecil (0,9% sampai 3,0% dari belanja iklan), faktor penentu impas sebenarnya adalah biaya tetap bulanan. Dengan ilustrasi **C_fixed Rp30.000.000 per bulan** ([Simulasi - Input Brand]: BSP dan cloud Rp15 juta, amortisasi integrasi dan legal 12 bulan Rp10 juta, tambahan eskalasi CS Rp5 juta), titik impas volume instalasi bulanan adalah sebagai berikut (matriks surplus/defisit bulanan ada di Appendix D):

| Skenario (Δ / 100 install) | Nilai Akuisisi / 100 | Biaya Var. / 100 | Kontribusi Bersih / 100 | Minimal Instalasi / Bulan (Impas) |
|---|---:|---:|---:|---:|
| Konservatif (+0,50) | Rp83.333 | Rp11.170 | Rp72.163 | 41.572 instalasi/bulan |
| Moderat (+1,00) | Rp166.667 | Rp11.170 | Rp155.497 | 19.293 instalasi/bulan |
| Optimis (+1,50) | Rp250.000 | Rp11.170 | Rp238.830 | 12.561 instalasi/bulan |

**Batas klaim yang jujur.** Proposal ini tidak mengklaim laba bersih atau ROI tunai sebelum PT Sinarmas Sekuritas mengonfirmasi tiga angka internal: (1) komisi bersih per investor aktif 90 hari, (2) porsi pengguna yang sebenarnya tetap bertransaksi tanpa chat WA (kanibalisasi), dan (3) volume instalasi bulanan aktual.

<!-- PAGE_BREAK -->

## 7.3 Kamus KPI, Desain Pilot A/B Test 30 Hari, dan Matriks Risiko

Perbandingan sebelum dan sesudah secara mentah mudah bias oleh naik turunnya pasar saham. Karena itu, evaluasi dilakukan lewat **Pilot A/B Test acak selama 30 hari** pada 10% sampai 20% pendaftar baru yang memberi izin (diacak 50:50 memakai hash journey_id). Kelompok kontrol mendapat notifikasi eksisting ditambah template WA Utility statis biasa, sedangkan kelompok uji mendapat alur penuh SIMinvest Buddy. Cara ini menguji langsung hipotesis H1 sampai H4 dan aturan BR3 (Appendix B.4).

| Kategori | Ukuran KPI / Batas Henti | Rumus / Penyebut Unik | Jendela | Syarat Sukses / Stop-Loss |
|---|---|---|---|---|
| Utama 1 | Bad-Data KYC Recovery Rate | Resubmit disetujui dibagi total kyc_rejected (fixable) | 14 hari | Kelompok uji > kontrol (menutup biaya variabel) |
| Utama 2 | First-Trade Activation Rate | Akun transaksi ke-1 dibagi total akun rdn_active baru | 30 hari | Kelompok uji > kontrol secara signifikan |
| Pendukung | Effective CAC dan Time to 1st Tx | (Rp500rb + C_int) / (3 + Δ) dan rata-rata hari | 30 hari | C_int / Δ < Rp166.667 |
| Batas Henti 1 dan 2 | Kebocoran PII dan Saran Saham OJK | Jumlah NIK/KTP tersimpan dan audit 50 chat/minggu | Real-time / Mgg | Wajib 0 (jika > 0, hentikan/rollback langsung) |
| Batas Henti 3 | Opt-Out (STOP) / Block Rate | Blokir atau lapor spam dibagi pengguna unik dijangkau | 30 hari | Hentikan jika >= 3% atau skor kualitas nomor turun |

**Matriks Risiko Gabungan dan Mitigasi:**

| Jenis Risiko | Masalah Utama dan Tanda Peringatan | Penanganan yang Dipasang |
|---|---|---|
| Teknis | Pembatasan Finance di native MBA, webhook ganda, atau selisih atribusi > 5% | Arsitektur dua jalur (Cloud API + Flows), dedupe_key unik, penanda UTM per tahap, dan circuit breaker < 5 detik. |
| Adopsi | Kelelahan pesan, curiga penipuan, atau antrean CS menumpuk di jam sibuk | Kode Sesi #4829, batas 1 pesan per jendela, tunda gajian 1 kali, STOP instan, dan ringkasan tiket + WA Voice Call. |
| Regulasi | Salah kirim formulir KTP (seperti tes SiMona 28 Des) atau pancingan saham FOMO | Filter DLP pra-AI (0 byte PII), RAG terkunci pada materi bertanggal, Anti-FOMO, dan audit acak 50 chat/minggu. |
| Bisnis | Mayoritas 41% pasif hanya pemburu promo, kanibalisasi, AI = statis (BR3), atau volume < impas | Ukur retensi transaksi ke-2 (H+60/90), hitung selisih bersih (Uji - Kontrol), pangkas ke template statis jika AI tidak unggul, dan mulai dari pilot hemat biaya. |

## 7.4 Kesimpulan dan Tiga Langkah Lanjut

SIMinvest tidak perlu membangun fitur investasi baru untuk menekan CAC dari Rp166.667. Asetnya sudah ada di dalam aplikasi (modal Rp10.000, SimGoal, SimInvest Lab, Morning Call) dan di luar aplikasi (WhatsApp resmi SiMona 0887 5050 700). Tugas SIMinvest Buddy adalah menyambungkan keduanya secara aman bagi 5,75 pendaftar berniat tinggi per 100 instalasi, dengan biaya pesan WA yang hanya Rp4.553 sampai Rp14.969 dibandingkan potensi penurunan CAC Rp23.810 sampai Rp55.556 per transactor ([Simulasi]).

**Tiga langkah konkret yang kami ajukan ke manajemen SIMinvest:**
1. **Validasi data internal dan persetujuan Legal (Minggu 1 sampai 2).** Mengonfirmasi volume instalasi bulanan aktual, daftar kode penolakan KYC terbanyak, status agen AI pada nomor SiMona (E07), serta izin tim Legal atas template pesan, ringkasan Morning Call, dan jalur Cloud API + Flows.
2. **Demo MVP pada Phase 3 Hackathon Day (28 sampai 29 Januari 2027).** Menghubungkan dummy app SIMinvest, webhook simulasi, 5 gerbang keamanan, WhatsApp Flows Rp10.000, dan dasbor KPI ke API MBA/WA dari 1ENGAGE (E23).
3. **Peluncuran Pilot A/B Test 30 hari (pasca-hackathon).** Menguji pada 10% sampai 20% kohort baru yang memberi izin dengan pemantauan harian tiga batas henti keamanan sebelum diputuskan naik ke skala penuh.

<!-- PAGE_BREAK -->

# 8. Appendix (Di Luar Batas 8 sampai 10 Halaman Isi)

## Appendix A. Daftar Pustaka dan Status Sumber

| ID | Sumber / Referensi | Status | Poin yang Diverifikasi |
|---|---|---|---|
| P01 | Panitia 1ENGAGE x Meta, Kick-Off Deck Martech Hackathon 2026 (25 hlm., h.3 sampai 25) | [Brief] | Funnel SIMinvest 100 ke 3, CAC Rp166.667, struktur 8 bagian (h.24), dan rubrik (h.25). |
| E06-E07 | Meta for Developers, Meta Business Agent Overview (developers.facebook.com/documentation/meta-business-agent/overview) | [Fakta-V] | Pengecualian vertikal Finance dan batas 1 agen AI per nomor WA (akses 15 Des 2026). |
| E11 | WhatsApp for Business, Business Policy (whatsappbusiness.com/policy/) | [Fakta-V] | Larangan berbagi nomor kartu, rekening, dan ID pribadi (KTP/NPWP) di chat WA (25 Des 2026). |
| E12 | Meta for Developers, WhatsApp Flows (developers.facebook.com/documentation/business-messaging/whatsapp/flows) | [Fakta-V URL] | Jalur formulir interaktif multi-layar pada Cloud API Finance. |
| E13 | Meta for Developers, WhatsApp Business Platform Pricing (developers.facebook.com/documentation/business-messaging/whatsapp/pricing/) | [Eksternal-Snippet] | Tarif indikatif +62: Utility/Auth Rp356,65 (Rp395,88 incl. PPN), Marketing Rp586,33 (Rp650,83 incl. PPN), CTWA 72 jam gratis (cek visual rate card sebelum submit). |
| E14-E15 | PT Sinarmas Sekuritas (siminvest.id) dan peringatan resmi grup WA palsu | [Fakta-V] | Modal Rp10.000, SimGoal, SimCash, SimPlan, Morning Call, SimInvest Lab, SiMona 0887 5050 700, hotline (021) 150 555 (25 Des 2026). |
| E16 | KSEI (Statistik Pasar Modal 2025 sampai 2026), OJK-BPS (SNLIK 2024 dan 2025), APJII (Penetrasi Internet 2025 sampai 2026) | [Eksternal-Snippet] | KSEI: 20,34 jt SID (2025) ke 35,78 jt SID (Des 2026), 52% sampai 55,25% usia <=30 th; SNLIK 2025: 66,46% vs 80,51% (2024: 65,43% vs 75,02%); APJII 2026: 235,26 jt (81,72%). |
| E17 | UU Pasar Modal No. 8/1995 (jo. UU P2SK), POJK No. 5/POJK.04/2019, POJK No. 22 Tahun 2023 | [Eksternal-Snippet] | Larangan saran jual-beli efek tanpa izin, larangan janji untung pasti, dan transparansi risiko digital. |
| E25 | POJK No. 8 Tahun 2023 (APU-PPT dan PPPSPM di SJK), Pasal 21 ayat (2) dan Pasal 22 | [Eksternal-Snippet] | Tiga mekanisme e-KYC terhubung Dukcapil; pihak ketiga wajib PKS tertulis berizin OJK dan kepemilikan data penuh oleh PJK. |
| E26 | WhatsApp Business, Bank Mandiri Customer Story (whatsappbusiness.com) | [Eksternal-Snippet] | 37% total konversi, +56% respon notifikasi verifikasi, +42% pendapatan bunga bersih (benchmark perbankan RI). |
| E29 | UU No. 27 Tahun 2022 (UU PDP), Pasal 9, 20 ayat (1) sampai (2a), 21, dan 40 | [Eksternal-Snippet] | Wajib persetujuan eksplisit (Ps. 20), transparansi (Ps. 21), hak tarik persetujuan (Ps. 9), dan batas henti maks. 3x24 jam (Ps. 40). |
| E19-E24, E28 | Klarifikasi resmi panitia (grup Admission 16 sampai 25 Des 2026) dan Catch Up Meeting Tim DC4C (17 Des 2026) | [Brief] | Sekitar 70 tim/use case, kuota 4 tim/use case, format makalah, Dual-Path MBA, dan WA Voice Call CS. |

## Appendix B. Dokumentasi Riset Lapangan Tim DC4C (0 PII) dan Profil UX

### B.1 Uji Langsung WhatsApp Resmi SiMona (+628875050700, 28 Des 2026, 14.09 sampai 14.10 WIB)
1. **Sapaan awal (14.09 WIB).** Bot membalas menu statis berisi 10 pertanyaan yang paling sering ditanyakan ke SiMona (tombol "Pilih salah satu") dengan batas tutup otomatis 3 menit.
2. **Pertanyaan bebas gagal KYC (14.09 WIB, "kenapa verifikasi KTP saya gagal terus yaa").** Bot tidak memahami pertanyaan dan mengulang menu pembuka yang sama persis pada 14.10 WIB, tanpa alasan penolakan maupun tautan perbaikan.
3. **Pertanyaan keaslian kanal (14.10 WIB, "Apakah nomor ini resmi dari SIMInvest").** Bot keliru membalas dengan file Form_Perubahan_Data_Individu.pdf beserta instruksi mengisi Nama, Kode Nasabah, Alamat KTP, dan No. KTP dengan tinta hitam (3 tangkapan layar tersensor 0 PII terlampir).

### B.2 Koding 50 Ulasan Bintang 1 sampai 3 Google Play Store SIMinvest (9 Mei sampai 24 Des 2026, Rating Umum 4,62 dari 21.080 Ulasan)

| Kode dan Kategori Keluhan | Jumlah (n) | Proporsi | Contoh Temuan Nyata (Anonim, Tanpa Username) |
|---|---:|---:|---|
| K1 (e-KYC dan Verifikasi Identitas) | 9 | 18% | "Gagal foto KTP dengan muka saya sekarang", "selalu gagal di VerMuk", "menunggu verifikasi hingga 37 hari belum selesai". |
| K2 (RDN, Top-Up, Penarikan, dan Rekening) | 11 | 22% | "Top-up RDN lama (15 menit sampai 1 jam)", "ganti rekening penarikan harus kirim surat/materai". |
| K3 (Akses, Login, PIN, dan Performa App) | 11 | 22% | "Tiba-tiba tidak bisa login, PIN/password salah", "sering maintenance, portofolio terlihat kosong bikin khawatir". |
| K4 (Transaksi dan Fitur Investasi) | 6 | 12% | "Belum bisa pesan e-IPO di aplikasi", "tidak ada fitur realized gain/loss atau persentase keuntungan". |
| K5 (CS, Keamanan, dan Lainnya) | 13 | 26% | "Klik hapus akun langsung terhapus tanpa verifikasi tambahan", "reward undang teman tidak masuk", permintaan dark mode. |
| Total | 50 | 100% | 40% keluhan (K1+K2) ada pada e-KYC dan RDN. Catatan bias: hanya mewakili pengguna yang mengeluh, bukan seluruh nasabah. |

### B.3 Keterbatasan Riset dan Validasi Lanjutan
Bukti primer pada fase ini terdiri atas koding 50 ulasan bintang 1 sampai 3 terbaru dan uji langsung WA SiMona (0887 5050 700). Wawancara langsung pengguna (R01 sampai R05) dan pengujian skala lebih luas dijadwalkan pada Pilot A/B Test 30 hari untuk memverifikasi hipotesis H1 sampai H4.

### B.4 Pemetaan 3 Profil Pengguna dan Hipotesis Uji (H1 sampai H4)

| Profil Pengguna | Latar Belakang dan Tujuan | Hambatan Utama | Fokus Penanganan | Prioritas |
|---|---|---|---|---|
| Profil 1: Nadia (Tertahan / Gagal KYC) | Pemula pertama kali membuka akun, ingin verifikasi cepat selesai. | Alasan penolakan tidak jelas, bingung cara perbaikan, ragu kanal luar app. | Penjelasan kode error dan tautan langsung ke layar perbaikan. | MVP |
| Profil 2: Raka (Approved Belum Transaksi) | Akun baru aktif, ingin mulai belajar aman Rp10.000 sampai Rp100.000. | Bingung top-up RDN, takut rugi, bingung produk, belum siap dana. | WhatsApp Flows 3 cabang kendala, panduan bank, SimGoal Rp10.000. | MVP |
| Profil 3: Maya (Butuh Bantuan Lanjutan) | Investor yang sudah pernah transaksi dan memantau portofolio. | Status transaksi/T+2 belum jelas, kendala teknis, info fitur lanjutan. | Bantuan pasca-transaksi dan pengalihan cepat ke CS (Voice Call). | Lanjutan |

**Hipotesis yang diuji pada Pilot A/B Test 30 Hari:**
- **H1:** Panduan perbaikan KYC dengan alasan spesifik lebih mudah diikuti dibandingkan notifikasi penolakan umum.
- **H2:** Pemilahan kendala pada akun disetujui memberi bantuan lebih tepat guna dibandingkan pengingat transaksi seragam.
- **H3:** Identitas resmi SiMona (0887 5050 700), Kode Sesi #4829, larangan PII, dan kemudahan telepon CS meningkatkan rasa aman.
- **H4:** Template statis bisa jadi cukup untuk kendala tunggal sederhana, sehingga nilai tambah AI harus terbukti pada kasus khusus bercabang.

<!-- PAGE_BREAK -->

## Appendix C. Simulasi 4 Skenario Percakapan WA dan Checklist UX

*Semua contoh berikut memakai data fiktif tanpa PII asli. Rincian dialog lengkap ada di reports/02-PAKET2-BLUEPRINT-SOLUSI-SKRIP-DAN-DAMPAK.md.*

1. **Skenario 1 (Kode Sesi #4829, Perbaikan KYC, Kasus Khusus, dan Blokir NIK).** Pesan template mencocokkan Kode Sesi #4829 dan memberi peringatan anti-penipuan. Pengguna bertanya soal nama rekening disingkat dan status mahasiswa tanpa NPWP. Bot menjawab bahwa NPWP opsional bagi mahasiswa, menyarankan cek ejaan nama lengkap di mobile banking, dan memberi tips foto KTP di atas kertas putih. Saat pengguna mengetik 16 digit NIK, filter DLP langsung memblokir dan tidak menyimpannya (0 byte), lalu memberi tombol "Buka Layar Perbaikan SIMinvest" (estimasi antrean KSEI 1 sampai 3 hari bursa).
2. **Skenario 2 (Aktivasi Transaksi Pertama Rp10.000 via WhatsApp Flows).** Layar 1 menanyakan hambatan utama (bingung top-up, takut rugi, atau belum ada dana) dan bank yang dipakai (BCA, Mandiri, BRI, BNI, Sinarmas, BSI). Layar 2 menanyakan nominal belajar (Rp10.000, Rp50.000, atau Rp100.000). Pada cabang Takut Rugi + BCA + Rp50.000, bot mengirim langkah transfer m-BCA (tanpa nomor RDN di chat) dan Opsi C (SimGoal mulai Rp10.000 melawan 1 lot LQ45/IDX30). Saat pengguna meminta saham yang naik tinggi hari ini, bot menolak sopan sesuai POJK 5/2019 dan 22/2023, lalu menawarkan Opsi A berupa ringkasan Morning Call resmi bertanggal dengan disclaimer OJK.
3. **Skenario 3 (Tunda Pengingat Tanggal Gajian dan Perintah STOP).** Pada pilihan belum ada dana dingin, pengguna memilih tanggal gajian sendiri agar diingatkan satu kali saja. Jika pengguna mengetik STOP, izin komunikasi dicabut seketika sesuai UU PDP.
4. **Skenario 4 (Pengalihan ke Petugas dan 1-Tap WA Voice Call CS Gratis).** Jika perbaikan gagal 2 kali atau rekening berstatus dormant, bot berhenti, mengirim ringkasan tiket non-pribadi ke petugas CS SiMona, dan menampilkan tombol "Telepon WA CS Gratis Tanpa Pulsa" serta "Live Chat Agen" sesuai jam kerja bursa.

**Checklist evaluasi UX prototipe:** (1) alasan dan langkah bebas jargon; (2) cara cek keaslian kanal lewat Kode Sesi #4829 mudah dipahami; (3) tombol kendali (Belum sekarang, tunda gajian, STOP, hubungi CS) terlihat jelas; (4) input NIK dan foto identitas selalu diblokir di chat; (5) tidak ada ajakan beli saham sepihak.

## Appendix D. Diagram Arsitektur, ERD State DB Zero-PII, dan Model Excel

### D.1 Diagram Arsitektur Dual-Path, 5 Gerbang Keamanan, ERD Zero-PII, dan Mockup WhatsApp Flows
*Keempat diagram visual (Arsitektur Dual-Path, Alur 5 Gerbang Keamanan, ERD State Database Zero-PII, dan Mockup WhatsApp Flows 2 Layar) terlampir pada bagian ini.*

| Entitas DB Minimal | Kolom Kunci dan Tipe | Batas Sistem dan Aturan Zero-PII |
|---|---|---|
| journey (Master Sesi) | journey_id (PK, UUID), wa_hash (UQ, SHA-256), session_code_hash, entry_source, stage, last_error_code, preferred_bank, kyc_declared_risk_tier, ab_arm, opt_in_status, nudge_count_window, payday_date, fail_count, updated_at | entry_source (INAPP_OPTIN, CTA_BANTU_DAFTAR, CTWA_ADS), nudge_count_window <= 1, ab_arm (control atau ai_buddy). Dilarang menyimpan nama KTP, NIK, NPWP, nomor RDN utuh, foto KTP, atau PIN. |
| event (1 : N) | event_id (PK), journey_id (FK), kind, dedupe_key (UQ), at (ISO-8601) | Kunci unik dedupe_key menjamin idempotency dan mencegah pengiriman webhook ganda. |
| action (1 : N) | action_id (PK), journey_id (FK), type, utm_stage_tag, status, external_ref, created_at | Mencatat klik tautan langsung beserta penanda UTM untuk tim Growth dan nomor tiket CS non-pribadi (handoff_voice). |

### D.2 Ringkasan Model Keuangan Excel (reports/siminvest_cac_sensitivity_model.xlsx)
- **Asumsi Inputs_Assumptions (CTWA = 0% konservatif):** 2 pesan Utility (2 x Rp395,88) + 1 Marketing (Rp650,83) = Rp1.443, ditambah LLM Rp500 menjadi Rp1.943 per orang sasaran (Rp11.170 per 100 instalasi). Biaya tetap C_fixed = Rp30.000.000 per bulan (BSP/cloud Rp15 juta, amortisasi integrasi/legal Rp10 juta, CS Rp5 juta).
- **Matriks Surplus dan Defisit Nilai Akuisisi Bersih Bulanan (Monthly_Scale_Pilot, [Simulasi]):**

| Volume Instalasi / Bln | Sasaran / Bln | Total Biaya (Var. + C_fixed) | Net Value (Δ = +0,50) | Net Value (Δ = +1,00) | Net Value (Δ = +1,50) |
|---:|---:|---:|---:|---:|---:|
| 10.000 | 575 | Rp31.116.989 | -Rp22.783.656 | -Rp14.450.322 | -Rp6.116.989 |
| 25.000 | 1.438 | Rp32.792.472 | -Rp11.959.139 | +Rp8.874.195 | +Rp29.707.528 |
| 50.000 | 2.875 | Rp35.584.944 | +Rp6.081.722 | +Rp47.748.389 | +Rp89.415.056 |
| 100.000 | 5.750 | Rp41.169.888 | +Rp42.163.445 | +Rp125.496.778 | +Rp208.830.112 |
| 250.000 | 14.375 | Rp57.924.721 | +Rp150.408.612 | +Rp358.741.945 | +Rp567.075.279 |
