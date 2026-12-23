nama = input ("Masukkan Nama: ") .strip()
nim = input ("Masukkan Nim ") .strip()

print("======= MANIPULASI STRING =======")

# 1. Nama huruf kapital semua
print("Nama kapital :", nama.upper())

# 2. Nama huruf awal setiap kata kapital
print("Nama title   :", nama.title())

# 3. Menghitung panjang nama
print("Panjang Nama :", len(nama))

# 4. Huruf pertama dan terakhir nama
print("Huruf Awal   :", nama[0])
print("Huruf Akhir  :", nama[-1])

# 5. Dua karakter awal dan akhir NIM
print("Awal NIM     :", nim[:2])
print("Akhir NIM    :", nim[-2:])

# 6. Mengulang NIM sebanyak dua kali
print("NIM Diulang  :", nim * 2)

print("=================================")