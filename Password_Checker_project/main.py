from modul_hash import hitung_hash_modulo, hitung_hash_sha256
from modul_checker import analisa_kekuatan

def tampilkan_hasil(password: str):
    if len(password) < 6:
        print("\n❌ Error: Password terlalu pendek! Minimal 6 karakter.\n")
        return

    hasil_analisa = analisa_kekuatan(password)
    
    hash_mod = hitung_hash_modulo(password)
    hash_sha256 = hitung_hash_sha256(password)

    print("\n--------------------------------------------------")
    print("           HASIL ANALISIS PASSWORD               ")
    print("--------------------------------------------------")
    print(f"Password Input  : {password}")
    print(f"Panjang Karakter: {hasil_analisa['panjang']} digit")
    print(f"Tingkat Kekuatan: {hasil_analisa['tingkat']} (Skor: {hasil_analisa['skor']}/5)")
    print(f"Rekomendasi     : {hasil_analisa['saran']}")
    print("--------------------------------------------------")
    print("📊 ALGORITMA HASHING:")
    print(f" 1. Hash Modulo (% 10007) : {hash_mod}")
    print(f" 2. SHA-256 Hash          : {hash_sha256}")
    print("--------------------------------------------------\n")

if __name__ == "__main__":
    while True:
        print("=== CHECKER PASSWORD & SIMULATOR HASH METODE MODULO ===")
        user_input = input("Masukkan password (atau ketik 'keluar'): ")
        
        if user_input.lower() == 'keluar':
            print("\nProgram selesai. Terima kasih!")
            break
            
        tampilkan_hasil(user_input)