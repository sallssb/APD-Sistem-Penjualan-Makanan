# 🍜 Warung Makan Sanrio

Aplikasi **sistem penjualan makanan berbasis terminal** yang dibuat dengan Python. Pengguna bisa melihat dan mencari menu, memesan lengkap dengan diskon dan struk, sedangkan admin bisa mengelola menu serta melihat laporan penjualan.

> Proyek UAS mata kuliah **Algoritma dan Pemrograman Dasar**.

---

## 📌 Daftar Isi
- [Fitur](#-fitur)
- [Cuplikan Tampilan](#-cuplikan-tampilan)
- [Aturan Sistem](#-aturan-sistem)
- [Struktur Proyek](#-struktur-proyek)
- [Cara Menjalankan](#-cara-menjalankan)
- [Panduan Penggunaan](#-panduan-penggunaan)
- [Konsep Python yang Diterapkan](#-konsep-python-yang-diterapkan)

---

## ✨ Fitur

| Fitur | User | Admin |
|-------|:----:|:-----:|
| Lihat daftar menu (dengan status stok) | ✅ | ✅ |
| Urutkan menu (nama, harga, stok) | ✅ | ✅ |
| Cari menu (nama atau nomor) | ✅ | ✅ |
| Pesan & bayar (keranjang, diskon, struk) | ✅ | ❌ |
| Tambah menu | ❌ | ✅ |
| Ubah menu (nama, harga, stok, kategori) | ❌ | ✅ |
| Hapus menu | ❌ | ✅ |
| Laporan penjualan | ❌ | ✅ |

**Laporan penjualan (Admin):** ringkasan penjualan dan pendapatan per metode bayar, riwayat transaksi, menu paling laris, dan laporan stok.

**Kemudahan dan keamanan**
- Login dengan batas **3 kali** percobaan
- Semua input divalidasi (angka, teks kosong, batas minimal dan maksimal)
- Ketik `batal` atau tekan `Ctrl+C` kapan saja untuk membatalkan isian
- Konfirmasi sebelum menghapus menu atau membatalkan pesanan
- Stok dicek ulang tepat sebelum pembayaran
- Error tak terduga ditangkap sehingga program tidak langsung tertutup

---

## 🖼️ Cuplikan Tampilan

```
================================================================
                      WARUNG MAKAN SANRIO
                Enak, murah, bikin nambah terus!
----------------------------------------------------------------
                          MENU USER
================================================================
? Mau ngapain, Kak?:
 > Lihat Daftar Menu
   Cari Menu
   Pesan & Bayar
   << Logout
```

Contoh tabel menu:

```
┌────┬────────────────┬──────────┬───────────┬──────┬──────────┐
│ No │ Nama Menu      │ Kategori │     Harga │ Stok │ Status   │
├────┼────────────────┼──────────┼───────────┼──────┼──────────┤
│  1 │ Nasi Goreng    │ Makanan  │ Rp 15.000 │   20 │ Tersedia │
│  5 │ Jus Alpukat    │ Minuman  │ Rp 12.000 │    3 │ Menipis  │
│  7 │ Pisang Coklat  │ Dessert  │  Rp 8.000 │    0 │ Habis    │
└────┴────────────────┴──────────┴───────────┴──────┴──────────┘
```

> Status stok diberi warna: hijau (Tersedia), kuning (Menipis), merah (Habis).

---

## 📏 Aturan Sistem

**Diskon otomatis** (dihitung dari subtotal)

| Subtotal belanja | Diskon |
|------------------|--------|
| ≥ Rp 100.000     | 10%    |
| ≥ Rp 50.000      | 5%     |
| di bawah itu     | tidak ada |

**Status stok**

| Stok | Status |
|------|--------|
| 0 | Habis |
| 1 sampai 5 | Menipis |
| lebih dari 5 | Tersedia |

**Pembayaran**
- Tipe pesanan: *Makan di tempat* atau *Bawa pulang*
- Metode bayar: *Tunai*, *QRIS*, atau *Transfer*
- Tunai: tersedia pilihan uang cepat (uang pas dan pembulatan) atau ketik nominal sendiri
- QRIS dan Transfer dianggap bayar pas
- Nomor transaksi berformat `TRX001`, `TRX002`, dan seterusnya

**Aturan input menu:** nama 2 sampai 30 huruf dan tidak boleh kembar, harga minimal Rp 1, stok minimal 0.

**Data awal:** 8 menu bawaan (Nasi Goreng, Mie Ayam, Ayam Geprek, Es Teh Manis, Jus Alpukat, Kentang Goreng, Pisang Coklat, Es Krim Vanila) dengan kategori Makanan, Minuman, Snack, dan Dessert.

---

## 📁 Struktur Proyek

```
APD-Sistem-Penjualan-Makanan/
├── main.py            # titik masuk: login, menu sesuai peran, loop utama
├── alat.py            # tampilan, warna, format rupiah, input dan validasi
├── data_menu.py       # data menu, tambah/ubah/hapus, pencarian, pengurutan
├── transaksi.py       # keranjang, diskon, pembayaran, struk
├── laporan.py         # ringkasan, riwayat, menu terlaris, laporan stok
├── requirements.txt   # daftar library
└── README.md
```

| Modul | Tanggung jawab |
|-------|----------------|
| `main.py` | Login, pembagian menu Admin/User, menjalankan fitur secara aman |
| `alat.py` | Fungsi bantu yang dipakai semua modul (tabel, warna, input, validasi) |
| `data_menu.py` | Mengelola data menu serta algoritma **searching** dan **sorting** |
| `transaksi.py` | Alur pemesanan dari keranjang sampai struk |
| `laporan.py` | Perhitungan dan tampilan laporan penjualan |

---

## 🚀 Cara Menjalankan

**Persyaratan:** Python 3.8 atau lebih baru, serta library [`inquirer`](https://pypi.org/project/inquirer/) dan [`prettytable`](https://pypi.org/project/prettytable/).

```bash
# 1. Clone repositori
git clone https://github.com/sallssb/APD-Sistem-Penjualan-Makanan.git
cd APD-Sistem-Penjualan-Makanan

# 2. (Opsional) buat virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # macOS / Linux

# 3. Pasang library
pip install -r requirements.txt

# 4. Jalankan
python main.py
```

> 💡 Jalankan di terminal sungguhan (CMD, PowerShell, Terminal, atau terminal VS Code). Pilihan menu memakai tombol panah ↑ ↓ lalu Enter.

**Akun demo**

| Peran | Username | Password |
|-------|----------|----------|
| Admin | `admin` | `admin123` |
| User | `user` | `user123` |

---

## 🧭 Panduan Penggunaan

**Sebagai User: memesan makanan**
1. Login memakai akun `user`.
2. Pilih **Pesan & Bayar**, lalu **Tambah pesanan** dan pilih menu serta jumlah porsi.
3. Ubah jumlah atau batalkan satu menu kalau perlu. Ajakan diskon muncul kalau belanja hampir mencapai batas diskon.
4. Pilih **Lanjut ke pembayaran**, tentukan tipe pesanan dan metode bayar.
5. Konfirmasi, lalu struk tercetak dan stok otomatis berkurang.

**Sebagai Admin: mengelola menu dan melihat laporan**
1. Login memakai akun `admin`.
2. Gunakan **Tambah Menu**, **Ubah Menu**, atau **Hapus Menu** untuk mengatur daftar menu.
3. Buka **Laporan Penjualan** untuk melihat ringkasan, riwayat, menu terlaris, dan stok.

**Alur program**

```
Selamat Datang
   └── Login
        ├── User  → Lihat / Cari Menu / Pesan & Bayar → Keranjang → Pembayaran → Struk
        └── Admin → Lihat / Tambah / Ubah / Hapus / Cari Menu / Laporan Penjualan
```

---

## 🧠 Konsep Python yang Diterapkan

| Konsep | Penerapan |
|--------|-----------|
| Variabel dan tipe data | `int` (harga, stok), `float` (persen diskon, rata-rata belanja), `str` (nama menu), `bool` (hasil `proses_bayar`) |
| Operator | Aritmatika (subtotal, diskon, kembalian), perbandingan, logika, assignment |
| Percabangan | `if / elif / else` di seluruh modul |
| Perulangan | `for` dan `while` (loop menu, penjumlahan transaksi, sorting) |
| String | `.strip()`, `.lower()`, `.title()`, `.replace()`, `.center()`, f-string |
| List | `riwayat_transaksi`, hasil pencarian |
| Tuple | `daftar_kategori`, `aturan_diskon`, `metode_bayar` |
| Dictionary | `daftar_menu`, `akun`, `keranjang` |
| Set | cek nama menu kembar, pilihan uang tunai, menu yang belum laku |
| Struktur bertingkat | `daftar_menu` (dict berisi dict) dan `riwayat_transaksi` (list berisi dict berisi list dict) |
| Function | Puluhan fungsi dengan parameter dan `return` |
| Searching | `cari_kata_kunci` di `data_menu.py` |
| Sorting | `urutkan_data` di `data_menu.py` |
| Error handling | `try / except` di `jalankan_aman`, validasi di `minta_angka` dan `minta_teks` |

---
