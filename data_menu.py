# data_menu.py : data menu + fitur tambah, lihat, ubah, hapus, cari, urutkan
from alat import (
    tampilkan_judul, bersihkan_layar, cetak_tabel, format_rupiah,
    pilih_menu, tanya_ya_tidak, minta_teks, minta_angka, tunggu_enter,
    petunjuk_batal, pesan_sukses, pesan_gagal, pesan_info, pesan_peringatan,
    hijau, kuning, merah,
    cek_nama_baru, cek_tidak_kosong,
)

# tuple : isinya tetap, tidak perlu diubah-ubah
daftar_kategori = ("Makanan", "Minuman", "Snack", "Dessert")
batas_stok_menipis = 5
kolom_menu = ["No", "Nama Menu", "Kategori", "Harga", "Stok", "Status"]


def buat_data_awal():
    # struktur data bertingkat: dictionary yang isinya dictionary
    # key = nomor menu, value = data menu
    return {
        1: {"nama": "Dokidoki Yummy Fried Rice (Nasi Goreng)", "kategori": "Makanan", "harga": 15000, "stok": 20},
        2: {"nama": "Peckle Chicken Noodles (Mie Ayam)", "kategori": "Makanan", "harga": 13000, "stok": 15},
        3: {"nama": "Dokidoki Smashed Fried Chicken (Ayam Geprek)", "kategori": "Makanan", "harga": 18000, "stok": 12},
        4: {"nama": "Sweet Coron Ice Tea (Es Teh Manis)", "kategori": "Minuman", "harga": 5000, "stok": 40},
        5: {"nama": "Keroppi Avocado Juice (Jus Alpukat)", "kategori": "Minuman", "harga": 12000, "stok": 3},
        6: {"nama": "Dokidoki Yummy Fried Fries (Kentang Goreng)", "kategori": "Snack", "harga": 10000, "stok": 25},
        7: {"nama": "Pompompurin Chocolate Banana (Pisang Coklat)", "kategori": "Dessert", "harga": 8000, "stok": 0},
        8: {"nama": "Cinnamoroll Vanilla Ice Cream (Es Krim Vanila)", "kategori": "Dessert", "harga": 9000, "stok": 18},
        9: {"nama": "My Melody Strawberry Ice Cream (Jus Stroberi)", "kategori": "Dessert", "harga": 9000, "stok": 5},
        10: {"nama": "Kuririn Orange Juice (Jus Jeruk)", "kategori": "Minuman", "harga": 11000, "stok": 2},
        11: {"nama": "Pochacco Meatball Soup (Bakso)", "kategori": "Makanan", "harga": 14000, "stok": 10},
        12: {"nama": "Monkichi Savoury Fishcake (Pempek)", "kategori": "Snack", "harga": 9000, "stok": 8},
        13: {"nama": "Kuromi Ube Oreo Pudding (Puding Ubi Oreo)", "kategori": "Snack", "harga": 12000, "stok": 8},
        14: {"nama": "Hello Kitty Red Velvet Cake (Kue Red Velvet)", "kategori": "Dessert", "harga": 15000, "stok": 6},
    }


def status_stok(stok):
    # Habis (0), Menipis (1-5), Tersedia (lebih dari 5)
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
    # data : daftar pasangan (nomor, info menu)
    baris = []
    for nomor, info in data:
        baris.append([
            nomor, info["nama"], info["kategori"],
            format_rupiah(info["harga"]), info["stok"], status_berwarna(info["stok"]),
        ])
    cetak_tabel(judul, kolom_menu, baris, kolom_kanan=("No", "Harga", "Stok"))


def pilih_kode_menu(daftar_menu, pertanyaan):
    # menampilkan menu sebagai pilihan, hasilnya nomor menu (None kalau dibatalkan)
    if not daftar_menu:
        return None
    nama_terpanjang = max(len(info["nama"]) for info in daftar_menu.values())
    pilihan = []
    for kode, info in daftar_menu.items():
        stok = f"stok {info['stok']}" if info["stok"] > 0 else "habis"
        label = (f"{kode:>2}. {info['nama']:<{nama_terpanjang}} | "
                 f"{format_rupiah(info['harga']):>10} | {stok}")
        pilihan.append((label, kode))
    return pilih_menu(pertanyaan, pilihan, label_kembali="Batal")


def menu_masih_kosong():
    pesan_info("Daftar menu masih kosong nih, Kak. Tambah dulu yuk!", spasi=True)
    tunggu_enter()


# ---------- tambah ----------
def tambah_menu(daftar_menu):
    bersihkan_layar()
    tampilkan_judul("Tambah Menu Baru")
    petunjuk_batal()

    nama = minta_teks("Nama menu", cek_nama_baru(daftar_menu))
    if nama is None:
        return
    nama = nama.title()

    kategori = pilih_menu("Masuk kategori apa?", list(daftar_kategori), "Batal")
    if kategori is None:
        return

    harga = minta_angka("Harga per porsi (Rp)", minimal=1000)
    if harga is None:
        return

    stok = minta_angka("Stok awal (porsi)", minimal=0)
    if stok is None:
        return

    # nomor baru = nomor terbesar + 1 (kalau kosong mulai dari 1)
    nomor = max(daftar_menu, default=0) + 1
    daftar_menu[nomor] = {"nama": nama, "kategori": kategori, "harga": harga, "stok": stok}
    pesan_sukses(f"Siap! '{nama}' sudah masuk daftar menu dengan nomor {nomor}.")
    print()
    tampilkan_tabel_menu([(nomor, daftar_menu[nomor])], "Menu Baru")
    tunggu_enter()


