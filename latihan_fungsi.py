import math

def luas_persegi_panjang(panjang, lebar):
    return panjang * lebar

def volume_balok(panjang, lebar, tinggi):
    # "volume persegi panjang" = volume balok
    return panjang * lebar * tinggi

def luas_lingkaran(jari_jari):
    return math.pi * jari_jari ** 2

def volume_bola(jari_jari):
    return 4 / 3 * math.pi * jari_jari ** 3

print("=== a. Luas Persegi Panjang ===")
panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))
print(f"Luas persegi panjang = {luas_persegi_panjang(panjang, lebar):.2f}")

print("\n=== b. Volume Persegi Panjang (Balok) ===")
panjang = float(input("Masukkan panjang: "))
lebar = float(input("Masukkan lebar: "))
tinggi = float(input("Masukkan tinggi: "))
print(f"Volume balok = {volume_balok(panjang, lebar, tinggi):.2f}")

print("\n=== c. Luas Lingkaran ===")
jari_jari = float(input("Masukkan jari-jari: "))
print(f"Luas lingkaran = {luas_lingkaran(jari_jari):.2f}")

print("\n=== d. Volume Bola ===")
jari_jari = float(input("Masukkan jari-jari: "))
print(f"Volume bola = {volume_bola(jari_jari):.2f}")