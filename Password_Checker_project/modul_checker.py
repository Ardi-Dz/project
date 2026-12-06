def analisa_kekuatan(password: str):
    panjang = len(password)
    

    ada_besar = any(c.isupper() for c in password)
    ada_kecil = any(c.islower() for c in password)
    ada_angka = any(c.isdigit() for c in password)
    simbol_list = "!@#$%^&*()_+-=[]{}|;:,.<>?"
    ada_simbol = any(c in simbol_list for c in password)

    skor = 0
    if panjang >= 8: skor += 1
    if panjang >= 12: skor += 1
    if ada_besar and ada_kecil: skor += 1
    if ada_angka: skor += 1
    if ada_simbol: skor += 1

    if skor <= 2:
        tingkat = "LEMAH 🔴"
        saran = "Tambahkan kombinasi huruf besar, angka, dan simbol."
    elif skor in [3, 4]:
        tingkat = "SEDANG 🟡"
        saran = "Perpanjang karakter atau tambahkan simbol unik."
    else:
        tingkat = "SANGAT KUAT 🟢"
        saran = "Password sudah sangat aman!"

    return {
        "panjang": panjang,
        "skor": skor,
        "tingkat": tingkat,
        "saran": saran,
        "detail": {
            "huruf_besar": ada_besar,
            "huruf_kecil": ada_kecil,
            "angka": ada_angka,
            "simbol": ada_simbol
        }
    }