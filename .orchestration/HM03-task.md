# HM03 — Riset komparatif kandidat pra-diskusi

## Peran
Riset publik dan sintesis komparatif untuk bahan diskusi tim. Bukan keputusan final dan bukan prediksi skor juri.

## Pertanyaan
Dari enam use case dalam `docs/04-SELEKSI.md` (ESTABIZ, MyRepublic, GWS Wellness, Sekuritas, Multifinance, SIMinvest), kandidat mana yang paling layak dibawa sebagai ide awal diskusi berdasarkan bukti publik yang tersedia, diferensiasi MBA, peluang dampak terukur, kelayakan/pembatas platform, dan falsifiability?

## Sumber input wajib
- `docs/00-analisis-referensi.md`, `docs/01-PRD.md`, `docs/02-ARCHITECTURE.md`, `docs/04-SELEKSI.md`, `docs/05-BUKTI.md`, `docs/06-RENCANA-PROPOSAL.md`, `proposal/OUTLINE.md`, `DESIGN.md`.
- P01 (PDF di root) dan W01 (DOCX di root) hanya bila dapat dibaca; P01 adalah sumber utama. Jangan mengubah kedua berkas sumber.

## Cakupan riset
1. Buat perbandingan keenam kandidat dengan skala eksplisit dan alasan, jangan mengarang data internal/ukuran pasar atau menyamakan target brief dengan hasil aktual.
2. Prioritaskan sumber primer resmi (Meta/WhatsApp, OJK, regulator terkait, perusahaan dan sumber statistik resmi); artikel sekunder hanya pelengkap. Setiap klaim eksternal harus punya URL, judul, tanggal akses dan keterangan apa yang betul-betul didukung sumber.
3. Untuk tiap kandidat: pain point brief; bukti eksternal yang tersedia/ketiadaan bukti; segmen/responden yang mungkin dijangkau (beri label belum diverifikasi); alternatif non-AI; peluang tindakan MBA yang berbeda; KPI dan denominator yang masuk akal; kendala integrasi/data; aturan/platform; alasan terkuat untuk tidak memilih; bukti yang akan menggugurkan hipotesis.
4. Teliti pembatas Meta dengan membedakan Meta Business Agent dari penggunaan WhatsApp Business Platform/API + agen pihak ketiga. Jangan menganggap pembatas eligibility Business Agent otomatis melarang semua use case di WhatsApp. Verifikasi kebijakan untuk finansial, penagihan, kesehatan, produk wellness, ID sensitif.
5. Rekomendasikan maksimal dua kandidat untuk dilempar sebagai hipotesis diskusi, bukan memilih atas nama tim. Sertakan argumen tandingan terkuat dan fakta yang dapat mengubah rekomendasi.
6. Perhitungan: nilai per delapan kriteria/bobot dari `proposal/OUTLINE.md` dengan skor awal berlabel desk-research, tandai sel yang butuh masukan anggota/responden sebagai `?`, rentang sensitivitas bila `?`; jangan menyajikan ranking pasti jika interval bertumpuk. Untuk dua teratas, hitung contoh ambang impas/skenario hanya jika input bersumber; selain itu berikan formula dan variabel yang harus diminta dari brand/tim. Tunjukkan aritmetika, denominator, periode dan sensitivitas.
7. Beri bahan presentasi singkat: satu kalimat ide per kandidat teratas, 3–5 poin bukti/konteks, pertanyaan pemantik, dan apa yang masih belum diketahui. Semua materi sebagai hipotesis, bukan klaim wawancara.

## Batas
- Jangan memilih atau mengirim pilihan formulir, menghubungi brand/panitia/responden, mengeluarkan biaya, mengumpulkan data pribadi, atau membangun aplikasi.
- Jangan menulis klaim brand baru ke dokumen proyek asal; hasil riset simpan pada laporan terpisah saja.
- Jangan mengarang metrik, responden, status API, peraturan, atau kapasitas teknis. Catat konflik dan ketidakpastian.
- Bahasa Indonesia, ringkas namun cukup agar bisa dipakai pemaparan.

## Keluaran dan penerimaan
Tulis laporan lengkap ke: `D:/Hermes-database/project-otak/hackaton-meta/.orchestration/HM03-report.md`
Laporan wajib memuat: BLUF/rekomendasi, matriks keenam kandidat, pembahasan sumber, ranking/rentang dan metode, evaluasi dua teratas termasuk kontra dan falsifier, formula/angka yang dapat dihitung dan input yang belum tersedia, bahan pemaparan, batas riset, sumber lengkap.
Selesai bila laporan fisik tersimpan, mencantumkan tautan sumber yang dapat dibuka, membedakan fakta/brief/inferensi/asumsi, dan menyatakan bahwa pilihan final tetap keputusan tim. Print marker `HM03 DONE` di pane lalu berhenti menulis/idle. Kembalikan handoff ke coordinator dengan `herdr agent prompt` sesuai aturan proyek.

## Batas riset / anti-hang
Satu putaran saja, maks 12 pencarian web total. Utamakan websearch; jangan gunakan Playwright/browser navigation atau MCP browser. Jangan menjalankan network fetch via Python. Jika sumber penuh sulit diakses, gunakan snippet pencarian hanya sebagai petunjuk dan tandai verifikasi belum lengkap; tetap selesaikan laporan berdasarkan sumber yang dapat dikutip. Jangan menunggu tanpa batas pada satu tool call; jika macet, tinggalkan dan dokumentasikan gap. Jangan mengubah dokumen lain.