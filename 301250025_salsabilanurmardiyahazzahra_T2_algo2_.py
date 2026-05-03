#nama program : sistem CLI sederhana

#catatan untuk index dihitung mulainya daro 0 bukan dari 1!
# Fungsi input data
def input_data():
    data = []
    n = int(input("Masukkan jumlah mahasiswa: "))

    for i in range(n):
        print(f"\nData mahasiswa ke-{i+1}")
        nim = input("NIM: ")
        nama = input("Nama: ")
        nilai = float(input("Nilai: "))

        data.append({
            "nim": nim,
            "nama": nama,
            "nilai": nilai
        })

    return data


# Fungsi hitung rata-rata
def hitung_rata_rata(data):
    if len(data) == 0:
        return 0

    total = 0
    for m in data:
        total += m["nilai"]

    rata = total / len(data)
    return rata


# Fungsi menentukan status
def tentukan_status(nilai):
    if nilai >= 60:
        return "Lulus"
    else:
        return "Tidak Lulus"


# Fungsi tampilkan data
def tampilkan_data(data, rata):
    print("\n=== Daftar Mahasiswa ===")

    for m in data:
        status = tentukan_status(m["nilai"])
        print(f"{m['nim']} | {m['nama']} | {m['nilai']} | {status}")

    print(f"\nRata-rata kelas: {rata:.2f}")  # dibulatkan 2 angka


# Fungsi utama
def main():
    data = input_data()

    if len(data) == 0:
        print("Tidak ada data.")
        return

    rata = hitung_rata_rata(data)
    tampilkan_data(data, rata)


# Jalankan program
if __name__ == "__main__":
    main()