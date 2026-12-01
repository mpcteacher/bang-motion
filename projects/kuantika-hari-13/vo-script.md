# Naskah VO — Kuantika Hari 13: "Kenapa apel jadi cokelat?"

Pilar: Tahukah Kamu? (Kimia) · Jenjang: SD 6–SMP (Fase C–D) · Durasi video: 39,5 detik (9:16), mengikuti VO
Sumber: Kalender Konten Kuantika versi revisi 13 November 2026 (wajib: peran enzim diperbaiki).

Status: **VO ElevenLabs (suara "Andra") sudah masuk** sebagai `vo.m4a` dan video
dikunci per frasa. Audio = berkas ElevenLabs asli (36,5 dtk) + jeda 0,2 dtk sebelum
"Saat apel dipotong", 0,35 dtk sebelum "Mau memperlambatnya", dan 0,4 dtk sebelum
"Paham sampai ke inti", dinormalkan ke −16 LUFS, plus ekor ±2 dtk untuk logo.
Kata-katanya tidak diubah. (Catatan: VO membaca "Coba bandingkan" di penutup;
naskah hanya "bandingkan!". Maknanya sama, jadi dipakai apa adanya.)

Subtitle: teks VO tampil per potongan kalimat di kotak navy di atas area UI TikTok,
kata yang sedang diucapkan menyala kuning. Sumber teks: `vo-teks.txt`; perkakas di
`projects/_perkakas/subtitle/`.

## Teks untuk ElevenLabs (salin apa adanya)

Baris kosong = pergantian panggung (bila jeda dirapatkan, kirim saja apa adanya;
jeda akan saya sisipkan sendiri).

```
Apel ini tadi putih. Kenapa sekarang jadi cokelat?

Halo, Kuan di sini! Ternyata, ini reaksi kimia!

Saat apel dipotong, zat fenol di dalam apel bertemu oksigen dari udara.

Fenol dan oksigen bereaksi. Namanya reaksi oksidasi. Enzim di apel mempercepat reaksi itu, tapi enzimnya sendiri tidak ikut habis. Hasilnya, zat berwarna cokelat.

Mau memperlambatnya? Olesi dengan air lemon! Asam dan vitamin C di lemon menghambat reaksi itu.

Paham sampai ke inti! Besok potong apel, olesi separuh dengan lemon, bandingkan! Komentar hasilnya ya.
```

## Peta panggung (detik = detik VO di vo.m4a)

| Detik | Panggung | Ekspresi Kuan | Kalimat VO | Visual |
|---|---|---|---|---|
| 0–3,4 | 1. Dapur | Bingung | Apel ini tadi putih. Kenapa sekarang jadi cokelat? | apel dipotong (0,1) · jam berputar + potongan mencokelat (1,75) · teks hook (1,73) |
| 3,4–7,5 | 1. Dapur | Senang | Halo, Kuan di sini! Ternyata, ini reaksi kimia! | tag "reaksi kimia!" + kilau (6,35) |
| 7,9–12,4 | 2. Kaca pembesar | Berpikir | Saat apel dipotong, zat fenol… bertemu oksigen dari udara. | fenol (9,35) · O₂ turun dari udara (10,5) |
| 12,4–16,7 | 2. Kaca pembesar | Berpikir | Fenol dan oksigen bereaksi. Namanya reaksi oksidasi. | O₂ menempel ke fenol → cokelat (12,5) · ***Reaksi oksidasi*** (15,15) |
| 16,7–21,7 | 2. Kaca pembesar | Berpikir | Enzim di apel mempercepat… tidak ikut habis. | ***Enzim*** (16,73) · 5 reaksi cepat (17,6–20,1) · *mempercepat · tidak ikut habis* (20,3) |
| 21,8–23,9 | 2. Kaca pembesar | Eureka | Hasilnya, zat berwarna cokelat. | permukaan apel mencokelat (22,5) |
| 23,9–30,5 | 3. Uji lemon | Berpikir → Eureka | Mau memperlambatnya?… menghambat reaksi itu. | dua potongan (24,0) · lemon + tetes (25,7) · *asam + vitamin C* (27,35) · jam: kiri cokelat, kanan terang (28,0) · ✓ *lebih lambat* (29,5) |
| 30,5–37,7 | 4. Penutup | Senang | Paham sampai ke inti! Besok potong apel… Coba bandingkan! Komentar hasilnya ya. | teks penutup (30,82) · apel (32,6) · lemon (33,6) · separuh mencokelat + label (35,35) · gelembung "Hasilnya?" (36,3) |
| 37,7–39,5 | 5. Logo | Senang | — | kuantika |

## Catatan akurasi (untuk Anda / balasan komentar)

- **Peran enzim (koreksi wajib di kalender revisi):** enzim adalah katalis. Ia
  mempercepat reaksi fenol dengan oksigen, tetapi tidak ikut habis bereaksi; satu
  enzim bisa dipakai berulang. Di video, enzim tetap utuh setelah setiap reaksi.
- Nama enzimnya **polifenol oksidase** (PPO). Fenol dioksidasi menjadi kuinon, lalu
  kuinon bergabung membentuk pigmen cokelat (**melanin**). Nama-nama ini sengaja
  tidak ditampilkan di video agar tetap ringan untuk SD 6.
- Enzim dan fenol tersimpan terpisah di dalam sel apel. Saat apel dipotong, sel
  rusak sehingga keduanya bertemu dan oksigen dari udara masuk.
- **Lemon:** asamnya menurunkan pH sehingga enzim bekerja jauh lebih lambat, dan
  vitamin C (asam askorbat) adalah antioksidan yang menghambat terbentuknya zat
  cokelat. Reaksinya **diperlambat**, tidak berhenti total; setelah beberapa jam
  apel berlemon tetap bisa sedikit mencokelat.
- Apel yang mencokelat karena reaksi ini **bukan busuk** dan tetap aman dimakan
  (rasanya bisa sedikit berubah).
- Cara lain memperlambat: rendam sebentar di air garam encer, atau simpan di kulkas
  (suhu rendah memperlambat kerja enzim).
