from dispatcher import pilih_topik
from services import clear_screen

def mulai_kuis():
    while True:
       
        print("=== KUIS MAHASISWA ===")
        nama = input("Nama : ")
        nim = input("NIM  : ")

        clear_screen()

        print("\nMenu Topik:")
        print("1. LAP")
        print("2. APLIKOM")
        print("3. Keluar")

        pilih = input("Pilih (1/2/3): ")

        if pilih == "3":
            print("Terima kasih, program selesai")
            break

        hasil = pilih_topik(pilih)

        if hasil is None:
            print("Pilihan tidak valid!")
            input("Tekan ENTER...")
            continue

        benar, salah, nilai = hasil

        clear_screen()
        print("\n=== HASIL KUIS ===")
        print("Nama           :", nama)
        print("NIM            :", nim)
        print("Jawaban Benar  :", benar)
        print("Jawaban Salah  :", salah)
        print("Nilai Akhir    :", nilai)

        ulang = input("\nUlangi kuis? (y/n): ").lower()
        if ulang != "y":
            print("Terima kasih")
            break
