# Fluid AIO: catatan untuk Claude

Aplikasi web statis (PWA offline) untuk mud engineer. Tidak ada build, dependensi, atau tes otomatis.
Pengguna menulis dalam bahasa Indonesia; balas dalam bahasa Indonesia, pesan commit juga.

## Git: JANGAN push langsung ke `main`

- `main` langsung terbit ke GitHub Pages (aplikasi di HP pengguna), jadi setiap perubahan lewat pull request.
- Kerja di branch sesi; jangan `git push origin main`, jangan merge/push hasil `git merge main` ke `main`.
- Selesai: push branch sesi, buat PR ke `main` (`gh api repos/rifqisyafiqa/fluid-aio/pulls ...`), lalu biarkan pengguna yang merge.
- Branch tertinggal dari `main`: `git merge origin/main` ke branch sesi, lalu push branch itu saja.

## Peta file (BACA DULU sebelum membuka file besar)

| File | Ukuran | Isi | Cara membaca |
| --- | --- | --- | --- |
| `index.html` | ~530 KB, 3.3 rb baris | semua tab kalkulator (Beranda, Sirkulasi, Material, Uji, Rumus) | `grep -n` id/fungsi dulu, lalu `Read` dengan offset/limit kecil |
| `teori.html` | ~770 KB, 2.9 rb baris | halaman Teori: `<div class="blk" data-cat="...">` berisi `<details><summary>Judul</summary>` | sama: grep judul/`data-cat`, baca potongan |
| `teori-index*.json` (5 file) | 0,3–0,9 MB, **satu baris** | indeks halaman buku per sumber (`src[].t`, `ch`) | **jangan `cat`/`Read`**; pakai `python3 -c` / `jq` untuk ambil bagian yang perlu |
| `teori-en.json` | ~760 KB, satu baris | terjemahan EN, **hasil build**, jangan diedit tangan | rebuild dengan skrip di bawah |
| `i18n/teori-en/bNNN.html` | kecil | sumber terjemahan EN per batch: `<details data-k="<data-cat>\|<judul ID>">` | edit di sini |
| `sw.js` | kecil | service worker; `VER` = nama cache, `FILES` = daftar file offline | |
| `SUMBER.md` | | daftar buku/makalah sumber dan file indeksnya | |

Kategori Teori (`data-cat`): dasar, reologi, clay, shale, wbm, obm, polimer, kontam, solids, tekanan, masalah, operasi, komplesi, korosi, kamus, pustaka.
Tautan langsung ke topik: `teori.html#t=<slug-judul>`.
Tombol "Teori" di kartu kalkulator: peta `const TLK` di `index.html` (key → [slug, judul ID, judul EN]); template pakai `tl('key',...)`, HTML statis pakai `<p class="tlink">` literal. Tombol harus di dalam `.blk` (`restructure()` membuang yang di luar `.blk`).

## Aturan isi

- Sumber utama: buku di `SUMBER.md` (M-I, Amoco, Caenn, Moore, Baker Hughes, Lapeyrouse, Rabia, Skalle, dll.). **Jangan rujuk Baroid/"Handbook"**; klaim tanpa sumber yang tersedia dihapus, jangan dikarang.
- Tulis dengan kata-kata sendiri; rujuk buku lewat nomor halaman/bab di bagian *Pendalaman*.
- Satuan dan angka harus cocok dengan buku sumber (contoh: hematite SG 5.0, galena SG 7.0 mengikuti M-I).
- Teks buku (PDF/EPUB) **tidak ada di repo**; pengguna mengirimkannya per sesi. Jika butuh dan tidak ada, minta.

## Alur kerja topik Teori baru (ID + EN)

1. Tambah `<details>` di blok `data-cat` yang tepat di `teori.html`.
2. Tambah terjemahan di file batch baru `i18n/teori-en/bNNN.html` (nomor berikutnya: lihat `ls i18n/teori-en | tail -1`), kunci `data-k="<data-cat>|<judul ID persis>"`.
3. `python3 i18n/build_teori_en.py` → menulis `teori-en.json` dan melaporkan `n/total unit`. Unit yang belum diterjemahkan: `--extract DIR`.
4. Ganti `VER` di `sw.js` ke string baru setiap kali file di `FILES` berubah (agar HP mengunduh versi baru).
5. Commit per topik/batch; sebut sumber (buku + bab) di badan commit.

## Verifikasi (hemat token)

- Server lokal: `python3 -m http.server` lalu Playwright ke `http://localhost:8000` (jangan buka file langsung).
- Utamakan cek berbasis teks: error konsol, `scrollWidth` ≤ lebar viewport (390 px), tautan `#t=` mengarah ke judul yang benar, jumlah unit EN.
- Screenshot hanya bila tampilan memang perlu dilihat, dengan `deviceScaleFactor: 1`.

## Hemat konteks

- Jangan membaca file besar utuh; grep → baca potongan.
- Pekerjaan berulang (terjemahan batch, kamus): kerjakan semua batch tanpa menunggu konfirmasi, lapor singkat di akhir.
- Satu sesi per topik; catat keputusan penting di file ini, bukan hanya di percakapan.
