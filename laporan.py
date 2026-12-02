# laporan.py : laporan penjualan (ringkasan, riwayat, menu terlaris, stok)
from alat import (
    tampilkan_judul, bersihkan_layar, cetak_tabel, format_rupiah,
    pilih_menu, tunggu_enter, pesan_info,
)
from data_menu import status_berwarna, urutkan_data


def hitung_ringkasan(riwayat_transaksi):
    # menjumlahkan pendapatan, diskon, dan porsi dari semua transaksi
    total_pendapatan = 0
    total_diskon = 0
    total_porsi = 0
    for trx in riwayat_transaksi:
        total_pendapatan += trx["total"]
        total_diskon += trx["diskon"]
        for item in trx["items"]:
            total_porsi += item["jumlah"]

    # cek dulu supaya tidak terjadi pembagian dengan nol
    jumlah_transaksi = len(riwayat_transaksi)
    if jumlah_transaksi > 0:
        rata_rata_belanja = total_pendapatan / jumlah_transaksi
        rata_rata_porsi = total_porsi / jumlah_transaksi
    else:
        rata_rata_belanja = 0.0
        rata_rata_porsi = 0.0

    return {
        "jumlah_transaksi": jumlah_transaksi,
        "pendapatan": total_pendapatan,
        "diskon": total_diskon,
        "porsi_terjual": total_porsi,
        "rata_rata_belanja": rata_rata_belanja,
        "rata_rata_porsi": rata_rata_porsi,
    }


def hitung_penjualan_per_menu(riwayat_transaksi):
    # hasil : {nomor menu: {"nama", "jumlah" terjual, "omzet"}}
    hasil = {}
    for trx in riwayat_transaksi:
        for item in trx["items"]:
            kode = item["kode"]
            if kode not in hasil:
                hasil[kode] = {"nama": item["nama"], "jumlah": 0, "omzet": 0}
            hasil[kode]["jumlah"] += item["jumlah"]
            hasil[kode]["omzet"] += item["subtotal"]
    return hasil


def hitung_per_metode(riwayat_transaksi):
    # hasil : {metode bayar: {"jumlah" transaksi, "total" uang}}
    hasil = {}
    for trx in riwayat_transaksi:
        if trx["metode"] not in hasil:
            hasil[trx["metode"]] = {"jumlah": 0, "total": 0}
        hasil[trx["metode"]]["jumlah"] += 1
        hasil[trx["metode"]]["total"] += trx["total"]
    return hasil


def tampilkan_ringkasan(riwayat_transaksi):
    r = hitung_ringkasan(riwayat_transaksi)
    baris = [
        ["Jumlah transaksi", r["jumlah_transaksi"]],
        ["Total porsi terjual", r["porsi_terjual"]],
        ["Total diskon diberikan", format_rupiah(r["diskon"])],
        ["Total pendapatan", format_rupiah(r["pendapatan"])],
        ["Rata-rata belanja per transaksi", format_rupiah(round(r["rata_rata_belanja"]))],
        ["Rata-rata porsi per transaksi", f"{r['rata_rata_porsi']:.1f}"],
    ]
    cetak_tabel("Ringkasan Penjualan", ["Keterangan", "Nilai"],
                baris, kolom_kanan=("Nilai",))

    baris = [[metode, data["jumlah"], format_rupiah(data["total"])]
             for metode, data in hitung_per_metode(riwayat_transaksi).items()]
    cetak_tabel("Pendapatan per Metode Bayar", ["Metode", "Transaksi", "Total"],
                baris, kolom_kanan=("Transaksi", "Total"))


def tampilkan_riwayat(riwayat_transaksi):
    baris = []
    for trx in riwayat_transaksi:
        jumlah_porsi = sum(item["jumlah"] for item in trx["items"])
        baris.append([trx["id"], trx["waktu"], trx["tipe"], trx["metode"],
                      jumlah_porsi, format_rupiah(trx["diskon"]),
                      format_rupiah(trx["total"])])
    cetak_tabel("Riwayat Transaksi",
                ["ID", "Waktu", "Tipe", "Metode", "Porsi", "Diskon", "Total"],
                baris, kolom_kanan=("Porsi", "Diskon", "Total"))


def tampilkan_terlaris(daftar_menu, riwayat_transaksi):
    per_menu = hitung_penjualan_per_menu(riwayat_transaksi)
    # urutkan dari yang paling banyak terjual, pakai selection sort yang sama dengan menu
    urut = urutkan_data(list(per_menu.items()), "jumlah", dari_besar=True)
    baris = []
    for peringkat, (kode, data) in enumerate(urut, start=1):
        baris.append([peringkat, kode, data["nama"], data["jumlah"],
                      format_rupiah(data["omzet"])])
    cetak_tabel("Menu Paling Laris", ["#", "No Menu", "Nama Menu", "Terjual", "Omzet"],
                baris, kolom_kanan=("#", "No Menu", "Terjual", "Omzet"))

    # selisih dua set: menu yang ada di daftar tapi belum pernah terjual
    belum_laku = set(daftar_menu.keys()) - set(per_menu.keys())
    if belum_laku:
        nama = ", ".join(daftar_menu[k]["nama"] for k in sorted(belum_laku))
        print(f"Belum pernah laku: {nama}\n")


def tampilkan_stok(daftar_menu):
    if not daftar_menu:
        pesan_info("Daftar menu masih kosong, belum ada stok yang bisa dilaporkan.")
        return
    baris = []
    for kode, info in daftar_menu.items():
        baris.append([kode, info["nama"], info["stok"], status_berwarna(info["stok"])])
    cetak_tabel("Laporan Stok", ["No", "Nama Menu", "Stok", "Status"],
                baris, kolom_kanan=("No", "Stok"))


def menu_laporan(daftar_menu, riwayat_transaksi):
    while True:
        bersihkan_layar()
        tampilkan_judul("Laporan Penjualan")
        jenis = pilih_menu("Mau lihat laporan yang mana?", [
            ("Ringkasan penjualan", "ringkasan"),
            ("Riwayat transaksi", "riwayat"),
            ("Menu paling laris", "terlaris"),
            ("Laporan stok", "stok"),
        ], "Kembali")
        if jenis is None:
            return

        bersihkan_layar()
        tampilkan_judul("Laporan Penjualan")
        print()
        # laporan stok tidak butuh transaksi, jadi tetap boleh dilihat walau belum ada penjualan
        if jenis != "stok" and not riwayat_transaksi:
            pesan_info("Belum ada transaksi, Kak. Sepi dulu nih.")
        elif jenis == "ringkasan":
            tampilkan_ringkasan(riwayat_transaksi)
        elif jenis == "riwayat":
            tampilkan_riwayat(riwayat_transaksi)
        elif jenis == "terlaris":
            tampilkan_terlaris(daftar_menu, riwayat_transaksi)
        elif jenis == "stok":
            tampilkan_stok(daftar_menu)
        tunggu_enter()