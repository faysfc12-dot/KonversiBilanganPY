# Program Konversi Bilangan
# Nama  : Fays Yudha Kusuma
# NPM   : 10125354
# Kelas : 2KA20

print("     Fays Yudha Kusuma")
print("     10125354 / 2KA20")
print()
print("     PROGRAM KONVERSI BILANGAN")


# Fungsi konversi ke desimal
def ke_desimal(angka, basis):
    hasil = 0

    for digit in angka.upper():
        if digit.isdigit():
            nilai = int(digit)
        else:
            nilai = ord(digit) - ord('A') + 10

        hasil = hasil * basis + nilai

    return hasil


# Fungsi konversi dari desimal
def dari_desimal(angka, basis):
    simbol = "0123456789ABCDEF"
    hasil = ""

    if angka == 0:
        return "0"

    while angka > 0:
        sisa = angka % basis
        hasil = simbol[sisa] + hasil
        angka = angka // basis

    return hasil


while True:

    print("\n PILIH KONVERSI")
    print("1. Biner ke Desimal")
    print("2. Desimal ke Biner")
    print("3. Heksadesimal ke Desimal")
    print("4. Desimal ke Heksadesimal")
    print("5. Oktal ke Desimal")
    print("6. Desimal ke Oktal")
    print("7. Keluar")

    pilih = input("Masukkan pilihan: ")

    if pilih == "7":
        print("Terima kasih, program selesai!")
        break

    elif pilih == "1":
        angka = input("Masukkan bilangan biner: ")
        hasil = ke_desimal(angka, 2)
        print("Hasil desimal =", hasil)

    elif pilih == "2":
        angka = int(input("Masukkan bilangan desimal: "))
        hasil = dari_desimal(angka, 2)
        print("Hasil biner =", hasil)

    elif pilih == "3":
        angka = input("Masukkan bilangan heksadesimal: ")
        hasil = ke_desimal(angka, 16)
        print("Hasil desimal =", hasil)

    elif pilih == "4":
        angka = int(input("Masukkan bilangan desimal: "))
        hasil = dari_desimal(angka, 16)
        print("Hasil heksadesimal =", hasil)

    elif pilih == "5":
        angka = input("Masukkan bilangan oktal: ")
        hasil = ke_desimal(angka, 8)
        print("Hasil desimal =", hasil)

    elif pilih == "6":
        angka = int(input("Masukkan bilangan desimal: "))
        hasil = dari_desimal(angka, 8)
        print("Hasil oktal =", hasil)

    else:
        print("Pilihan tidak tersedia!")
