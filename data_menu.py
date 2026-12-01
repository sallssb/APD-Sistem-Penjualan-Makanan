from alat import (
    tampilkan_judul, bersihkan_layar, cetak_tabel, format_rupiah,
    pilih_menu, tanya_ya_tidak, minta_teks, minta_angka, tunggu_enter,
    petunjuk_batal, pesan_sukses, pesan_gagal, pesan_info, pesan_peringatan,
    hijau, kuning, merah,
    cek_kode_baru, cek_nama_baru, cek_tidak_kosong,
)

daftar_kategori = ("Makanan", "Minuman", "Snack", "Dessert")   
batas_stok_menipis = 5
rentang_harga = (
    ("Murah (di bawah Rp 10.000)", 0, 9999),
    ("Sedang (Rp 10.000 - Rp 20.000)", 10000, 20000),
    ("Mahal (di atas Rp 20.000)", 20001, 1_000_000_000),
)
kolom_menu = ["No", "Kode", "Nama Menu", "Kategori", "Harga", "Stok", "Status"]


def buat_data_awal():
    return {
        "M001": {"nama": "Nasi Goreng", "kategori": "Makanan", "harga": 15000, "stok": 20},
        "M002": {"nama": "Mie Ayam", "kategori": "Makanan", "harga": 13000, "stok": 15},
        "M003": {"nama": "Ayam Geprek", "kategori": "Makanan", "harga": 18000, "stok": 12},
        "M004": {"nama": "Es Teh Manis", "kategori": "Minuman", "harga": 5000, "stok": 40},
        "M005": {"nama": "Jus Alpukat", "kategori": "Minuman", "harga": 12000, "stok": 3},
        "M006": {"nama": "Kentang Goreng", "kategori": "Snack", "harga": 10000, "stok": 25},
        "M007": {"nama": "Pisang Coklat", "kategori": "Dessert", "harga": 8000, "stok": 0},
        "M008": {"nama": "Es Krim Vanila", "kategori": "Dessert", "harga": 9000, "stok": 18},
    }


def status_stok(stok):
    if stok <= 0:
        return "Habis"
    elif stok <= batas_stok_menipis:
        return "Menipis"
    return "Tersedia"


def status_berwarna(stok):
    status = status_stok(stok)
    if status == "Habis":
        return merah(status)
    if status == "Menipis":
        return kuning(status)
    return hijau(status)


def tampilkan_tabel_menu(data, judul="Daftar Menu"):
    baris = []
    for nomor, (kode, info) in enumerate(data, start=1):
        baris.append([
            nomor, kode, info["nama"], info["kategori"],
            format_rupiah(info["harga"]), info["stok"], status_berwarna(info["stok"]),
        ])
    cetak_tabel(judul, kolom_menu, baris, kolom_kanan=("No", "Harga", "Stok"))


def pilih_kode_menu(daftar_menu, pertanyaan):
    if not daftar_menu:
        return None
    nama_terpanjang = max(len(info["nama"]) for info in daftar_menu.values())
    pilihan = []
    for kode, info in daftar_menu.items():
        stok = f"stok {info['stok']}" if info["stok"] > 0 else "habis"
        label = (f"{kode} | {info['nama']:<{nama_terpanjang}} | "
                 f"{format_rupiah(info['harga']):>10} | {stok}")
        pilihan.append((label, kode))
    return pilih_menu(pertanyaan, pilihan, label_kembali="Batal")


def menu_masih_kosong():
    pesan_info("Daftar menu masih kosong nih, Kak. Tambah dulu yuk!", spasi=True)
    tunggu_enter()


def tambah_menu(daftar_menu):
    bersihkan_layar()
    tampilkan_judul("Tambah Menu Baru")
    petunjuk_batal()

    kode = minta_teks("Kode menu (contoh: M009)", cek_kode_baru(daftar_menu))
    if kode is None:
        return
    kode = kode.upper()

    nama = minta_teks("Nama menu", cek_nama_baru(daftar_menu))
    if nama is None:
        return
    nama = nama.title()

    kategori = pilih_menu("Masuk kategori apa?", list(daftar_kategori), "Batal")
    if kategori is None:
        return

    harga = minta_angka("Harga per porsi (Rp)", minimal=1)
    if harga is None:
        return

    stok = minta_angka("Stok awal (porsi)", minimal=0)
    if stok is None:
        return

    daftar_menu[kode] = {"nama": nama, "kategori": kategori, "harga": harga, "stok": stok}
    pesan_sukses(f"Siap! '{nama}' sudah masuk daftar menu.")
    print()
    tampilkan_tabel_menu([(kode, daftar_menu[kode])], "Menu Baru")
    tunggu_enter()


