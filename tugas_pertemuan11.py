import datetime
import string
import random

buku_template = {
    'judul': 'judul',
    'penulis': 'penulis',
    'tahun_terbit': 0,
    'terakhir_pinjam': datetime.datetime(1111, 1, 11),
    'status': 'TERSEDIA'
}

data_perpustakaan = {}

while True:
    print(f"{'SISTEM PERPUSTAKAAN':^30}")
    print(f"{'TAMBAH BUKU BARU':^30}")
    print("-" * 30)

    buku = dict.fromkeys(buku_template.keys())
    buku['judul'] = input("Judul Buku: ")
    buku['penulis'] = input("Penulis: ")
    buku['tahun_terbit'] = int(input("Tahun Terbit (YYYY): "))

    print("Tanggal terakhir pinjam")
    TAHUN_PINJAM = int(input("  Tahun (YYYY): "))
    BULAN_PINJAM = int(input("  Bulan (1-12): "))
    TANGGAL_PINJAM = int(input("  Tanggal (1-31): "))
    buku['terakhir_pinjam'] = datetime.datetime(TAHUN_PINJAM, BULAN_PINJAM, TANGGAL_PINJAM)

    status = input("Apakah buku tersedia (y/n)? ")
    if status.lower() == "y":
        buku['status'] = "TERSEDIA"
    else:
        buku['status'] = "TIDAK"

    KODE = ''.join((random.choice(string.ascii_uppercase) for i in range(6)))
    KEY = (KODE, buku['judul'])
    data_perpustakaan.update({KEY: buku})

    print(f"\n{'KEY':<8} {'Judul Buku':<20} {'Penulis':<18} {'Terbit':<7} {'Terakhir Pinjam':<16} {'Status':<9}")
    print('-' * 82)
    for key in data_perpustakaan:
        KODE = key[0]
        JUDUL = data_perpustakaan[key]['judul']
        PENULIS = data_perpustakaan[key]['penulis']
        TERBIT = data_perpustakaan[key]['tahun_terbit']
        PINJAM = data_perpustakaan[key]['terakhir_pinjam'].strftime("%x")
        STATUS = data_perpustakaan[key]['status']
        print(f"{KODE:<8} {JUDUL:<20} {PENULIS:<18} {TERBIT:<7} {PINJAM:<16} {STATUS:<9}")
    print("\n")

    is_done = input("Mau tambah lagi (y/n)? ")
    if is_done == "n":
        break

print("\nAkhir dari program, terima kasih")