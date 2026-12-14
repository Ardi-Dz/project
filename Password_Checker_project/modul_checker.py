def cek_kekuatan_password(kata_sandi):
    skor = 0
    ada_panjang = len(kata_sandi) >= 12
    ada_besar = False
    ada_kecil = False
    ada_angka = False
    ada_simbol = False

    simbol_khusus = "!@#$%^&*()-_=+[]{}|;:'\",.<>?/`~"

    for karakter in kata_sandi:
        if karakter.isupper():
            ada_besar = True
        elif karakter.islower():
            ada_kecil = True
        elif karakter.isdigit():
            ada_angka = True
        elif karakter in simbol_khusus:
            ada_simbol = True

    if ada_panjang:
        skor += 1
    if ada_besar:
        skor += 1
    if ada_kecil:
        skor += 1
    if ada_angka:
        skor += 1
    if ada_simbol:
        skor += 1

    # BARU: kata yang mudah ditebak membuat skor maksimal 2
    ada_pola_umum = False
    for pola in ["password", "123456", "qwerty", "admin"]:
        if pola in kata_sandi.lower():
            ada_pola_umum = True
            skor = min(skor, 2)

    if skor <= 2:
        tingkat = "LEMAH"
    elif skor <= 4:
        tingkat = "SEDANG"
    else:
        tingkat = "KUAT"

    saran = []
    if ada_pola_umum:
        saran.append("Hindari kata yang mudah ditebak.")
    if not ada_panjang:
        saran.append("Perpanjang kata sandi minimal 12 karakter.")
    if not ada_besar:
        saran.append("Tambahkan huruf besar (A-Z).")
    if not ada_kecil:
        saran.append("Tambahkan huruf kecil (a-z).")
    if not ada_angka:
        saran.append("Tambahkan angka (0-9).")
    if not ada_simbol:
        saran.append("Tambahkan simbol unik (!@#$%, dll.).")

    return {
        "skor": skor,
        "tingkat": tingkat,
        "ada_panjang": ada_panjang,
        "ada_besar": ada_besar,
        "ada_kecil": ada_kecil,
        "ada_angka": ada_angka,
        "ada_simbol": ada_simbol,
        "saran": saran
    }