def lihat_menu(daftar_menu):
    bersihkan_layar()
    tampilkan_judul("Daftar Menu")
    if not daftar_menu:
        menu_masih_kosong()
        return

    tampilkan_tabel_menu(list(daftar_menu.items()))
    total_stok = sum(info["stok"] for info in daftar_menu.values())
    jumlah_menipis = sum(1 for info in daftar_menu.values()
                         if status_stok(info["stok"]) == "Menipis")
    jumlah_habis = sum(1 for info in daftar_menu.values()
                       if status_stok(info["stok"]) == "Habis")
    print(f"Jumlah jenis menu : {len(daftar_menu)}")
    print(f"Total stok        : {total_stok} porsi")
    if jumlah_menipis:
        pesan_peringatan(f"{jumlah_menipis} menu stoknya mulai menipis.", spasi=False)
    if jumlah_habis:
        pesan_peringatan(f"{jumlah_habis} menu lagi habis.", spasi=False)
    tunggu_enter()


def ubah_menu(daftar_menu):
    bersihkan_layar()
    tampilkan_judul("Ubah Data Menu")
    if not daftar_menu:
        menu_masih_kosong()
        return

    kode = pilih_kode_menu(daftar_menu, "Menu mana yang mau diubah?")
    if kode is None:
        return
    info = daftar_menu[kode]
    print()

    bagian = pilih_menu(f"Bagian mana dari '{info['nama']}' yang diubah?", [
        ("Nama", "nama"), ("Harga", "harga"), ("Stok", "stok"), ("Kategori", "kategori"),
    ], "Batal")
    if bagian is None:
        return
    print()
    petunjuk_batal()

    if bagian == "nama":
        menu_lain = {k: v for k, v in daftar_menu.items() if k != kode}
        nama_baru = minta_teks("Nama baru", cek_nama_baru(menu_lain), bawaan=info["nama"])
        if nama_baru is None:
            return
        info["nama"] = nama_baru.title()

    elif bagian == "harga":
        harga_baru = minta_angka(f"Harga baru (sekarang {format_rupiah(info['harga'])})",
                                 minimal=1, bawaan=info["harga"])
        if harga_baru is None:
            return
        info["harga"] = harga_baru

    elif bagian == "stok":
        cara = pilih_menu(f"Stok sekarang {info['stok']}. Mau diapakan?", [
            ("Tambah stok (barang baru datang)", "tambah"),
            ("Kurangi stok (rusak / kepakai)", "kurang"),
            ("Tulis jumlah stok yang baru", "atur"),
        ], "Batal")
        if cara is None:
            return
        print()
        if cara == "tambah":
            jumlah = minta_angka("Tambah berapa porsi?", minimal=1)
            if jumlah is None:
                return
            info["stok"] += jumlah
        elif cara == "kurang":
            if info["stok"] <= 0:
                pesan_gagal("Stok sudah kosong, nggak bisa dikurangi lagi.")
                tunggu_enter()
                return
            jumlah = minta_angka(f"Kurangi berapa porsi? (maksimal {info['stok']})",
                                 minimal=1, maksimal=info["stok"])
            if jumlah is None:
                return
            info["stok"] -= jumlah
        else:
            jumlah = minta_angka("Stok baru (porsi)", minimal=0, bawaan=info["stok"])
            if jumlah is None:
                return
            info["stok"] = jumlah

    elif bagian == "kategori":
        kategori_baru = pilih_menu(f"Kategori sekarang {info['kategori']}. Pindah ke",
                                   list(daftar_kategori), "Batal")
        if kategori_baru is None:
            return
        info["kategori"] = kategori_baru

    pesan_sukses(f"Beres! Data '{info['nama']}' sudah diperbarui.")
    print()
    tampilkan_tabel_menu([(kode, info)], "Data Setelah Diubah")
    tunggu_enter()


def hapus_menu(daftar_menu):
    bersihkan_layar()
    tampilkan_judul("Hapus Menu")
    if not daftar_menu:
        menu_masih_kosong()
        return

    kode = pilih_kode_menu(daftar_menu, "Menu mana yang mau dihapus?")
    if kode is None:
        return

    nama = daftar_menu[kode]["nama"]
    print()
    if tanya_ya_tidak(f"Yakin mau hapus '{nama}' dari daftar?", bawaan_ya=False):
        del daftar_menu[kode]
        pesan_sukses(f"'{nama}' sudah dihapus dari daftar.")
    else:
        pesan_info("Oke, nggak jadi dihapus.", spasi=True)
    tunggu_enter()


def cari_kata_kunci(daftar_menu, kata):
    kata = kata.lower()
    hasil = []
    for kode, info in daftar_menu.items():
        if kata in kode.lower() or kata in info["nama"].lower():
            hasil.append((kode, info))
    return hasil


def cari_kategori(daftar_menu, kategori):
    hasil = []
    for kode, info in daftar_menu.items():
        if info["kategori"] == kategori:
            hasil.append((kode, info))
    return hasil


