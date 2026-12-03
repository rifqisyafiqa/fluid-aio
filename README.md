# Fluid AIO

Alat bantu harian untuk **mud engineer**: kalkulator lumpur pengeboran, prosedur uji, dan materi teori dalam satu aplikasi web. Aplikasi ini bisa dipasang di HP dan tetap jalan tanpa sinyal.

**Buka aplikasi:** https://rifqisyafiqa.github.io/fluid-aio/

## Isi aplikasi

| Tab | Isi |
| --- | --- |
| **Beranda** | Akses cepat, pengaturan (tema Ikut HP / Terang / Gelap), cadangkan dan pulihkan data |
| **Sirkulasi** | Kapasitas tangki, sirkulasi, hidrolika (termasuk TFA bit dan nozzle) |
| **Material** | Konsentrasi material, brine komplesi, log stok material |
| **Uji** | Prosedur uji lumpur (mud balance, viskometer, filtrasi, retort, sand content, dll.) dan kalkulator titrasi cepat |
| **Rumus** | Rumus Tukang Lumpur dan konversi satuan |
| **Teori** (`teori.html`) | Catatan teori fluida pengeboran: reologi, solids control, well control, dan ringkasan makalah |

## Pakai di HP

1. Buka alamat di atas **sekali saat ada sinyal**.
2. Pasang sebagai aplikasi:
   - **iPhone:** Safari, tombol Bagikan, lalu **Tambah ke Layar Utama**.
   - **Android:** Chrome, menu titik tiga, lalu **Instal aplikasi**.
3. Setelah itu aplikasi bisa dipakai tanpa sinyal.

> Di iPhone, selalu buka dari ikon di layar utama. Data Safari biasa bisa dihapus otomatis oleh iOS kalau situsnya lama tidak dibuka.

## Data

- Semua isian, log stok, dan pilihan satuan **tersimpan di HP masing-masing**. Tidak ada data yang dikirim ke server.
- Gunakan **Cadangkan data** (file `.json`) di Beranda sebelum ganti HP atau menghapus data browser, lalu **Pulihkan dari cadangan** di HP baru.

## Struktur repo

```
index.html            aplikasi utama (semua tab)
teori.html            halaman Teori
teori-index*.json     indeks pencarian halaman Teori
sw.js                 service worker: menyimpan file di HP agar jalan offline
manifest.webmanifest  supaya bisa dipasang seperti aplikasi
fonts/, icons/        huruf dan ikon (tidak butuh internet)
v1/                   pengalihan alamat lama /v1/ ke versi utama
BACA-DULU.txt         panduan hosting sendiri lewat GitHub Pages
```

Situs ini statis: tidak perlu build atau instalasi. Untuk mencoba di komputer, jalankan server lokal di folder repo, misalnya `python3 -m http.server`, lalu buka `http://localhost:8000`. Jangan buka `index.html` langsung dari file, karena service worker hanya jalan lewat `http(s)`.

## Update

Ganti file di branch `main`. GitHub Pages akan menerbitkannya dalam 1–2 menit. HP pengguna mengunduh versi baru otomatis dan menampilkan tombol **Muat ulang**.

## Masukan

Saran, koreksi rumus, atau laporan bug silakan buka **[GitHub Issues](https://github.com/rifqisyafiqa/fluid-aio/issues/new)**. Tulis tab dan alat yang dipakai, angka yang dimasukkan, hasil yang muncul, dan hasil yang seharusnya. Tangkapan layar juga sangat membantu.
