import requests

BASE_URL = "http://127.0.0.1:5000/mahasiswa"


def tampilkan(m):
    print(f"[{m['id']}] {m['nama']} | NIM: {m['nim']} | {m['jurusan']}")


def ambil_semua():
    try:
        respons = requests.get(BASE_URL, timeout=10)
        if respons.status_code == 200:
            for m in respons.json():
                tampilkan(m)
        else:
            print("Gagal, status:", respons.status_code)
    except requests.exceptions.RequestException:
        print("Error: server API belum berjalan.")


def ambil_satu(id):
    try:
        respons = requests.get(f"{BASE_URL}/{id}", timeout=10)
        if respons.status_code == 200:
            tampilkan(respons.json())
        elif respons.status_code == 404:
            print("Data tidak ditemukan.")
        else:
            print("Gagal, status:", respons.status_code)
    except requests.exceptions.RequestException:
        print("Error: server API belum berjalan.")


def tambah(nama, nim, jurusan):
    try:
        data = {"nama": nama, "nim": nim, "jurusan": jurusan}
        respons = requests.post(BASE_URL, json=data, timeout=10)
        if respons.status_code == 201:
            print("Berhasil ditambahkan:")
            tampilkan(respons.json())
        elif respons.status_code == 400:
            print("Gagal: nama dan nim tidak boleh kosong.")
        else:
            print("Gagal, status:", respons.status_code)
    except requests.exceptions.RequestException:
        print("Error: server API belum berjalan.")


def hapus(id):
    try:
        respons = requests.delete(f"{BASE_URL}/{id}", timeout=10)
        if respons.status_code == 200:
            print("Data berhasil dihapus.")
        elif respons.status_code == 404:
            print("Data tidak ditemukan.")
        else:
            print("Gagal, status:", respons.status_code)
    except requests.exceptions.RequestException:
        print("Error: server API belum berjalan.")


def main():
    while True:
        print("\n=== Menu Mahasiswa ===")
        print("1. Lihat semua mahasiswa")
        print("2. Cari mahasiswa berdasarkan id")
        print("3. Tambah mahasiswa")
        print("4. Hapus mahasiswa")
        print("5. Keluar")
        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            ambil_semua()
        elif pilihan == "2":
            id = input("Masukkan id: ")
            ambil_satu(id)
        elif pilihan == "3":
            nama = input("Nama: ")
            nim = input("NIM: ")
            jurusan = input("Jurusan: ")
            tambah(nama, nim, jurusan)
        elif pilihan == "4":
            id = input("Masukkan id: ")
            hapus(id)
        elif pilihan == "5":
            print("Sampai jumpa!")
            break
        else:
            print("Pilihan tidak valid.")


main()