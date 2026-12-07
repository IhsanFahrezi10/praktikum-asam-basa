# Pemasangan sistem pengumpulan jawaban (sekitar 10 menit, gratis)

Sistem ini belum aktif sampai langkah di bawah dikerjakan.

## 1. Pasang penerima email (Google Apps Script)
1. Login ke akun Google dindadwiii.hsn@gmail.com, buka https://script.google.com, klik **Proyek baru**.
2. Hapus isi default, tempel seluruh isi `Code.gs`, simpan.
3. Klik **Deploy > Deployment baru > Jenis: Aplikasi web**. Eksekusi sebagai: **Saya**. Siapa yang punya akses: **Siapa saja**.
4. Izinkan akses (kirim email dan ubah dokumen ke PDF). Salin **URL aplikasi web** (berakhiran /exec).
5. Buka URL itu di peramban. Harus muncul `{"ok":true,...}`.

## 2. Pasang formulir web
1. Jalankan: `python3 gen_web.py URL_EXEC_TADI` (atau kirim URL itu ke saya agar saya buatkan ulang).
2. Unggah `index.html` ke hosting statis gratis (GitHub Pages, Netlify Drop, atau Google Sites/Drive yang mengizinkan HTML). Catat alamatnya.

## 3. Hubungkan tombol di PDF
Jalankan `python3 build.py ALAMAT_FORMULIR` (atau kirim alamatnya ke saya). Tombol SUBMIT di halaman terakhir PDF akan membuka formulir itu.

## 4. Uji sebelum dibagikan
Isi formulir dengan data contoh, klik SUBMIT, lalu cek inbox (termasuk spam). Email harus berisi isi jawaban dan lampiran PDF rekap. Kuota Gmail: sekitar 100 email/hari untuk akun gratis.
