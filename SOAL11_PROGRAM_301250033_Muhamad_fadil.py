nama = input("Masukkan nama: ")
nim = int(input("Masukkan NIM: "))
prodi = input("Masukkan prodi: ")

file = open("biodata.txt", "w")
file.write(f"{nama},{nim},{prodi}")
file.close()

print("\nData berhasil disimpan\n")

file = open("biodata.txt", "r")
nama, nim, prodi = file.read().split(",")
file.close()

print("Nama :", nama)
print("NIM  :", nim)
print("Prodi:", prodi)