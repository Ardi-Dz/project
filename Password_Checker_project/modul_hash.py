import hashlib


def hitung_hash_modulo(kata_sandi):
    total_ascii = 0
    for karakter in kata_sandi:
        total_ascii += ord(karakter)
    return total_ascii % 10007


def hitung_hash_sha256(kata_sandi):
    data_bytes = kata_sandi.encode("utf-8")
    return hashlib.sha256(data_bytes).hexdigest()


def verifikasi_login(sandi_input, hash_tersimpan):
    hash_input = hitung_hash_sha256(sandi_input)
    return hash_input == hash_tersimpan