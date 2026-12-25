# PRD fase eliminasi — proposal bisnis (`SIMinvest Buddy`)

v0.2 • 25 Des 2026 • **Tim `DC4C`** (Kode: **`SMH26-GZNX47`**, **Universitas Negeri Semarang**) • 5 anggota, ketua **Dhifansa**, kontribusi setara • **Assignment resmi: SIMinvest (`P01 h.15`, 17 Des 2026)** • acuan `P01`, klarifikasi panitia (`E19`–`E24`, `E28`), dan rapat tim DC4C.

## Tujuan dan pembaca

Target akhir juara; hasil terdekat lolos **Top 24** (**kuota 4 tim per use case** dari ~70 tim di SIMinvest, `E19`, `E28`). Produk fase ini adalah proposal makalah A4 (`SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest.pdf`, 8–10 halaman isi di luar Cover & Appendix) yang memungkinkan juri menilai, brand menguji manfaat, dan tim menjelaskan mengapa **`SIMinvest Buddy`** di WhatsApp menang dibanding kanal lama dan notifikasi statis. Bukan produk aplikasi jadi (`E20`, `E28`).

## Ruang lingkup terkunci (`SIMinvest Buddy`)

- **Fokus masalah `"3 + 2"`:**
  - **3 sisi SIMinvest/pengguna:** (1) KYC macet (`2/9`) & `25%` gagal data *fixable*; (2) `41%` akun disetujui pasif (*analysis paralysis*, *loss aversion*, bingung *top-up* RDN); (3) friksi istilah (`lot`, `bid/offer`, `T+2`), fitur pemula tersembunyi (`Rp10.000`, `SimGoal`, `SimInvest Lab`), & trauma grup WA penipuan (`E14`).
  - **2 sisi Meta/kanal:** (4) *channel disconnect* (*out-of-app vs in-app*); (5) notifikasi satu arah yang diabaikan & batasan kebijakan platform (Finance & PII).
- **Solusi inti:** Meng-upgrade kanal WA resmi **SiMona (`0887 5050 700`)** dari reaktif menjadi *concierge* proaktif yang bersinergi via *deep-link* dengan ekosistem *in-app* SIMinvest: ***Trust Handshake* `#4829`**, ***KYC Rescue Zero-PII Deep-Link***, ***First-Rp10k Flow*** (Bonus C: `SimGoal`/`SimCash` Rp10.000 vs 1 lot `LQ45`; Bonus A: kurir `Morning Call` resmi *compliance-gated* + *Anti-FOMO Guardrail*), dan eskalasi **1-tap WA Voice Call CS bebas pulsa** (`E24`).
- **5 pagar kepatuhan wajib:** Meta Policy Zero-PII (`E11`), Arsitektur *Dual-Path* Finance (`E06`, `E12`, `E22`), `POJK 8/2023` (`E25`), `POJK 5/2019` & `POJK 22/2023` (`E17`), serta `UU PDP 27/2022` (`E29`).

## Kebutuhan dan syarat selesai (`FR1`–`FR7`)

