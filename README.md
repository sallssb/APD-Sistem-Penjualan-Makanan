# 🍜 Warung Makan Sanrio

Aplikasi penjualan makanan berbasis **terminal** yang dibuat dengan Python.
Punya dua peran (**Admin** dan **User**), pengelolaan menu, transaksi dengan diskon dan struk, serta laporan penjualan.

> Proyek UAS Algoritma dan Pemrograman Dasar.

---

## ✨ Fitur

**User**
- Lihat, cari, dan urutkan menu (nama, harga, stok)
- Pesan & bayar: keranjang, tipe pesanan, metode bayar (Tunai, QRIS, Transfer), diskon otomatis, kembalian, dan struk

**Admin**
- Semua fitur lihat dan cari menu
- Tambah, ubah, dan hapus menu
- Laporan: ringkasan penjualan, riwayat transaksi, menu terlaris, dan stok

**Lainnya**
- Login dengan batas 3 kali percobaan
- Semua input divalidasi, ketik `batal` atau tekan `Ctrl+C` untuk membatalkan isian
- Stok dicek ulang saat pembayaran

## 💸 Aturan Diskon

| Subtotal belanja | Diskon |
|------------------|--------|
| ≥ Rp 100.000     | 10%    |
| ≥ Rp 50.000      | 5%     |

## 📁 Struktur Proyek

```
warung-sanrio/
├── main.py            # login, menu per peran, loop utama
├── alat.py            # tampilan, warna, format rupiah, input & validasi
├── data_menu.py       # data menu, CRUD, pencarian, pengurutan
├── transaksi.py       # keranjang, diskon, pembayaran, struk
├── laporan.py         # laporan penjualan
├── requirements.txt
└── tanpa_inquirer/    # versi cadangan tanpa library luar (input() dan print() biasa)
```

## 🚀 Cara Menjalankan

Butuh Python 3.8 atau lebih baru.

```bash
git clone https://github.com/sallssb/APD-Sistem-Penjualan-Makanan.git
cd APD-Sistem-Penjualan-Makanan
pip install -r requirements.txt
python main.py
```

Menu dipilih dengan tombol panah ↑ ↓ lalu Enter.

### Versi tanpa library luar

Kalau tidak mau memasang library, jalankan versi cadangan. Fiturnya sama, hanya pilihan menu diketik berupa nomor.

```bash
python tanpa_inquirer/main.py
```

## 🔑 Akun Demo

| Peran | Username | Password   |
|-------|----------|------------|
| Admin | `admin`  | `admin123` |
| User  | `user`   | `user123`  |

## 🧠 Konsep yang Dipakai

- Struktur data: `list`, `tuple`, `dict` (bertingkat), `set`
- Percabangan, perulangan, dan fungsi
- **Searching**: pencarian linear berdasarkan nama atau nomor menu
- **Sorting**: Selection Sort buatan sendiri
- Validasi input dan error handling (`try/except`)

## 📝 Catatan

Data disimpan di memori, jadi menu dan riwayat transaksi kembali ke awal setiap program dijalankan ulang.
