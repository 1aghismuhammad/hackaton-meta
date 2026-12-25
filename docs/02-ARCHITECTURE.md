# Arsitektur informasi dan data

## Sekarang: proposal

Database kerja = register Markdown `05-BUKTI.md` (klaim) dan `04-SELEKSI.md` (keputusan). Tidak ada server. Satu editor menyatukan masukan lima anggota per versi. Bila perlu kolaborasi serentak, gunakan satu sheet privat sebagai tempat masukan dan impor hasil terpilih dengan ID stabil. Jangan jadikan dua salinan master.

Sumber → klaim terverifikasi / asumsi → keputusan segmen → perjalanan → model dampak → halaman proposal → audit. Formulir, rekaman, kontak dan identitas responden tidak disimpan di proyek. Catat ringkasan anonim, persetujuan, ukuran sampel dan batas inferensi.

Kamus KPI: nama | peristiwa sukses | populasi eligible unik | periode | baseline dan sumber | target | biaya | guardrail. Selisih poin persentase = 100 × (rasio pilot − kontrol). Dampak bersih = N eligible × selisih rasio × kontribusi per tambahan sukses − biaya tambahan (pesan, model, operasi, eskalasi, integrasi). Ambang selisih rasio = biaya tambahan / (N × kontribusi), hanya jika penyebut positif. Samakan periode dan hindari hitung ganda. Jika kontribusi belum diketahui, laporkan rentang atau ambang, bukan laba pasti.

## Sesudah assignment: gambar konseptual untuk naskah

Kanal masuk → WhatsApp/MBA → layanan aksi terbatas → sistem brand atau dummy → status terverifikasi → chat / petugas. Event anonim → agregasi KPI. MBA menjelaskan dan mengarahkan; backend memvalidasi izin dan hasil. Pengetahuan disetujui brand, fallback manusia saat tidak yakin. Jangan menyatakan aksi sukses tanpa konfirmasi sistem. Tandai batas simulasi. Verifikasi kemampuan resmi, kebijakan pesan, privasi dan regulasi segmen sebelum mengklaim kelayakan.

## Nanti: usulan, belum dipilih atau dipasang

Mock statis: JSON sintetis. Demo lokal satu proses: SQLite jika perlu status persisten. PostgreSQL hanya bila pengujian multiuser atau integrasi bersama membutuhkannya. Kandidat entitas: journey(id, segment, stage, consent), event(id, journey_id, kind, at, dedupe_key unik), action(id, journey_id, status, external_ref). Tidak ada dokumen identitas atau percakapan mentah. Uji event ganda, opt-out, timeout dan eskalasi sebelum demo. Stack, hosting, retensi dan API menunggu PRD produk.
