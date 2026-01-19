import os
from constants import NILAI_PER_SOAL

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

def jalankan_kuis(daftar_soal):
    benar = 0
    salah = 0

    for i, soal in enumerate(daftar_soal, start=1):
        clear_screen() 

        print(f"=== SOAL {i} ===")
        print(soal["tanya"])
        print("A.", soal["A"])
        print("B.", soal["B"])
        print("C.", soal["C"])
        print("D.", soal["D"])

        jawab = input("Jawaban (A/B/C/D): ").upper()

        if jawab == soal["kunci"]:
            benar += 1
        else:
            salah += 1

    return benar, salah, benar * NILAI_PER_SOAL