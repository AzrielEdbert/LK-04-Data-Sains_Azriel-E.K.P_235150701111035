mahasiswa = {}

def tambah_mahasiswa():
    print("\n=== Tambah Mahasiswa ===")
    nim = input("Masukkan NIM: ").strip()

    if nim in mahasiswa:
        print("Gagal! NIM sudah terdaftar.")
        return

    nama = input("Masukkan Nama: ").strip()
    prodi = input("Masukkan Program Studi: ").strip()

    try:
        ipk = float(input("Masukkan IPK: "))
        if ipk < 0 or ipk > 4:
            print("IPK harus antara 0.00 - 4.00.")
            return
    except ValueError:
        print("IPK harus berupa angka.")
        return

    mahasiswa[nim] = {"Nama": nama, "Prodi": prodi, "IPK": ipk}
    print("Mahasiswa berhasil ditambahkan!")

def tampilkan_semua():
    print("\n=== Daftar Semua Mahasiswa ===")
    if not mahasiswa:
        print("Belum ada data mahasiswa.")
        return
    for nim, data in mahasiswa.items():
        print(f"NIM: {nim}")
        print(f"  Nama : {data['Nama']}")
        print(f"  Prodi: {data['Prodi']}")
        print(f"  IPK  : {data['IPK']}\n")

def cari_mahasiswa():
    print("\n=== Cari Mahasiswa ===")
    nim = input("Masukkan NIM yang ingin dicari: ").strip()
    if nim in mahasiswa:
        data = mahasiswa[nim]
        print(f"NIM  : {nim}")
        print(f"Nama : {data['Nama']}")
        print(f"Prodi: {data['Prodi']}")
        print(f"IPK  : {data['IPK']}")
    else:
        print("Mahasiswa dengan NIM tersebut tidak ada.")

def hapus_mahasiswa():
    print("\n=== Hapus Mahasiswa ===")
    nim = input("Masukkan NIM yang mau dihapus: ").strip()
    if nim in mahasiswa:
        del mahasiswa[nim]
        print("Data mahasiswa berhasil dihapus.")
    else:
        print("Mahasiswa dengan NIM tersebut tidak ada.")

while True:
    print("\n=== MENU APLIKASI PENDAFTARAN MAHASISWA ===")
    print("1. Tambah Mahasiswa")
    print("2. Tampilkan Semua Mahasiswa")
    print("3. Cari Mahasiswa berdasarkan NIM")
    print("4. Hapus Mahasiswa berdasarkan NIM")
    print("5. Keluar")

    pilihan = input("Pilih menu (1-5): ").strip()

    if pilihan == "1":
        tambah_mahasiswa()
    elif pilihan == "2":
        tampilkan_semua()
    elif pilihan == "3":
        cari_mahasiswa()
    elif pilihan == "4":
        hapus_mahasiswa()
    elif pilihan == "5":
        print("Terima kasih! Program selesai.")
        break
    else:
        print("Pilihan tidak valid, silakan dicoba lagi.")