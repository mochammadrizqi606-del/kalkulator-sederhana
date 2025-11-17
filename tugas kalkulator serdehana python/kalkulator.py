# Kalkulator Sederhana dengan Float dan Perulangan

def kalkulator():
    while True:
        print("\n=== Kalkulator Sederhana (Float) ===")
        print("Pilih operasi:")
        print("1. Penjumlahan (+)")
        print("2. Pengurangan (-)")
        print("3. Perkalian (*)")
        print("4. Pembagian (/)")
        print("5. Modulus (%)")
        print("6. Keluar")

        pilihan = input("Masukkan pilihan (1/2/3/4/5/6): ")

        if pilihan == '6':
            print("Terima kasih telah menggunakan kalkulator!")
            break

        try:
            angka1 = float(input("Masukkan angka pertama: "))
            angka2 = float(input("Masukkan angka kedua: "))

            if pilihan == '1':
                hasil = angka1 + angka2
                operasi = '+'
            elif pilihan == '2':
                hasil = angka1 - angka2
                operasi = '-'
            elif pilihan == '3':
                hasil = angka1 * angka2
                operasi = '*'
            elif pilihan == '4':
                if angka2 == 0.0:
                    print("Kesalahan: Pembagian dengan nol tidak diperbolehkan.")
                    continue
                hasil = angka1 / angka2
                operasi = '/'
            elif pilihan == '5':
                if angka2 == 0.0:
                    print("Kesalahan: Modulus dengan nol tidak diperbolehkan.")
                    continue
                hasil = angka1 % angka2
                operasi = '%'
            else:
                print("Pilihan tidak valid.")
                continue

            print(f"Hasil dari {angka1} {operasi} {angka2} adalah: {hasil}")

        except ValueError:
            print("Input harus berupa angka (float).")

kalkulator()