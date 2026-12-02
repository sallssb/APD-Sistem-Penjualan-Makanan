# 🍜 Warung Makan Sanrio

Aplikasi sistem penjualan makanan berbasis terminal (CLI) menggunakan Python untuk **Proyek Tugas Akhir Pengganti UAS** mata kuliah **Algoritma dan Pemrograman Dasar**. Aplikasi memisahkan hak akses **User** (melihat, mencari, mengurutkan menu, memesan, menghitung diskon, dan mencetak struk) dan **Admin** (mengelola data menu CRUD serta melihat laporan penjualan).

---

## 📋 Daftar Isi
- [Fitur Utama](#-fitur-utama)
- [Aturan Bisnis & Validasi](#-aturan-bisnis--validasi)
- [Struktur Berkas](#-struktur-berkas)
- [Instalasi & Menjalankan](#-instalasi--menjalankan)
- [Alur Penggunaan](#-alur-penggunaan)
- [Penerapan Konsep Pemrograman](#-penerapan-konsep-pemrograman)

---

## ✨ Fitur Utama

| Fitur | User | Admin | Keterangan |
|-------|:----:|:-----:|------------|
| Lihat Daftar Menu | ✅ | ✅ | Menampilkan tabel menu, ringkasan stok, dan status warna |
| Urutkan Menu | ✅ | ✅ | Berdasarkan nama (A–Z / Z–A), harga, atau stok (Selection Sort) |
| Cari Menu | ✅ | ✅ | Berdasarkan nama menu atau nomor menu (Linear Search) |
| Pesan & Bayar | ✅ | ❌ | Kelola keranjang, hitung diskon bertingkat, bayar, dan cetak struk |
| Tambah Menu | ❌ | ✅ | Menambah item baru dengan validasi nama unik, harga, dan stok |
| Ubah Menu | ❌ | ✅ | Mengubah nama, harga, stok (tambah/kurang/atur), atau kategori |
| Hapus Menu | ❌ | ✅ | Menghapus item dengan konfirmasi ulang |
| Laporan Penjualan | ❌ | ✅ | Ringkasan penjualan, per metode bayar, riwayat, terlaris, & stok |

---

## ⚙️ Aturan Bisnis & Validasi

1. **Diskon Otomatis (berdasarkan subtotal):**
   - Subtotal `>= Rp 100.000` → diskon **10%**
   - Subtotal `>= Rp 50.000` → diskon **5%**
   - Di bawah `Rp 50.000` → **0%**
2. **Status Stok:**
   - `0` → **Habis** (merah di terminal interaktif)
   - `1` s.d. `5` → **Menipis** (kuning)
   - `> 5` → **Tersedia** (hijau)
3. **Pembayaran & Transaksi:**
   - Tipe pesanan: *Makan di tempat* atau *Bawa pulang*
   - Metode bayar: *Tunai* (pilihan nominal cepat/uang pas atau input sendiri), *QRIS*, atau *Transfer* (bayar pas)
   - ID transaksi otomatis berformat `TRX001`, `TRX002`, dst.
4. **Keamanan & Validasi Input:**
   - Maksimal **3 kali** percobaan login gagal.
   - Nama menu 2–30 karakter dan tidak duplikat (*case-insensitive*); harga minimal `Rp 1000`; stok minimal `0`.
   - Ketik `batal` atau tekan `Ctrl+C` untuk membatalkan input; pengecekan ulang ketersediaan stok sebelum transaksi diproses; pembungkusan error tak terduga melalui `jalankan_aman`.

---

## 📁 Struktur Berkas

    APD-Sistem-Penjualan-Makanan/
    ├── main.py          # Titik masuk, autentikasi login, pembagian menu peran, loop utama
    ├── alat.py          # Utilitas tampilan, warna ANSI, format angka/rupiah, input & validasi
    ├── data_menu.py     # Data awal, operasi CRUD menu, pencarian (searching), pengurutan (sorting)
    ├── transaksi.py       # Keranjang belanja, perhitungan diskon, pembayaran, pencetakan struk
    ├── laporan.py         # Rekapitulasi penjualan, riwayat transaksi, menu terlaris, laporan stok
    ├── requirements.txt # Dependensi library pihak ketiga
    └── README.md        # Dokumentasi proyek

---

## 🚀 Instalasi & Menjalankan

**Prasyarat:** Python 3.8+ serta pustaka `inquirer` dan `prettytable`.

    git clone https://github.com/sallssb/APD-Sistem-Penjualan-Makanan.git
    cd APD-Sistem-Penjualan-Makanan
    pip install -r requirements.txt
    python main.py

> Jalankan langsung pada terminal interaktif (seperti Terminal VS Code, PowerShell, CMD, atau terminal OS) agar navigasi menu `inquirer` berjalan normal.

**Akun Uji Coba:**
- **Admin:** `admin` / `admin123`
- **User:** `user` / `user123`

---

## 🧭 Alur Penggunaan

    Start
      └── Menu Awal (Login / Keluar)
            ├── Login Berhasil sebagai Admin
            │     └── Lihat / Tambah / Ubah / Hapus / Cari Menu / Laporan Penjualan
            └── Login Berhasil sebagai User
                  └── Lihat / Cari Menu / Pesan & Bayar (Keranjang → Pembayaran → Struk)

---

## 🧠 Penerapan Konsep Pemrograman

- **Tipe Data & Operator:** `int`, `float`, `str`, `bool`; operator aritmatika, perbandingan, logika, dan penugasan.
- **Struktur Kontrol:** `if / elif / else`, perulangan `for` dan `while`.
- **Struktur Data:** `list`, `tuple`, `dict`, `set`, serta struktur bertingkat (`daftar_menu` berupa `dict` bersarang dan `riwayat_transaksi` berupa `list` berisi `dict` item).
- **Modularisasi & Algoritma:** fungsi dengan parameter dan nilai balik (`return`), *linear search* (`cari_kata_kunci`), *selection sort* (`urutkan_data`), validasi input, dan penanganan eksepsi (`try-except`).
