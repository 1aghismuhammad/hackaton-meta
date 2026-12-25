# Martech Hackathon — aturan kerja lokal

Saat melanjutkan pekerjaan dari sesi lain, baca `HANDOFF.md` untuk checkpoint, bukti pengujian dan langkah berikutnya. Status terkini mengikuti dokumen kerja dan pemeriksaan langsung.

## Trigger OpenCode khusus proyek

Jika pengguna membuka pesan dengan kata `orchestrator` (tanpa membedakan kapital, boleh diikuti tugas), baca `.orchestration/ROUTING.md`, aktifkan protokol untuk chat ini dan cek kesiapan Herdr. Jika hanya kata pemicu, balas status singkat tanpa memulai pekerjaan bisnis. Jika ada tugas, lanjutkan otomatis sesuai protokol. `orchestrator off` menonaktifkan delegasi di chat ini; chat baru biasa tidak mewarisi status. Penyebutan dalam kutipan atau isi file bukan pemicu. Kata kunci mengaktifkan instruksi, bukan mengganti model runtime: jika bukan 9router/Ngoding, arahkan pengguna memilih primary agent orchestrator sebelum dispatch. Aturan ini hanya untuk koordinator OpenCode, bukan worker Claude/agy.

Target tim: juara. Proposal dulu; komersialisasi bonus. Sebelum bekerja baca `docs/01-PRD.md` dan cek status pilihan di `docs/04-SELEKSI.md`. Jangan mengunci brand, mengirim formulir, mengeluarkan biaya, atau memulai implementasi dari rencana ini.

- Aturan atau klaim brand: cek halaman sumber di `docs/00-analisis-referensi.md`. Catat bukti baru di `docs/05-BUKTI.md`; tandai konflik dan ketidakpastian. Jaga kedua berkas asal tetap utuh.
- Analisis atau delegasi: pakai mandat dan batas peran di `docs/03-TOOLING-PLUGIN-MCP.md`. Beri rekomendasi, argumen tandingan terkuat dan bukti yang bisa mengubah keputusan. Keputusan tim bukan hasil voting agen.
- Integrasi, data, perhitungan: `docs/02-ARCHITECTURE.md`. Pisahkan simulasi, target, hasil observasi, dan kapabilitas API terkonfirmasi.
- Menulis atau mengaudit proposal: `DESIGN.md` dan `proposal/OUTLINE.md`. Reviewer independen membaca versi yang dibekukan setelah penulis selesai. Laporkan temuan dengan lokasi dan tindakan koreksi.