def cari_harga(daftar_menu, harga_min, harga_maks):
    hasil = []
    for kode, info in daftar_menu.items():
        if harga_min <= info["harga"] <= harga_maks:
            hasil.append((kode, info))
    return hasil


def cari_status(daftar_menu, status):
    hasil = []
    for kode, info in daftar_menu.items():
        if status_stok(info["stok"]) == status:
            hasil.append((kode, info))
    return hasil


def cari_huruf_awal(daftar_menu, huruf):
    hasil = []
    for kode, info in daftar_menu.items():
        if info["nama"].upper().startswith(huruf):
            hasil.append((kode, info))
    return hasil


def cari_menu(daftar_menu):
    bersihkan_layar()
    tampilkan_judul("Cari Menu")
    if not daftar_menu:
        menu_masih_kosong()
        return

    cara = pilih_menu("Mau cari lewat apa?", [
        ("Ketik nama atau kode", "kata"),
        ("Huruf awal nama", "huruf"),
        ("Kategori", "kategori"),
        ("Rentang harga", "harga"),
        ("Status stok", "status"),
    ], "Batal")
    if cara is None:
        return
    print()

    hasil = []
    judul = "Hasil Pencarian"

    if cara == "kata":
        petunjuk_batal()
        kata = minta_teks("Ketik nama atau kode menu", cek_tidak_kosong("Kata kunci"))
        if kata is None:
            return
        hasil = cari_kata_kunci(daftar_menu, kata)
        judul = f"Hasil Pencarian - '{kata}'"

    elif cara == "huruf":
        daftar_huruf = sorted({info["nama"][0].upper() for info in daftar_menu.values()})
        huruf = pilih_menu("Huruf awalnya apa?", daftar_huruf, "Batal")
        if huruf is None:
            return
        hasil = cari_huruf_awal(daftar_menu, huruf)
        judul = f"Hasil Pencarian - Huruf Awal '{huruf}'"

    elif cara == "kategori":
        kategori = pilih_menu("Kategori apa?", list(daftar_kategori), "Batal")
        if kategori is None:
            return
        hasil = cari_kategori(daftar_menu, kategori)
        judul = f"Hasil Pencarian - Kategori {kategori}"

    elif cara == "harga":
        pilihan = [(label, (bawah, atas)) for label, bawah, atas in rentang_harga]
        rentang = pilih_menu("Budgetnya berapa?", pilihan, "Batal")
        if rentang is None:
            return
        hasil = cari_harga(daftar_menu, rentang[0], rentang[1])
        judul = "Hasil Pencarian - Rentang Harga"

    elif cara == "status":
        status = pilih_menu("Status stok yang mana?", ["Tersedia", "Menipis", "Habis"], "Batal")
        if status is None:
            return
        hasil = cari_status(daftar_menu, status)
        judul = f"Hasil Pencarian - Stok {status}"

    print()
    if hasil:
        tampilkan_tabel_menu(hasil, judul)
        print(f"Ketemu {len(hasil)} menu.")
    else:
        pesan_info("Yah, menunya nggak ketemu. Coba kata kunci lain ya.")
    tunggu_enter()


def nilai_untuk_urut(pasangan, kunci):
    kode, info = pasangan
    if kunci == "kode":
        return kode
    nilai = info[kunci]
    return nilai.lower() if isinstance(nilai, str) else nilai


def urutkan_data(data, kunci, dari_besar=False):
    hasil = list(data)
    jumlah = len(hasil)
    for i in range(jumlah - 1):
        posisi_terpilih = i
        for j in range(i + 1, jumlah):
            a = nilai_untuk_urut(hasil[j], kunci)
            b = nilai_untuk_urut(hasil[posisi_terpilih], kunci)
            lebih_cocok = a > b if dari_besar else a < b
            if lebih_cocok:
                posisi_terpilih = j
        if posisi_terpilih != i:
            hasil[i], hasil[posisi_terpilih] = hasil[posisi_terpilih], hasil[i]
    return hasil


def urutkan_menu(daftar_menu):
    bersihkan_layar()
    tampilkan_judul("Urutkan Menu")
    if not daftar_menu:
        menu_masih_kosong()
        return

    kunci = pilih_menu("Diurutkan berdasarkan apa?", [
        ("Kode", "kode"), ("Nama", "nama"), ("Kategori", "kategori"),
        ("Harga", "harga"), ("Stok", "stok"),
    ], "Batal")
    if kunci is None:
        return
    print()

    dari_besar = pilih_menu("Urutannya gimana?", [
        ("Naik (A-Z / kecil ke besar)", False),
        ("Turun (Z-A / besar ke kecil)", True),
    ], "Batal")
    if dari_besar is None:
        return

    hasil = urutkan_data(list(daftar_menu.items()), kunci, dari_besar)
    nama_arah = "Turun" if dari_besar else "Naik"
    print()
    tampilkan_tabel_menu(hasil, f"Menu Diurutkan: {kunci.title()} ({nama_arah})")
    tunggu_enter()