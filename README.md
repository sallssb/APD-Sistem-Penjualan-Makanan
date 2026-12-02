[README.md](https://github.com/user-attachments/files/35654183/README.md)
# Warung Makan Sanrio - Sistem Penjualan Makanan

Proyek pengganti UAS Algoritma dan Pemrograman Dasar (Python, aplikasi terminal).
Dosen pengampu: Rosmasari, S.Kom., M.T

Aplikasi untuk mengelola menu warung makan dan mencatat penjualan: tambah, lihat,
ubah, hapus, cari, dan urutkan menu, lalu proses pesanan sampai dengan struk beserta laporan penjualannya.

# Cara menjalankan
1. Pastikan Python 3.8 atau yanglebih baru sudah terpasang (cek: `python --version`).
2. Buka terminal / Command Prompt di dalam folder proyek ini.
3. Install library yang dibutuhkan (cukup sekali):

   ```
   pip install -r requirements.txt
   ```

   Berisikan library `inquirer` (menu pilihan menggunakan tombol panah) dan `prettytable` (tabel).
4. Jalankan:

   ```
   python main.py
   ```

Jika perintahnya adalah `python3`, maka gunakan `python3 main.py`.

# Akun untuk login

| Username | Password | Peran |
|----------|----------|-------|
| admin    | admin123 | Admin |
| user     | user123  | User  |

Batas kesalahan dalam menginput saat login hanya boleh sampai dengan 3 kali.

# Fitur per peran

| Fitur | Admin | User |
|-------|:-----:|:----:|
| Lihat daftar menu | ya | ya |
| Tambah / ubah / hapus menu | ya | - |
| Cari menu (nama/kode, huruf awal, kategori, harga, status stok) | ya | ya |
| Urutkan menu (kode, nama, kategori, harga, stok; naik / turun) | ya | ya |
| Pesan & bayar (keranjang, diskon, kembalian, struk) | - | ya |
| Laporan penjualan (ringkasan, riwayat, terlaris, stok) | ya | - |

# Cara menggunakan fitur secara singkat

- Menu dipilih dengan menekan tombol panah atas/bawah, lalu kemudian menekan tombol Enter untuk mengkonfirmasi. Pilihan (`<< Kembali` / `<< Batal`) di bagian paling bawah digunakan untuk kembali.
- Saat mengisi data, ketik *batal* (atau tekan *Ctrl+C*) jika ingin berhenti.
- Jalankan di terminal biasa (Command Prompt, PowerShell, Terminal). Jika menu panah tidak dapat dijalankan di terminal bawaan editor tertentu, buka di terminal yang terpisah.
- Angka boleh ditulis dengan `15000`, `15.000`, atau `Rp 15.000`.
- Terdapat diskon otomatis, yaitu: diskon 5% dengan syarat transaksi minimal Rp 50.000, dan diskon 10% dengan syarat transaksi minimal Rp 100.000.
- Status stok akan berubah menjadi *menipis* jika hanya tersisa 5 porsi atau kurang.

# Alur contoh

1. Login sebagai `user`, pilih *Pesan & Bayar*, tambah beberapa menu, kemudian lanjut ke pembayaran.
2. Logout, login sebagai `admin`, buka *Laporan Penjualan* untuk melihat hasilnya.

> Catatan: Data hanya tersimpan di memori, jadi akan hilang saat program ditutup. Dan menu awal dibuat ulang setiap program dijalankan.

# Susunan file

| File | Isi |
|------|-----|
| `main.py` | Program utama: login, menu Admin / User |
| `alat.py` | Alat bantu: warna, tabel (prettytable), menu dan input (inquirer), cek isian |
| `requirements.txt` | Daftar library yang perlu di-install |
| `data_menu.py` | Kelola menu: tambah, lihat, ubah, hapus, cari, urutkan |
| `transaksi.py` | Pesanan, diskon, pembayaran, struk |
| `laporan.py` | Laporan penjualan |

# Konsep Python yang digunakan

- Variabel & tipe data: `int` (harga, stok), `float` (persen diskon, rata-rata), `str`, `bool`
- Percabangan `if / elif / else`, perulangan `for` dan `while`
- String (`title()`, `upper()`, `strip()`), list, tuple, dictionary, set
- Dictionary bertingkat (`daftar_menu`) dan list berisi dictionary (`riwayat_transaksi`)
- Fungsi (`def`, parameter, `return`)
- Searching (5 cara cari) dan sorting (selection sort buatan sendiri)
- Error handling: `try-except` dan validasi input
- Library luar: `inquirer` dan `prettytable`; selain itu hanya modul bawaan Python (`os`, `sys`, `datetime`)
