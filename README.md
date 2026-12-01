[README.md](https://github.com/user-attachments/files/35654183/README.md)
# Warung Makan Sanrio - Sistem Penjualan Makanan

Proyek pengganti UAS Algoritma dan Pemrograman Dasar (Python, aplikasi terminal).
Dosen pengampu: Rosmasari, S.Kom., M.T

Aplikasi untuk mengelola menu warung makan dan mencatat penjualan: tambah, lihat,
ubah, hapus, cari, dan urutkan menu, lalu proses pesanan sampai struk dan laporan.

## Cara menjalankan

1. Pastikan Python 3.8 atau lebih baru sudah terpasang (cek: `python --version`).
2. Buka terminal / Command Prompt di dalam folder proyek ini.
3. Install library yang dibutuhkan (cukup sekali):

   ```
   pip install -r requirements.txt
   ```

   Isinya `inquirer` (menu pilihan pakai tombol panah) dan `prettytable` (tabel).
4. Jalankan:

   ```
   python main.py
   ```

Kalau di komputer Kakak perintahnya `python3`, pakai `python3 main.py`.

## Akun untuk login

| Username | Password | Peran |
|----------|----------|-------|
| admin    | admin046 | Admin |
| user     | user046  | User  |

Login boleh salah sampai 3 kali.

## Fitur per peran

| Fitur | Admin | User |
|-------|:-----:|:----:|
| Lihat daftar menu | ya | ya |
| Tambah / ubah / hapus menu | ya | - |
| Cari menu (nama/kode, huruf awal, kategori, harga, status stok) | ya | ya |
| Urutkan menu (kode, nama, kategori, harga, stok; naik / turun) | ya | ya |
| Pesan & bayar (keranjang, diskon, kembalian, struk) | - | ya |
| Laporan penjualan (ringkasan, riwayat, terlaris, stok) | ya | - |

## Cara pakai singkat

- Menu dipilih pakai **tombol panah atas/bawah**, lalu Enter. Pilihan paling bawah (`<< Kembali` / `<< Batal`) untuk kembali.
- Saat mengisi data, ketik **batal** (atau tekan Ctrl+C) kalau mau berhenti.
- Jalankan di terminal biasa (Command Prompt, PowerShell, Terminal). Kalau menu panah tidak jalan di terminal bawaan editor tertentu, buka terminal terpisah.
- Angka boleh ditulis `15000`, `15.000`, atau `Rp 15.000`.
- Diskon otomatis: belanja minimal Rp 50.000 dapat 5%, minimal Rp 100.000 dapat 10%.
- Stok menipis kalau sisa 5 porsi atau kurang.

## Alur contoh (supaya gampang dites)

1. Login sebagai `user`, pilih **Pesan & Bayar**, tambah beberapa menu, lanjut ke pembayaran.
2. Logout, login sebagai `admin`, buka **Laporan Penjualan** untuk melihat hasilnya.

> Catatan: data disimpan di memori, jadi hilang saat program ditutup. Menu awal
> dibuat ulang setiap program dijalankan.

## Susunan file

| File | Isi |
|------|-----|
| `main.py` | Program utama: login, menu Admin / User |
| `alat.py` | Alat bantu: warna, tabel (prettytable), menu dan input (inquirer), cek isian |
| `requirements.txt` | Daftar library yang perlu di-install |
| `data_menu.py` | Kelola menu: tambah, lihat, ubah, hapus, cari, urutkan |
| `transaksi.py` | Pesanan, diskon, pembayaran, struk |
| `laporan.py` | Laporan penjualan |

## Konsep Python yang dipakai

- Variabel & tipe data: `int` (harga, stok), `float` (persen diskon, rata-rata), `str`, `bool`
- Percabangan `if / elif / else`, perulangan `for` dan `while`
- String (`title()`, `upper()`, `strip()`), list, tuple, dictionary, set
- Dictionary bertingkat (`daftar_menu`) dan list berisi dictionary (`riwayat_transaksi`)
- Fungsi (`def`, parameter, `return`)
- Searching (5 cara cari) dan sorting (selection sort buatan sendiri)
- Error handling: `try-except` dan validasi input
- Library luar: `inquirer` dan `prettytable`; selain itu hanya modul bawaan Python (`os`, `sys`, `datetime`)
