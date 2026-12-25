# PRD fase eliminasi — proposal bisnis

v0.1 • 15 Des 2026 • pemilik: tim 5 orang satu jurusan, ketua Dihfansa, kontribusi setara • draft kerja • acuan P01 + keputusan tim ronde 1.

## Tujuan dan pembaca

Target akhir juara; hasil terdekat lolos Top 24. Produk fase ini adalah proposal yang memungkinkan juri menilai, brand menguji manfaat, dan tim menjelaskan kenapa pelanggan akan menggunakan MBA di WhatsApp dibanding alternatif sekarang. Komersialisasi bonus. Bukan PRD aplikasi final.

Pertanyaan: di titik mana pelanggan berhenti, apa kerugian brand, dan tindakan apa yang lebih efektif daripada pengingat biasa?

## Kebutuhan dan syarat selesai

| ID | Prioritas | Hasil | Kriteria penerimaan |
|---|---|---|---|
|FR1|P0|Keputusan use case|1. Bandingkan enam kandidat. 2. Tunjukkan risiko dan bukti pembalik untuk dua teratas. 3. Catat keputusan dan assignment terpisah.|
|FR2|P0|Riset level 5|1. Telaah pasar, kompetitor, literatur dan aturan. 2. Cari responden relevan dengan persetujuan. 3. Dokumentasikan metode, keterbatasan dan temuan yang bertentangan. Jika akses gagal, tandai celah dan pakai bukti sekunder, bukan wawancara buatan.|
|FR3|P0|Solusi|1. Pilih satu segmen dan hambatan utama. 2. Bandingkan dengan proses sekarang dan otomasi sederhana. 3. Gambar pemicu, tindakan MBA, hasil terverifikasi dan eskalasi manusia.|
|FR4|P0|Dampak|1. Definisikan KPI, denominator, periode, biaya dan risiko. 2. Hitung skenario rendah/dasar/tinggi dan titik impas. 3. Rancang pilot pembanding serta kondisi penghentian.|
|FR5|P0|Proposal|1. Semua bagian dan kriteria terpetakan. 2. Setiap klaim penting terlacak atau ditandai asumsi. 3. Review terpisah, koreksi, cek ekspor dan persetujuan tim.|
|FR6|P1|Validasi ringan|1. Uji urutan chat statis dengan tugas konkret. 2. Catat salah paham dan revisi. Tidak menggeser FR1–5.|
|FR7|P2|Prototype fungsional|Setelah proposal aman dan ada keputusan lanjut: PRD produk, adapter simulasi, uji alur, lalu API resmi saat tersedia. Tidak ada coding sekarang.|

## Transisi dan jadwal WIB

| Dari → ke | Pemicu / bukti | Waktu |
|---|---|---|
|Terbuka → pilihan dikirim|Tim setuju dan ada tanda terima form FR1|16 Des 2026 target internal 21.00; batas resmi 23.59|
|Pilihan → assignment|Cek pengumuman, ubah fokus jika berbeda|17 Des 12.00|
|Assignment → tesis|FR2, hambatan dan bukti pembalik terdokumentasi|17–20 Des, internal|
|Tesis → draft|FR3–4 dan naskah lengkap, FR6 bila memungkinkan|21–26 Des, internal|
|Draft → siap|FR5; bila ada blocker kembali ke draft|27–30 Des, internal|
|Siap → terkirim|Tim memeriksa file dan menyimpan tanda terima|31 Des 2026 batas resmi 23.59|
|Terkirim → evaluasi|Pengumuman Top 24|10 Jan 2027|

## Aturan mutu dan uji kegagalan

- BR1: kode bukti dan status klaim mengikuti 05-BUKTI. Klaim sebab-akibat tanpa pembanding → turunkan menjadi hipotesis.
- BR2: data pribadi tidak masuk workspace. Jika pengguna menolak follow-up, hentikan alur. Jika API belum jelas, tampilkan dependensi dan jalur cadangan, bukan janji.
- BR3: bila dampak hilang setelah biaya dimasukkan, revisi segmen atau solusi. Bila pengingat biasa sama baiknya, jangan menambah AI tanpa alasan.
- BR4: PDF tidak terbaca, salah nama, data tanpa asal atau skor rubrik tanpa lokasi → belum siap. Satu editor menggabungkan revisi; semua anggota memeriksa versi final.

Terbuka: akses responden dan materi mentoring terbaru. **Terjawab dari obrolan tim DC4C (17–23 Des 2026):** identitas resmi tim **`DC4C`** / kode **`SMH26-GZNX47`** / **`Universitas Negeri Semarang`** → nama file final **`SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest.pdf`**; aturan AI (Catch Up Meeting 17 Des): boleh dibantu AI untuk penulisan asal strategi tidak kosong dan seluruh tim menguasai proposal; kuota lolos Top 24 = **4 tim per use case** (`E28`). Ronde 2: strategi B+D+E (diferensiasi, dampak bisnis, riset), akses responden sebagai faktor seleksi, dan dokumen lokal sebagai acuan bersama. Rencana operasional: `06-RENCANA-PROPOSAL.md`.
