# Program Konversi Bilangan

print("     Fays Yudha Kusuma")
print("     10125354 / 2KA20")


print("       PROGRAM KONVERSI BILANGAN")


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

    # Keluar dari program
    if pilih == "7":
        print("Terima kasih, program selesai!")
        break

    # Biner ke Desimal
    elif pilih == "1":
        angka = input("Masukkan bilangan biner: ")

        hasil = int(angka, 2)
        print("Hasil desimal =", hasil)

    # Desimal ke Biner
    elif pilih == "2":
        angka = int(input("Masukkan bilangan desimal: "))

        hasil = bin(angka)
        print("Hasil biner =", hasil[2:])

    # Heksadesimal ke Desimal
    elif pilih == "3":
        angka = input("Masukkan bilangan heksadesimal: ")

        hasil = int(angka, 16)
        print("Hasil desimal =", hasil)

    # Desimal ke Heksadesimal
    elif pilih == "4":
        angka = int(input("Masukkan bilangan desimal: "))

        hasil = hex(angka)
        print("Hasil heksadesimal =", hasil[2:].upper())

    # Oktal ke Desimal
    elif pilih == "5":
        angka = input("Masukkan bilangan oktal: ")

        hasil = int(angka, 8)
        print("Hasil desimal =", hasil)

    # Desimal ke Oktal
    elif pilih == "6":
        angka = int(input("Masukkan bilangan desimal: "))

        hasil = oct(angka)
        print("Hasil oktal =", hasil[2:])

    else:
        print("Pilihan tidak tersedia!")
