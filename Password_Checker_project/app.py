import streamlit as st
from modul_checker import cek_kekuatan_password
from modul_hash import hitung_hash_modulo, hitung_hash_sha256, verifikasi_login

st.set_page_config(page_title="Password Strength & Hash Simulator", page_icon="🔐")

st.title("🔐 Password Strength & Hash Simulator")
st.write("Uji kekuatan kata sandi dan simulasikan proses kriptografi satu arah.")

kata_sandi = st.text_input("Masukkan Kata Sandi:", type="password")

if kata_sandi:
    if len(kata_sandi) < 6:
        st.warning("Minimal 6 karakter untuk dianalisis.")
        st.stop()

    analisis = cek_kekuatan_password(kata_sandi)
    skor = analisis["skor"]
    tingkat = analisis["tingkat"]

    st.subheader("📊 Hasil Analisis Keamanan")

    if tingkat == "LEMAH":
        st.error(f"Tingkat Kekuatan: **{tingkat}** 🔴 (Skor: {skor}/5)")
    elif tingkat == "SEDANG":
        st.warning(f"Tingkat Kekuatan: **{tingkat}** 🟡 (Skor: {skor}/5)")
    else:
        st.success(f"Tingkat Kekuatan: **{tingkat}** 🟢 (Skor: {skor}/5)")

    st.progress(skor / 5)

    if analisis["saran"]:
        st.info("💡 **Rekomendasi:** " + " ".join(analisis["saran"]))

    col1, col2 = st.columns(2)
    with col1:
        st.write(f"• Huruf Besar: {'✅' if analisis['ada_besar'] else '❌'}")
        st.write(f"• Huruf Kecil: {'✅' if analisis['ada_kecil'] else '❌'}")
    with col2:
        st.write(f"• Angka: {'✅' if analisis['ada_angka'] else '❌'}")
        st.write(f"• Simbol Unik: {'✅' if analisis['ada_simbol'] else '❌'}")
    st.write(f"• Panjang ≥ 12 Karakter ({len(kata_sandi)} karakter): {'✅' if analisis['ada_panjang'] else '❌'}")

    st.divider()
    st.subheader("🔢 Simulasi Hash (Metode Modulo vs SHA-256)")

    if skor < 5:
        st.warning(
            "🔒 **Proses Hashing Dikunci!** Tingkatkan kata sandi hingga mencapai "
            "**Skor 5/5 (KUAT)** untuk menjalankan simulasi hash dan verifikasi login."
        )
    else:
        hasil_modulo = hitung_hash_modulo(kata_sandi)
        hasil_sha256 = hitung_hash_sha256(kata_sandi)

        st.caption("Custom Hash Modulo (% 10007)")
        st.header(str(hasil_modulo))
        st.caption("Hasil penjumlahan nilai ASCII karakter yang di-modulo 10007.")

        st.subheader("SHA-256 Hash")
        st.code(hasil_sha256, language="text")
        st.caption("Hash standar kriptografi 64 karakter heksadesimal yang pada aplikasi nyata disimpan di database.")

        st.divider()
        st.subheader("🔑 Simulasi Verifikasi Login")
        st.caption("Masukkan ulang kata sandi untuk menguji pencocokan nilai SHA-256:")

        sandi_login = st.text_input("Tes Login (Masukkan Ulang Sandi):", type="password", key="tes_login")
        if sandi_login:
            if verifikasi_login(sandi_login, hasil_sha256):
                st.success("✅ **Login Berhasil!** Hash input cocok dengan SHA-256 tersimpan.")
            else:
                st.error("❌ **Login Gagal!** Hash input tidak cocok dengan SHA-256 tersimpan.")