| ID | Prioritas | Hasil | Kriteria penerimaan | Status (25 Des 2026) |
|---|---|---|---|---|
|FR1|P0|Keputusan use case|1. Bandingkan enam kandidat. 2. Tunjukkan risiko & bukti pembalik. 3. Catat assignment resmi.| **Selesai** — SIMinvest resmi ditugaskan 17 Des (`docs/04-SELEKSI.md`).|
|FR2|P0|Riset level 5|1. Telaah pasar, kompetitor, literatur & aturan. 2. Rekrut responden relevan secara anonim. 3. Catat metode, bias & temuan kontra.| **Berjalan** — Riset kanonik & VoC selesai (`reports/01-PAKET1...`); menunggu wawancara `R01–R05`, audit app/SiMona, & 50 ulasan (`reports/03-FIELD-KIT...`).|
|FR3|P0|Solusi|1. Kunci segmen & hambatan. 2. Uji banding vs proses lama & non-AI (BR3). 3. Rinci pemicu, aksi WA, hasil terverifikasi & eskalasi.| **Selesai** — Blueprint `SIMinvest Buddy`, *Dual-Path*, 4 skrip WA, & uji BR3 (`reports/02-PAKET2...`).|
|FR4|P0|Dampak|1. KPI, denominator unik, periode, biaya & risiko. 2. Sensitivitas & titik impas. 3. Desain pilot A/B & *stop-loss*.| **Selesai** — Model `5,75` *eligible*, rumus `CAC'`, Excel dinamis (`reports/siminvest_cac_sensitivity_model.xlsx`), & Pilot RCT 30 hari.|
|FR5|P0|Proposal|1. Semua bagian `P01 h.24` terpetakan. 2. Klaim terlacak/berlabel. 3. Review terpisah, koreksi, cek ekspor PDF & persetujuan tim.| **Draft v0.5 Siap** — Naskah 9 halaman + Appendix (`.md` & `.docx` A4 di `proposal/`); menunggu data lapangan, *freeze v1*, & review independen.|
|FR6|P1|Validasi ringan|1. Uji urutan chat statis dengan tugas konkret. 2. Catat salah paham & revisi tanpa menggeser FR1–5.| **Siap Uji** — 4 skrip statis & protokol uji siap dipakai pada wawancara lapangan.|
|FR7|P2|Prototype fungsional|Demo MVP dengan API MBA 1ENGAGE & *dummy app* setelah lolos ke Top 6; **tidak ada coding sekarang.**| **Ditunda (Phase 3)** — Hackathon Day 28–29 Jan 2027 (`E23`).|

## Transisi dan jadwal WIB

| Dari → ke | Pemicu / bukti | Waktu | Status |
|---|---|---|---|
|Terbuka → pilihan dikirim|Form use case dikirim (`SIMinvest`)|16 Des 2026 (batas 23.59)|**Selesai**|
|Pilihan → assignment|Broadcast resmi Tim `DC4C` → **SIMinvest**|17 Des 2026 07.51|**Selesai**|
|Assignment → tesis & riset|FR2 kanonik selesai + paket lapangan (`R01–R05`, 50 ulasan, audit app/SiMona, 2 rekaman)|17–27 Des, internal|**Berjalan**|
|Tesis → draft lengkap|FR3–4 selesai; draf v0.5 siap di `proposal/`; integrasi data lapangan → **freeze v1**|25–28 Des, internal|**Berjalan**|
|Draft → siap|FR5: review independen rubrik `P01 h.25`, maks. 2 revisi, cek halaman & visual A4|29 Des, internal|Mendatang|
|Siap → terkirim|Cek `SMH26-GZNX47_Universitas Negeri Semarang_SIMinvest.pdf` (<10 MB, 0 PII) & simpan tanda terima|Target 30 Des; batas resmi **31 Des 23.59**|Mendatang|
|Terkirim → evaluasi|Pengumuman Top 24 (4 tim per use case)|10 Jan 2027|Mendatang|

## Aturan mutu dan uji kegagalan

- **BR1:** Kode bukti dan status klaim mengikuti `docs/05-BUKTI.md`. Klaim sebab-akibat tanpa pembanding → turunkan menjadi hipotesis.
- **BR2:** Data pribadi (PII) dilarang masuk workspace. Jika pengguna menolak follow-up (`STOP`), hentikan alur seketika. Jika API belum pasti, tampilkan dependensi dan jalur cadangan (*Dual-Path*), bukan janji kosong.
- **BR3:** Bila dampak hilang setelah biaya dimasukkan, revisi segmen atau solusi. Bila template statis non-AI sama efektifnya, jangan memaksakan AI.
- **BR4:** PDF tidak terbaca, salah nama file, data tanpa asal, atau skor rubrik tanpa lokasi → belum siap. Satu editor menggabungkan revisi; kelima anggota wajib memeriksa & menguasai versi final (`E28`).

**Terbuka (menuju finalisasi 31 Des):** hasil riset primer lapangan tim DC4C (wawancara `R01–R05`, audit app/tes WA SiMona, koding 50 ulasan bintang 1–3, mini-survei), catatan 2 rekaman mentorship (`E24`), verifikasi visual *rate card* IDR Meta Pricing (`E13`), serta PDF resmi KSEI/OJK (`E16–E17, E25, E29`). Jadwal sprint harian: `docs/06-RENCANA-PROPOSAL.md`.
