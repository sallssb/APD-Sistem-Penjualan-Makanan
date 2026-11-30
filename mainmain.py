from getpass import getpass

from utils import bersihkanLayar, tampilkanHeader, pilih, konfirmasi, inputTeks, tekanEnter
from menuMakanan import (
    buatDataAwal, tambahMenu, tampilkanMenu, ubahMenu,
    hapusMenu, cariMenu, urutkanMenu,
)
from transaksi import transaksiPenjualan
from laporan import laporanPenjualan


akun = {
    "admin": {"password": "admin046", "peran": "Admin"},
    "user": {"password": "user046", "peran": "User"},
}


def login():
    while True:
        bersihkanLayar()
        tampilkanHeader("Login")
        username = inputTeks("Username")
        if username is None:
            return None
        try:
            password = input("Password: ")
        except KeyboardInterrupt:
            return None

        pengguna = akun.get(username.lower())
        if pengguna and pengguna["password"] == password:
            return pengguna["peran"]
        print("Username atau password salah.")
        tekanEnter()


def bukaMenu(peran, menu, riwayat):
    if peran == "User":
        fitur = {
            "Pilihan Menu": lambda: tampilkanMenu(menu),
            "Cari Menu": lambda: cariMenu(menu),
            "Urutkan Menu": lambda: urutkanMenu(menu),
            "Transaksi Penjualan": lambda: transaksiPenjualan(menu, riwayat),
        }
    elif peran == "Admin":
        fitur = {
            "Tambah Menu": lambda: tambahMenu(menu),
            "Ubah Menu": lambda: ubahMenu(menu),
            "Hapus Menu": lambda: hapusMenu(menu),
            "Laporan Penjualan": lambda: laporanPenjualan(menu, riwayat),
        }
    else:
        return

    while True:
        bersihkanLayar()
        tampilkanHeader(f"Menu {peran}")
        pilihan = pilih("Pilih menu", list(fitur) + ["Logout"])

        if pilihan in fitur:
            fitur[pilihan]()
        elif konfirmasi("Logout dari akun ini?"):
            return


def main():
    menu = buatDataAwal()
    riwayat = []
    while True:
        bersihkanLayar()
        tampilkanHeader("Selamat Datang")
        pilihan = pilih("Pilih menu", ["Login", "Keluar"])
        if pilihan == "Login":
            peran = login()
            if peran:
                bukaMenu(peran, menu, riwayat)
        elif konfirmasi("Yakin ingin keluar dari program?"):
            bersihkanLayar()
            print("Terima kasih telah menggunakan aplikasi ini!")
            break


if __name__ == "__main__":
    main()
