# main.py : titik masuk program (login, menu sesuai peran, loop utama)
from alat import (
    bersihkan_layar, tampilkan_judul, pilih_menu, tanya_ya_tidak, minta_teks,
    minta_password, tunggu_enter, petunjuk_batal, jalankan_aman,
    pesan_sukses, pesan_gagal, pesan_peringatan, cek_tidak_kosong,
)
from data_menu import (
    buat_data_awal, tambah_menu, lihat_menu, ubah_menu,
    hapus_menu, cari_menu,
)
from transaksi import menu_transaksi
from laporan import menu_laporan

maks_percobaan_login = 3

# data akun: {username: {"password", "peran"}}
akun = {
    "admin": {"password": "admin123", "peran": "Admin"},
    "user": {"password": "user123", "peran": "User"},
}


def login():
    # hasil : peran ("Admin"/"User") kalau berhasil, None kalau gagal atau dibatalkan
    for percobaan in range(1, maks_percobaan_login + 1):
        bersihkan_layar()
        tampilkan_judul("Masuk Dulu, Yuk")
        petunjuk_batal()

        username = minta_teks("Username", cek_tidak_kosong("Username"))
        if username is None:
            return None
        password = minta_password("Password")
        if password is None:
            return None

        # username tidak peduli huruf besar/kecil, password harus persis
        pengguna = akun.get(username.lower())
        if pengguna and pengguna["password"] == password:
            pesan_sukses(f"Mantap! Masuk sebagai {pengguna['peran']}.")
            tunggu_enter()
            return pengguna["peran"]

        sisa = maks_percobaan_login - percobaan
        pesan_gagal("Username atau password-nya belum pas, Kak.")
        if sisa > 0:
            pesan_peringatan(f"Masih ada {sisa} kesempatan lagi.", spasi=False)
        tunggu_enter()

    bersihkan_layar()
    pesan_peringatan("Salah terus nih. Istirahat dulu, nanti coba lagi ya, Kak.")
    tunggu_enter()
    return None


def kelola_menu(daftar_menu):
    fitur = {
        "Ubah Menu": ubah_menu,
        "Tambah Menu": tambah_menu,
        "Hapus Menu": hapus_menu,
    }
    while True:
        bersihkan_layar()
        tampilkan_judul("Kelola Menu")
        pilihan = pilih_menu("Pilih tindakan", list(fitur), "Kembali")
        if pilihan is None:
            return
        jalankan_aman(fitur[pilihan], daftar_menu)


def buka_menu(peran, daftar_menu, riwayat_transaksi):
    # fitur disimpan dalam dictionary {nama menu: fungsi yang dijalankan}
    # supaya menu tiap peran mudah diatur
    if peran == "User":
        fitur = {
            "Lihat Daftar Menu": lambda: lihat_menu(daftar_menu),
            "Cari Menu": lambda: cari_menu(daftar_menu),
            "Pesan & Bayar": lambda: menu_transaksi(daftar_menu, riwayat_transaksi),
        }
    elif peran == "Admin":
        fitur = {
            "Lihat Daftar Menu": lambda: lihat_menu(daftar_menu),
            "Kelola Menu": lambda: kelola_menu(daftar_menu),
            "Cari Menu": lambda: cari_menu(daftar_menu),
            "Laporan Penjualan": lambda: menu_laporan(daftar_menu, riwayat_transaksi),
        }
    else:
        pesan_gagal(f"Peran '{peran}' tidak dikenali.")
        tunggu_enter()
        return

    while True:
        bersihkan_layar()
        tampilkan_judul(f"Menu {peran}")
        pilihan = pilih_menu("Mau ngapain, Kak?", list(fitur), "Logout")

        if pilihan is not None:
            jalankan_aman(fitur[pilihan])
        elif tanya_ya_tidak("Mau keluar dari akun ini?"):
            return


def main():
    # data menu dan riwayat transaksi disimpan di memori selama program jalan
    daftar_menu = buat_data_awal()
    riwayat_transaksi = []

    while True:
        bersihkan_layar()
        tampilkan_judul("Selamat Datang")
        pilihan = pilih_menu("Silakan, Kak", ["Login"], "Keluar")

        if pilihan == "Login":
            peran = jalankan_aman(login)
            if peran:
                buka_menu(peran, daftar_menu, riwayat_transaksi)
        elif tanya_ya_tidak("Yakin mau tutup warung sekarang?"):
            bersihkan_layar()
            print("Makasih sudah mampir ke Warung Makan Sanrio. Sampai ketemu lagi!")
            break


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram ditutup. Sampai jumpa!")