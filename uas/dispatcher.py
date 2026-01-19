from constants import SOAL_LAP, SOAL_APLIKOM
from services import jalankan_kuis

def pilih_topik(pilihan):
    if pilihan == "1":
        return jalankan_kuis(SOAL_LAP)
    elif pilihan == "2":
        return jalankan_kuis(SOAL_APLIKOM)
    else:
        return None