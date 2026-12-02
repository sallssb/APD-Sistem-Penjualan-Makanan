# transaksi.py : keranjang pesanan, diskon, pembayaran, dan struk
from datetime import datetime

from alat import (
    tampilkan_judul, bersihkan_layar, cetak_tabel, format_rupiah,
    pilih_menu, tanya_ya_tidak, minta_angka, tunggu_enter,
    pesan_sukses, pesan_gagal, pesan_info, pesan_peringatan,
    hijau, tebal,
)
from data_menu import pilih_kode_menu

# aturan diskon: (minimal belanja, persen), dicek dari yang terbesar
aturan_diskon = ((100000, 10.0), (50000, 5.0))
tipe_pesanan = ("Makan di tempat", "Bawa pulang")
metode_bayar = ("Tunai", "QRIS", "Transfer")
kelipatan_uang = (5000, 10000, 50000, 100000)


def buat_daftar_item(daftar_menu, keranjang):
    # keranjang : {nomor menu: jumlah}. Diubah jadi daftar item lengkap dengan harga dan subtotal.
    daftar_item = []
    for kode, jumlah in keranjang.items():
        info = daftar_menu[kode]
        daftar_item.append({
            "kode": kode,
            "nama": info["nama"],
            "harga": info["harga"],
            "jumlah": jumlah,
            "subtotal": info["harga"] * jumlah,
        })
    return daftar_item


def hitung_subtotal(daftar_item):
    total = 0
    for item in daftar_item:
        total += item["subtotal"]
    return total


def hitung_diskon(subtotal):
    # hasil : (persen diskon, potongan dalam rupiah)
    for minimal, persen in aturan_diskon:
        if subtotal >= minimal:
            return persen, round(subtotal * persen / 100)
    return 0.0, 0


def ajakan_diskon(subtotal):
    # kalimat ajakan supaya pembeli menambah belanja demi diskon berikutnya
    for minimal, persen in sorted(aturan_diskon):
        if subtotal < minimal:
            return f"Tambah {format_rupiah(minimal - subtotal)} lagi, dapat diskon {persen:g}%!"
    return None


