from getpass import getpass  # BARU: sandi tidak tampil saat diketik

from modul_checker import cek_kekuatan_password
from modul_hash import hitung_hash_modulo, hitung_hash_sha256, verifikasi_login


def jalankan_program():
    print("=" * 55)
    print("   PASSWORD STRENGTH CHECKER & HASH SIMULATOR")
    print("=" * 55)

    while True:
        kata_sandi = getpass("\nMasukkan kata sandi (atau ketik 'keluar'): ")

        if kata_sandi.lower() == "keluar":
            print("Program selesai. Terima kasih!")
            break

        if len(kata_sandi) < 6:
            print("[!] Kata sandi terlalu pendek! Minimal 6 karakter untuk dianalisis.")
            continue

        analisis = cek_kekuatan_password(kata_sandi)
        skor = analisis["skor"]
        tingkat = analisis["tingkat"]

        print("\n--- HASIL ANALISIS KEKUATAN ---")
        print(f"Skor Keamanan : {skor}/5")
        print(f"Tingkat       : {tingkat}")

        if analisis["saran"]:
            print("Rekomendasi:")
            for item in analisis["saran"]:
                print(f"  - {item}")

        print("\n--- SIMULASI PROSES HASHING ---")
        if skor < 5:
            print("[TERKUNCI] Proses Hash Modulo dan SHA-256 tidak dijalankan.")
            print("Alasan: Kata sandi harus mencapai Skor 5/5 (KUAT) terlebih dahulu.")
        else:
            hasil_modulo = hitung_hash_modulo(kata_sandi)
            hasil_sha256 = hitung_hash_sha256(kata_sandi)

            print(f"Custom Hash Modulo (% 10007) : {hasil_modulo}")
            print(f"SHA-256 (64 Karakter Hex)    : {hasil_sha256}")

            print("\n--- SIMULASI VERIFIKASI LOGIN ---")
            sandi_login = getpass("Masukkan ulang kata sandi untuk tes login: ")
            if verifikasi_login(sandi_login, hasil_sha256):
                print("[BERHASIL] Hash SHA-256 cocok dengan data tersimpan!")
            else:
                print("[GAGAL] Hash SHA-256 tidak cocok!")


if __name__ == "__main__":
    jalankan_program()