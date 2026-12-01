# Subtitle VO (mulai Hari 13)

Teks VO tampil di video: per potongan kalimat (maks. ±2 baris), kata yang sedang
diucapkan menyala kuning. Kotak navy semi-transparan di atas area UI TikTok
(`bottom: 420px` pada panggung 1080×1920), jadi tidak tertutup nama akun/caption.
Teks besar (hook, istilah kunci, "Paham sampai ke inti!") tetap dipakai.

## Alur per video

1. Tulis `vo-teks.txt` di folder hari itu: teks yang **benar-benar diucapkan** VO
   (ejaan benar; bila VO menambah/mengubah kata, ikuti VO).
2. Setelah `vo.m4a` final jadi:
   `python3 -I mksubs.py <vo.m4a> <vo-teks.txt> <subs.js> <folder-model-whisper>`
   - waktu tiap kata dari faster-whisper, diselaraskan ke teks (difflib);
   - kata yang jatuh di dalam hening / kata pertama kalimat digeser ke ujung jeda.
3. Rakit `index.html` dengan `subs.js` + `subs-module.js` disisipkan setelah koreografi,
   plus CSS `#sub` dan `<div id="sub"></div>` di dalam `#ui`.
4. Saat menyusun panggung, jaga isi penting di atas ±1340 px (layar) agar tidak
   tertutup kotak subtitle.