def buat_pilihan_uang(total):
    # pilihan uang tunai: uang pas + pembulatan ke atas ke kelipatan 5rb, 10rb, 50rb, 100rb
    # (set dipakai supaya pilihan yang sama tidak muncul dua kali)
    pilihan = {total}
    for kelipatan in kelipatan_uang:
        pembulatan = -(-total // kelipatan) * kelipatan
        pilihan.add(pembulatan)
    return sorted(pilihan)


def tampilkan_keranjang(daftar_item):
    baris = []
    for nomor, item in enumerate(daftar_item, start=1):
        baris.append([nomor, item["nama"],
                      format_rupiah(item["harga"]), item["jumlah"],
                      format_rupiah(item["subtotal"])])
    cetak_tabel("Pesanan",
                ["No", "Nama Menu", "Harga", "Jumlah", "Subtotal"],
                baris, kolom_kanan=("No", "Harga", "Jumlah", "Subtotal"))
    subtotal = hitung_subtotal(daftar_item)
    print(f"Subtotal : {format_rupiah(subtotal)}")
    ajakan = ajakan_diskon(subtotal)
    if ajakan:
        pesan_info(ajakan)
    print()


def cetak_struk(trx):
    bersihkan_layar()
    tampilkan_judul("Struk Pembelian")
    print(f"No. Transaksi : {trx['id']}")
    print(f"Waktu         : {trx['waktu']}")
    print(f"Tipe Pesanan  : {trx['tipe']}")
    print(f"Pembayaran    : {trx['metode']}\n")

    baris = []
    for nomor, item in enumerate(trx["items"], start=1):
        baris.append([nomor, item["nama"], item["jumlah"],
                      format_rupiah(item["harga"]), format_rupiah(item["subtotal"])])
    cetak_tabel(f"Rincian {trx['id']}",
                ["No", "Menu", "Jumlah", "Harga", "Subtotal"],
                baris, kolom_kanan=("No", "Jumlah", "Harga", "Subtotal"))

    ringkasan = [
        ["Subtotal", format_rupiah(trx["subtotal"])],
        [f"Diskon ({trx['diskon_persen']:g}%)", "- " + format_rupiah(trx["diskon"])],
        ["TOTAL", format_rupiah(trx["total"])],
        ["Bayar", format_rupiah(trx["bayar"])],
        ["Kembalian", format_rupiah(trx["kembalian"])],
    ]
    cetak_tabel("Ringkasan Pembayaran", ["Keterangan", "Jumlah"],
                ringkasan, kolom_kanan=("Jumlah",))
    print(hijau("Makasih ya, Kak! Selamat menikmati, sering-sering mampir lagi."))
    print()


# ---------- mengelola keranjang ----------
def tambah_ke_keranjang(daftar_menu, keranjang):
    # hanya menu yang masih ada sisa stok (stok dikurangi jumlah yang sudah di keranjang)
    menu_tersedia = {}
    for kode, info in daftar_menu.items():
        sisa = info["stok"] - keranjang.get(kode, 0)
        if sisa > 0:
            menu_tersedia[kode] = {**info, "stok": sisa}

    if not menu_tersedia:
        pesan_peringatan("Semua menu sudah habis atau sudah masuk pesanan semua, Kak.")
        tunggu_enter()
        return

    kode = pilih_kode_menu(menu_tersedia, "Mau pesan yang mana?")
    if kode is None:
        return

    nama = daftar_menu[kode]["nama"]
    sisa = menu_tersedia[kode]["stok"]
    print()
    jumlah = minta_angka(f"Berapa porsi '{nama}'? (1-{sisa})", minimal=1, maksimal=sisa)
    if jumlah is None:
        return
    keranjang[kode] = keranjang.get(kode, 0) + jumlah
    pesan_sukses(f"{nama} masuk pesanan.")
    tunggu_enter()


def pilih_item_keranjang(daftar_menu, keranjang, pertanyaan):
    pilihan = [(f"{daftar_menu[kode]['nama']} x{jumlah}", kode)
               for kode, jumlah in keranjang.items()]
    return pilih_menu(pertanyaan, pilihan, "Batal")


def ubah_jumlah_keranjang(daftar_menu, keranjang):
    kode = pilih_item_keranjang(daftar_menu, keranjang, "Jumlah menu mana yang mau diganti?")
    if kode is None:
        return
    stok = daftar_menu[kode]["stok"]
    print()
    jumlah = minta_angka(f"Jumlah baru '{daftar_menu[kode]['nama']}' (1-{stok})",
                         minimal=1, maksimal=stok, bawaan=keranjang[kode])
    if jumlah is None:
        return
    keranjang[kode] = jumlah
    pesan_sukses("Jumlah pesanan sudah diganti.")
    tunggu_enter()


def hapus_dari_keranjang(daftar_menu, keranjang):
    kode = pilih_item_keranjang(daftar_menu, keranjang, "Menu mana yang mau dibatalin?")
    if kode is None:
        return
    nama = daftar_menu[kode]["nama"]
    del keranjang[kode]
    pesan_info(f"{nama} dikeluarkan dari pesanan.", spasi=True)
    tunggu_enter()


# ---------- pembayaran ----------
def cek_stok_cukup(daftar_menu, keranjang):
    # hasil : daftar masalah (kosong berarti semua aman)
    masalah = []
    for kode, jumlah in keranjang.items():
        if kode not in daftar_menu:
            masalah.append(f"menu nomor {kode} sudah tidak ada di daftar menu")
        elif daftar_menu[kode]["stok"] < jumlah:
            masalah.append(f"{daftar_menu[kode]['nama']} stoknya tinggal "
                           f"{daftar_menu[kode]['stok']}")
    return masalah


def proses_bayar(daftar_menu, keranjang, riwayat_transaksi):
    # hasil True kalau pembayaran selesai, False kalau gagal atau dibatalkan
    # stok dicek lagi tepat sebelum bayar, jaga-jaga kalau stok berubah
    masalah = cek_stok_cukup(daftar_menu, keranjang)
    if masalah:
        pesan_gagal("Waduh, stok berubah: " + "; ".join(masalah) + ".")
        pesan_info("Silakan ubah pesanan dulu ya, Kak.")
        tunggu_enter()
        return False

    # hitung subtotal, diskon, dan total
    daftar_item = buat_daftar_item(daftar_menu, keranjang)
    subtotal = hitung_subtotal(daftar_item)
    persen, potongan = hitung_diskon(subtotal)
    total = subtotal - potongan

    bersihkan_layar()
    tampilkan_judul("Pembayaran")
    tampilkan_keranjang(daftar_item)
    print(f"Diskon ({persen:g}%) : - {format_rupiah(potongan)}")
    print(tebal(f"TOTAL BAYAR  : {format_rupiah(total)}") + "\n")

    tipe = pilih_menu("Makan di sini atau dibungkus?", list(tipe_pesanan), "Batal")
    if tipe is None:
        return False
    print()

    metode = pilih_menu("Bayarnya pakai apa?", list(metode_bayar), "Batal")
    if metode is None:
        return False
    print()

    # tunai : pilih nominal uang yang diterima. QRIS/Transfer : dianggap bayar pas.
    if metode == "Tunai":
        pilihan = [(format_rupiah(n) + (" (uang pas)" if n == total else ""), n)
                   for n in buat_pilihan_uang(total)]
        pilihan.append(("Nominal lain (ketik sendiri)", "lain"))
        bayar = pilih_menu("Uang yang dibayarkan berapa?", pilihan, "Batal")
        if bayar is None:
            return False
        if bayar == "lain":
            print()
            bayar = minta_angka(f"Uang dibayarkan (minimal {format_rupiah(total)})",
                                minimal=total)
            if bayar is None:
                return False
    else:
        bayar = total
    print()

    if not tanya_ya_tidak("Pesanan sudah benar? Proses sekarang?"):
        return False

    # transaksi disetujui: kurangi stok lalu catat ke riwayat
    for item in daftar_item:
        daftar_menu[item["kode"]]["stok"] -= item["jumlah"]

    trx = {
        "id": f"TRX{len(riwayat_transaksi) + 1:03d}",
        "waktu": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
        "tipe": tipe,
        "metode": metode,
        "items": daftar_item,
        "subtotal": subtotal,
        "diskon_persen": persen,
        "diskon": potongan,
        "total": total,
        "bayar": bayar,
        "kembalian": bayar - total,
    }
    riwayat_transaksi.append(trx)
    cetak_struk(trx)
    return True


def menu_transaksi(daftar_menu, riwayat_transaksi):
    if not daftar_menu:
        pesan_info("Menu masih kosong, belum ada yang bisa dipesan.", spasi=True)
        tunggu_enter()
        return

    keranjang = {}  # {nomor menu: jumlah}
    while True:
        bersihkan_layar()
        tampilkan_judul("Pesan & Bayar")
        if keranjang:
            tampilkan_keranjang(buat_daftar_item(daftar_menu, keranjang))
        else:
            pesan_info("Pesanan masih kosong. Mau pesan apa, Kak?")
            print()

        # pilihan ubah/hapus/bayar baru muncul kalau keranjang sudah ada isinya
        aksi = [("Tambah pesanan", "tambah")]
        if keranjang:
            aksi += [("Ganti jumlah", "ubah"), ("Batalin satu menu", "hapus"),
                     ("Lanjut ke pembayaran", "bayar")]

        pilihan = pilih_menu("Mau ngapain, Kak?", aksi, "Batalkan semua & keluar")
        print()
        if pilihan is None:
            if keranjang and not tanya_ya_tidak(
                    "Pesanan belum dibayar lho. Yakin dibatalkan?", bawaan_ya=False):
                continue
            return
        elif pilihan == "tambah":
            tambah_ke_keranjang(daftar_menu, keranjang)
        elif pilihan == "ubah":
            ubah_jumlah_keranjang(daftar_menu, keranjang)
        elif pilihan == "hapus":
            hapus_dari_keranjang(daftar_menu, keranjang)
        elif pilihan == "bayar":
            if proses_bayar(daftar_menu, keranjang, riwayat_transaksi):
                tunggu_enter()
                return