import hashlib

def hitung_hash_modulo(password: str, ukuran_tabel: int = 10007) -> int:
    """
    Fungsi Hash Sederhana berbasis Metode Modulo:
    (Total nilai ASCII karakter) MOD Ukuran_Tabel
    """
    total_ascii = sum(ord(karakter) for karakter in password)
    return total_ascii % ukuran_tabel

def hitung_hash_sha256(password: str) -> str:
    """
    Fungsi Hash Standar Kriptografi SHA-256
    """
    return hashlib.sha256(password.encode('utf-8')).hexdigest()