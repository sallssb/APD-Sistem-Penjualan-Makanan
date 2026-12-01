import os
import sys

import inquirer
from inquirer.errors import ValidationError
from prettytable import PrettyTable

try:
    from prettytable import TableStyle
    gaya_tabel = TableStyle.SINGLE_BORDER
except ImportError:
    try:
        from prettytable import SINGLE_BORDER as gaya_tabel
    except ImportError:
        gaya_tabel = None

nama_warung = "WARUNG MAKAN SANRIO"
slogan = "Enak, murah, bikin nambah terus!"
lebar_judul = 64
batas_angka = 1_000_000_000   

if os.name == "nt":
    os.system("")
pakai_warna = sys.stdout.isatty()


def warnai(teks, kode):
    if not pakai_warna:
        return str(teks)
    return f"\033[{kode}m{teks}\033[0m"


def tebal(teks):
    return warnai(teks, "1")


def redup(teks):
    return warnai(teks, "2")


def merah(teks):
    return warnai(teks, "31")


def hijau(teks):
    return warnai(teks, "32")


def kuning(teks):
    return warnai(teks, "33")


def biru_muda(teks):
    return warnai(teks, "36")


def pesan_sukses(teks, spasi=True):
    if spasi:
        print()
    print(hijau(f"[OK] {teks}"))


def pesan_gagal(teks, spasi=True):
    if spasi:
        print()
    print(merah(f"[!] {teks}"))


def pesan_info(teks, spasi=False):
    if spasi:
        print()
    print(biru_muda(f"[i] {teks}"))


def pesan_peringatan(teks, spasi=True):
    if spasi:
        print()
    print(kuning(f"[!] {teks}"))


def bersihkan_layar():
    os.system("cls" if os.name == "nt" else "clear")


def tampilkan_judul(judul):
    garis = "=" * lebar_judul
    print(biru_muda(garis))
    print(tebal(kuning(nama_warung.center(lebar_judul))))
    print(redup(slogan.center(lebar_judul)))
    print(biru_muda("-" * lebar_judul))
    print(tebal(judul.upper().center(lebar_judul)))
    print(biru_muda(garis))


def format_angka(nilai):
    return f"{int(nilai):,}".replace(",", ".")


def format_rupiah(nilai):
    try:
        return "Rp " + format_angka(nilai)
    except (TypeError, ValueError):
        return "Rp 0"


def cetak_tabel(judul, kolom, baris, kolom_kanan=()):
    tabel = PrettyTable()
    if gaya_tabel is not None:
        try:
            tabel.set_style(gaya_tabel)
        except Exception:
            pass  
    tabel.title = judul
    tabel.field_names = kolom
    for nama_kolom in kolom:
        tabel.align[nama_kolom] = "r" if nama_kolom in kolom_kanan else "l"
    for isi in baris:
        tabel.add_row(isi)
    print(tabel)


def petunjuk_batal():
    print(redup("(Ketik 'batal' atau tekan Ctrl+C kalau mau berhenti)\n"))


def pilih_menu(pertanyaan, pilihan, label_kembali="Kembali"):
    # pilihan : daftar teks, atau daftar (label, nilai).
    # Hasilnya nilai dari pilihan yang dipilih. Kalau pilih '<< kembali' atau
    # tekan Ctrl+C, hasilnya None.
    daftar = [p if isinstance(p, tuple) else (p, p) for p in pilihan]
    daftar.append((f"<< {label_kembali}", None))
    try:
        return inquirer.list_input(pertanyaan, choices=daftar)
    except (KeyboardInterrupt, EOFError):
        return None


def tanya_ya_tidak(pertanyaan, bawaan_ya=True):
    try:
        return inquirer.confirm(pertanyaan, default=bawaan_ya)
    except (KeyboardInterrupt, EOFError):
        return False


def minta_teks(pertanyaan, cek=None, bawaan=None):
    def validasi(jawaban_sebelumnya, teks_sekarang):
        teks = str(teks_sekarang).strip()
        if teks.lower() == "batal":
            return True
        if cek is not None:
            pesan_error = cek(teks)
            if pesan_error:
                raise ValidationError("", reason=pesan_error)
        return True

    try:
        jawaban = inquirer.text(pertanyaan, validate=validasi,
                                default="" if bawaan is None else str(bawaan))
    except (KeyboardInterrupt, EOFError):
        return None

    jawaban = (jawaban or "").strip()
    if jawaban.lower() == "batal":
        return None
    return jawaban


def ubah_ke_angka(teks):
    bersih = (str(teks).strip().lower().replace("rp", "")
              .replace(".", "").replace(",", "").replace(" ", ""))
    return int(bersih)  


def minta_angka(pertanyaan, minimal=0, maksimal=batas_angka, bawaan=None):
    def cek(teks):
        try:
            nilai = ubah_ke_angka(teks)
        except ValueError:
            return "Isi pakai angka bulat ya, Kak (contoh: 15000)."
        if nilai < minimal:
            return f"Minimal {format_angka(minimal)} ya, Kak."
        if nilai > maksimal:
            return f"Maksimal {format_angka(maksimal)} ya, Kak."
        return None

    jawaban = minta_teks(pertanyaan, cek, bawaan)
    if jawaban is None:
        return None
    return ubah_ke_angka(jawaban)


def minta_password(pertanyaan):
    try:
        return inquirer.password(pertanyaan) or ""
    except (KeyboardInterrupt, EOFError):
        return None


def tunggu_enter():
    pilih_menu_sederhana = ["Balik ke menu"]
    try:
        inquirer.list_input("Udah beres?", choices=pilih_menu_sederhana)
    except (KeyboardInterrupt, EOFError):
        pass


def jalankan_aman(fungsi, *argumen):
    try:
        return fungsi(*argumen)
    except KeyboardInterrupt:
        return None
    except Exception as error:
        pesan_gagal(f"Waduh, ada yang nggak beres ({type(error).__name__}: {error}). "
                    "Coba lagi ya, Kak.")
        tunggu_enter()
        return None


def cek_tidak_kosong(nama_isian="Isian ini"):
    def cek(teks):
        if not teks:
            return f"{nama_isian} jangan dikosongin ya, Kak."
        return None
    return cek


def cek_kode_baru(daftar_menu):
    def cek(teks):
        kode = teks.upper()
        if not kode:
            return "Kodenya jangan dikosongin ya, Kak."
        if not kode.isalnum():
            return "Kode cuma boleh huruf dan angka, tanpa spasi."
        if len(kode) > 8:
            return "Kode kepanjangan, maksimal 8 karakter."
        if kode in daftar_menu:
            return "Kode ini sudah dipakai menu lain."
        return None
    return cek


def cek_nama_baru(daftar_menu):
    def cek(teks):
        if len(teks) < 2:
            return "Nama menu minimal 2 huruf ya."
        if len(teks) > 30:
            return "Nama menu kepanjangan, maksimal 30 huruf."
        nama_yang_ada = {info["nama"].lower() for info in daftar_menu.values()}
        if teks.lower() in nama_yang_ada:
            return "Nama menu ini sudah ada di daftar."
        return None
    return cek