# ---------- lihat ----------
def lihat_menu(daftar_menu):
    while True:
        bersihkan_layar()
        tampilkan_judul("Daftar Menu")
        if not daftar_menu:
            menu_masih_kosong()
            return

        tampilkan_tabel_menu(list(daftar_menu.items()))
        # ringkasan stok di bawah tabel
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
        if pilih_menu("Mau ngapain, Kak?", ["Urutkan Menu"]) is None:
            return
        urutkan_menu(daftar_menu)


# ---------- ubah ----------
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
        # nama boleh sama dengan nama lamanya sendiri, jadi menu ini tidak ikut dicek kembar
        menu_lain = {k: v for k, v in daftar_menu.items() if k != kode}
        nama_baru = minta_teks("Nama baru", cek_nama_baru(menu_lain), bawaan=info["nama"])
        if nama_baru is None:
            return
        info["nama"] = nama_baru.title()

    elif bagian == "harga":

        while True:
            harga_baru = minta_angka(f"Harga baru (sekarang {format_rupiah(info['harga'])})",
                                     minimal=1, bawaan=info["harga"])
            if harga_baru is None:
                return

            if harga_baru < 1000:
                pesan_gagal("Harga tidak boleh kurang dari 1.000, ya, Kak.")
                tunggu_enter()
                continue
            
            break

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
            # stok tidak boleh dikurangi sampai minus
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


# ---------- hapus ----------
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
    # bawaan_ya=False supaya tidak sengaja terhapus kalau langsung menekan Enter
    if tanya_ya_tidak(f"Yakin mau hapus '{nama}' dari daftar?", bawaan_ya=False):
        del daftar_menu[kode]
        pesan_sukses(f"'{nama}' sudah dihapus dari daftar.")
    else:
        pesan_info("Oke, nggak jadi dihapus.", spasi=True)
    tunggu_enter()


# ---------- cari ----------
def cari_kata_kunci(daftar_menu, kata):
    # searching: periksa menu satu per satu (linear search).
    # Cocok kalau kata ada di dalam nama menu, atau sama persis dengan nomor menu.
    kata = kata.lower()
    hasil = []
    for nomor, info in daftar_menu.items():
        if kata in info["nama"].lower() or kata == str(nomor):
            hasil.append((nomor, info))
    return hasil


def cari_menu(daftar_menu):
    bersihkan_layar()
    tampilkan_judul("Cari Menu")
    if not daftar_menu:
        menu_masih_kosong()
        return

    petunjuk_batal()
    kata = minta_teks("Ketik nama atau nomor menu", cek_tidak_kosong("Kata kunci"))
    if kata is None:
        return

    hasil = cari_kata_kunci(daftar_menu, kata)
    print()
    if hasil:
        tampilkan_tabel_menu(hasil, f"Hasil Pencarian - '{kata}'")
        print(f"Ketemu {len(hasil)} menu.")
    else:
        pesan_info("Yah, menunya nggak ketemu. Coba kata kunci lain ya.")
    tunggu_enter()


# ---------- urutkan ----------
def nilai_untuk_urut(pasangan, kunci):
    # ambil nilai yang dibandingkan; teks diubah ke huruf kecil supaya A-Z tidak peduli kapital
    info = pasangan[1]
    nilai = info[kunci]
    return nilai.lower() if isinstance(nilai, str) else nilai


def urutkan_data(data, kunci, dari_besar=False):
    # sorting: Selection Sort.
    # Tiap putaran, cari data paling kecil (atau paling besar kalau dari_besar=True)
    # di sisa data, lalu tukar ke posisi i.
    hasil = list(data)  # disalin supaya data asli tidak berubah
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
        ("Alfabet", "nama"),
        ("Harga", "harga"),
        ("Stok", "stok"),
    ], "Batal")
    if kunci is None:
        return
    print()

    # tulisan pilihan arah disesuaikan dengan jenis data
    if kunci == "nama":
        pilihan_arah = [
            ("A-Z", False),
            ("Z-A", True),
        ]
    elif kunci == "harga":
        pilihan_arah = [
            ("Termurah dulu (murah ke mahal)", False),
            ("Termahal dulu (mahal ke murah)", True),
        ]
    else:
        pilihan_arah = [
            ("Tersedikit dulu (sedikit ke banyak)", False),
            ("Terbanyak dulu (banyak ke sedikit)", True),
        ]

    dari_besar = pilih_menu("Urutannya gimana?", pilihan_arah, "Batal")
    if dari_besar is None:
        return

    hasil = urutkan_data(list(daftar_menu.items()), kunci, dari_besar)
    nama_arah = "Turun" if dari_besar else "Naik"
    nama_kunci = {"nama": "Alfabet", "harga": "Harga", "stok": "Stok"}[kunci]
    print()
    tampilkan_tabel_menu(hasil, f"Menu Diurutkan: {nama_kunci} ({nama_arah})")
    tunggu_enter()