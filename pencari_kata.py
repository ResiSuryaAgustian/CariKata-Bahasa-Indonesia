import sys
import os

def resource_path(relative_path):
    """Dapatkan path absolut ke file, bekerja baik saat run .py maupun .exe (onefile)"""
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

    #selesai buat path exe

def muat_kata(file_path):
    try:
        file_path = resource_path(file_path)
        with open(file_path, 'r', encoding='utf-8') as file:
            kata_list = [baris.strip().lower() for baris in file if baris.strip()]
        kata_tunggal = [
            kata for kata in kata_list
            if ' ' not in kata and '-' not in kata and kata.isalpha()  
        ]
        return kata_tunggal
    except FileNotFoundError:
        print(f"File '{file_path}' tidak ditemukan!")
        print("LU BELUM MASUKIN DATA KATA NYA KOCAG!")
        return []

def cari_kata_awalan(daftar_kata, awalan):
    awalan = awalan.lower().strip()
    if not awalan:
        return []
    return [kata for kata in daftar_kata if kata.startswith(awalan)]


# start

NAMA_FILE = "daftar_kata.txt" 

print("=== Program Pencari Kata Bahasa Indonesia ===")
print("Memuat daftar kata... (mohon tunggu sebentar)\n")

daftar_kata = muat_kata(NAMA_FILE)

if not daftar_kata:
    print("Program berhenti karena daftar kata kosong.")
    print("Ada yg salah? hub SANSHO, DC: sansho. (pake titik ya)")
else:
    print(f"Berhasil memuat {len(daftar_kata):,} kata tunggal bahasa Indonesia.\n")
    
    while True:
        input_user = input("Masukkan huruf awal kata (atau 'keluar' untuk berhenti): ").strip()
        
        if input_user.lower() in ['keluar', 'exit']:
            print("Terima kasih! Sampai jumpa.")
            break
            
        if not input_user:
            print("Input kosong, coba lagi.\n")
            print("Ada yg salah? hub SANSHO, DC: sansho. (pake titik ya)\n")
            continue
            
        hasil = cari_kata_awalan(daftar_kata, input_user)
        
        print(f"\nWord Start With Letter: {input_user}")
        
        if hasil:
            for kata in sorted(hasil):
                print(f"- {kata}")
        else:
            print("- (tidak ditemukan kata yang cocok)")
            print("Ada yg salah? hub SANSHO, DC: sansho. (pake titik ya)")
            
        print("========= selesai =========")
        print()