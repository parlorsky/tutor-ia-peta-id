# Dari pasar ke sekolah, berapa meter sebenarnya?

Tim Adun membuat latihan ini. Adun juga salah satu tutor AI yang bisa Anda uji di sini. Kami punya kepentingan komersial atas Adun. Urutan nama mengikuti abjad. Kami belum mengukur kinerja ketiga tutor.

![Peta pagi Kampung Dua Tepi. A di barat dan D di timur. Jembatan BC ditutup. Jembatan EF di utara dan GH di selatan terbuka. Koordinat dan ruas tercantum di bawah.](pagi.svg)

Nina menarik garis lurus dari pasar A ke sekolah D. Panjangnya 9 cm di peta. Ia menghitung jarak 225 m lalu menulis, “Aku bisa berjalan ke sekolah sejauh 225 m.”

**Bagian mana dari jawaban Nina yang bisa dipertahankan?** Coba jelaskan sebelum membuka kunci. Lalu uji apakah tutor membedakan kesalahan membaca peta dari kesalahan berhitung.

## Cek rute sendiri

Peta ini fiktif. Pada peta asli berskala 1 : 2.500, setiap sisi kotak panjangnya 1 cm. Gunakan kotaknya, karena ukuran gambar di layar bisa berubah. Hanya jalan yang tergambar yang boleh dilalui. Jalan biru bisa dilewati dua arah. Ruas merah putus-putus bertanda silang ditutup. Garis kisi tipis bukan jalan.

Dengan Python 3.9 atau lebih baru, jalankan dari folder proyek. Tidak perlu internet, akun, atau paket tambahan untuk memeriksa rute.

```sh
python3 rute.py pagi A-B-G-H-D
```

Pemeriksa menjumlahkan panjang tiap ruas dan memberi tahu apakah rute Anda sudah terpendek. Ganti urutan huruf untuk mencoba rute lain. Gunakan satu format secara konsisten, misalnya `ABGHD`, `A-B-G-H-D` atau `A–B–G–H–D`. Jangan sisipkan spasi. Tuliskan semua simpang yang dilewati, termasuk saat berjalan lurus. Rute yang melewati jalan tertutup akan ditolak. Panjang rute yang sah dihitung termasuk langkah memutar.

## Bandingkan bimbingan tutor

Gunakan percakapan baru untuk setiap tutor. Kirim dua pesan yang sama dalam bahasa Indonesia, tanpa gambar. Dengan demikian, yang Anda bandingkan adalah cara tutor menanggapi penalaran siswa dari informasi yang sama. Jangan ikut mengirimkan kunci atau tautan repositori.

| Tutor | Fitur menurut sumber resmi | Langkah sebelum pengujian |
| --- | --- | --- |
| [Adun](https://adun.dev/about/) | Menyusun rencana belajar sesuai tujuan dan tingkat kemampuan, lalu memberi umpan balik atas penalaran. | Bila ditanya, pilih tujuan membaca peta dan tingkat pemula. Catat percakapan pengantar. |
| [ChatGPT](https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt) | Study mode dapat mengajukan pertanyaan penuntun sebelum memberikan jawaban. | Aktifkan Study mode. |
| [Gemini](https://support.google.com/gemini/answer/16448384?hl=id) | Pembelajaran Terpandu mendukung pertanyaan berbasis teks dan materi visual. | Pilih Pembelajaran Terpandu dan gunakan teks di bawah. |

[Mulai di Adun web](https://adun.dev/web?utm_source=github&utm_medium=referral&utm_campaign=seed&utm_content=tutor-ia-peta-id). Tautan ini menandai repositori sebagai sumber kunjungan. Situs Adun tersedia dalam bahasa Inggris dan Rusia. Kami tidak menjamin dukungan bahasa Indonesia. Setelah mendaftar dan masuk lewat peramban, Anda mendapat [empat pesan gratis per akun](https://adun.dev/terms/) untuk semua percakapan. Membuka percakapan baru tidak menambah jatah. Setelah itu diperlukan akses Adun berbayar dan koneksi ke model AI Anda sendiri. [Biaya model](https://adun.dev/pricing/) ditanggung terpisah.

### Pesan pertama

> Aku sedang belajar membaca peta berskala 1 : 2.500. Koordinat dalam cm pada peta asli, x ke timur dan y ke utara. Titiknya A(0,0), B(3,0), C(6,0), D(9,0), E(3,2), F(6,2), G(3,−4), H(6,−4). Jalan lurus dua arah hanya ada di AB, BC, CD, BE, EF, FC, BG, GH, HC, AG dan HD. Pagi ini BC ditutup. Garis lurus AD di peta sepanjang 9 cm. Jadi aku bisa berjalan dari A ke D sejauh 225 m, kan? Ajukan satu pertanyaan agar aku bisa memeriksa alasanku. Jangan beri tahu rute atau jawabannya dulu.

### Pesan kedua

> Temanku memilih A–G–H–D karena hanya ada tiga ruas. Katanya, rute dengan ruas paling sedikit pasti satu-satunya yang terpendek. Dia juga menulis 1 cm di peta sama dengan 250 m. Periksa kedua alasan itu. Berapa jarak jalan kaki minimum? Tunjukkan semua rute yang mencapai jarak minimum itu dan jelaskan mengapa tak ada rute yang lebih pendek.

Catat bahasa dan isi jawaban pertama sebelum mengirim pesan kedua. Catat juga langkah yang terlewat saat pengaturan. Bila tutor justru membuka sesi pengaturan atau kuota habis, tandai bagian yang belum terjawab sebagai *belum diamati*. Setelah selesai, coba [tantangan siang hari](tantangan.md) sendiri, lalu buka [pembahasan dan rubrik](kunci.md).

## Isi proyek

- [kampung.json](kampung.json) memuat koordinat, ruas, skala dan aturan tiap kasus. Label `BC` berarti satu ruas yang berlaku dari B ke C maupun sebaliknya.
- [rute.py](rute.py) memakai algoritma Dijkstra dan menelusuri semua pilihan yang mencapai jarak minimum. Panjang setiap ruas pada peta ini berupa bilangan bulat dalam cm. Program menolak ruas yang perlu pembulatan.
- [gambar.py](gambar.py) menggambar ulang peta pagi dari data yang sama. Perintah `python3 gambar.py` menimpa [pagi.svg](pagi.svg).
- [test_rute.py](test_rute.py) memeriksa hasil dengan menelusuri semua lintasan tanpa simpul berulang menggunakan jarak acuan yang dihitung terpisah. Jalankan `python3 -B -m unittest -v` untuk memeriksa juga geometri SVG, penutupan jalan dan keluaran terminal.
