def input_angka():
    while True:
        try:
            data = input("Masukkan daftar angka (pisahkan dengan koma): ")
            angka_list = [float(x.strip()) for x in data.split(",")]
            return angka_list
        except ValueError:
            print("Input tidak valid! Pastikan hanya angka dipisahkan dengan koma.\n")

def hitung_rata_rata(angka_list):
    return sum(angka_list) / len(angka_list)

def hitung_genap_ganjil(angka_list):
    genap = sum(1 for x in angka_list if x % 2 == 0)
    ganjil = sum(1 for x in angka_list if x % 2 != 0)
    return genap, ganjil

def tampilkan_hasil(angka_list):
    rata = hitung_rata_rata(angka_list)
    maksimum = max(angka_list)
    minimum = min(angka_list)
    total = len(angka_list)
    genap, ganjil = hitung_genap_ganjil(angka_list)

    print("\n=== HASIL PERHITUNGAN STATISTIK ===")
    print(f"Daftar Angka        : {angka_list}")
    print(f"Rata-rata           : {rata:.2f}")
    print(f"Maksimum            : {maksimum}")
    print(f"Minimum             : {minimum}")
    print(f"Jumlah Angka        : {total}")
    print(f"Banyak Angka Genap  : {genap}")
    print(f"Banyak Angka Ganjil : {ganjil}")

print("=== KALKULATOR STATISTIK SEDERHANA ===")
angka = input_angka()
tampilkan_hasil(angka)