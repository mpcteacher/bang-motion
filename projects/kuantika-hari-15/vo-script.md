# Naskah VO — Kuantika Hari 15: "Hitung jarak petir dari rumahmu!"

Pilar: Tahukah Kamu? · Jenjang: SD 6–SMP (Fase C–D) · Durasi video: 57,3 detik (9:16), mengikuti VO
Sumber: Kalender Konten Kuantika versi revisi 13 November 2026 (seri petir Hari 3 → 15 → 25;
CTA keamanan + jembatan ke video petir sebelumnya).

Status: **VO ElevenLabs (suara "Andra") sudah masuk** sebagai `vo.m4a` dan video
dikunci per frasa. Audio = berkas ElevenLabs asli (54,3 dtk) + jeda 0,2 dtk sebelum
"Dalam tiga detik", "Contohnya", dan "Paham sampai ke inti", serta 0,6 dtk setelah
"enam detik" (stopwatch + "DUAR!" sempat terlihat), dinormalkan ke −16 LUFS, plus ekor
±1,8 dtk untuk logo. Kata-katanya tidak diubah.

Subtitle VO: per potongan kalimat, kata yang diucapkan menyala kuning (sumber teks
`vo-teks.txt`; perkakas `projects/_perkakas/subtitle/`).

## Teks untuk ElevenLabs (salin apa adanya)

Baris kosong = pergantian panggung (bila jeda dirapatkan, kirim saja apa adanya;
jeda akan saya sisipkan sendiri).

```
Petir menyambar! Seberapa jauh dari rumahmu? Kamu bisa menghitungnya!

Halo, Kuan di sini! Ingat video petir Kuan? Sekarang kita hitung jaraknya.

Kilat dan guntur terjadi bersamaan. Tapi cahaya sangat cepat, sekitar tiga ratus ribu kilometer per detik, jadi kilatnya terlihat hampir seketika. Bunyi jauh lebih lambat, sekitar tiga ratus empat puluh meter per detik.

Dalam tiga detik, bunyi menempuh tiga ratus empat puluh kali tiga, kira-kira seribu meter. Itu satu kilometer! Jadi, hitung detik dari kilat sampai guntur, lalu bagi tiga.

Contohnya, enam detik. Enam dibagi tiga, sekitar dua kilometer!

Ingat, kalau guntur sudah terdengar, artinya petir cukup dekat. Tetap di dalam ruangan!

Paham sampai ke inti! Saat hujan nanti, hitung dari dalam rumah dan tulis hasilnya di komentar!
```

## Peta panggung (detik = detik VO di vo.m4a)

| Detik | Panggung | Ekspresi Kuan | Kalimat VO | Visual |
|---|---|---|---|---|
| 0–4,5 | 1. Malam badai | Kaget | Petir menyambar! Seberapa jauh…? Kamu bisa menghitungnya! | petir + kilatan (0,15) · teks hook (0,55) |
| 5,0–10,2 | 1. Malam badai | Senang | Halo, Kuan di sini! Ingat video petir Kuan?… | kartu "video petir Kuan" + MITOS (6,8) |
| 10,2–25,0 | 2. Balapan | Kuan Guru (kaget saat kilat) | Kilat dan guntur terjadi bersamaan… 340 meter per detik. | sambaran + gelombang (10,6) · sinar kilat (13,2) · *cahaya ≈ 300.000 km/s* (14,9) · gelombang merayap (20,5) · *bunyi ≈ 340 m/s* (22,4) |
| 25,0–37,45 | 3. Papan hitungan | Kuan Guru | Dalam tiga detik… lalu bagi tiga. | *340 m/s × 3 s* (27,15) · *≈ 1.000 m* (29,44) · **= 1 km** (31,27) · **detik ÷ 3 = km** (33,9) |
| 37,45–43,3 | 2. Balapan (contoh) | Kuan Guru → Eureka | Contohnya, enam detik. Enam dibagi tiga, sekitar dua kilometer! | kilat (37,95) · stopwatch 0→6 s (38,05–40,05) · "DUAR!" (39,95) · **6 ÷ 3 ≈ 2 km** (40,3) |
| 43,3–49,25 | 4. Di dalam rumah | Kuan Guru | Ingat, kalau guntur sudah terdengar… Tetap di dalam ruangan! | *Guntur terdengar = petir dekat.* (44,4) · *Tetap di dalam ruangan.* (47,92) |
| 49,25–55,5 | 5. Penutup | Senang | Paham sampai ke inti! Saat hujan nanti… di komentar! | teks penutup (49,65) · stopwatch (52,4) · gelembung "… km?" (54,0) |
| 55,5–57,3 | 6. Logo | Senang | — | kuantika |

## Catatan akurasi (untuk Anda / balasan komentar)

- Cepat rambat cahaya ±300.000 km/s, jadi kilat dari petir sejauh beberapa km sampai
  ke mata hampir seketika (seperseratus ribu detik).
- Cepat rambat bunyi di udara ±340 m/s (berubah sedikit dengan suhu, ±331–350 m/s).
  340 × 3 = 1.020 m ≈ 1 km, jadi aturan "detik ÷ 3 = km" adalah **pendekatan** yang
  dipakai luas. Hasilnya "sekitar", bukan pasti.
- Contoh di video: 6 detik ÷ 3 ≈ 2 km (dari 340 × 6 = 2.040 m).
- **Keamanan:** bila guntur sudah terdengar, petir cukup dekat untuk menyambar. Tetap di
  dalam bangunan (atau mobil) dan tunggu sampai guntur tidak terdengar lagi sekitar
  30 menit sebelum keluar.
