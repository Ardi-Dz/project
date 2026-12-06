import streamlit as st
from modul_hash import hitung_hash_modulo, hitung_hash_sha256
from modul_checker import analisa_kekuatan

st.set_page_config(page_title="Checker Password & Hash Modulo", page_icon="🔐")

st.title("🔐 Password Strength & Hash Modulo Simulator")
st.write("Aplikasi web berbasis Python untuk menganalisis keamanan kata sandi dan simulasi algoritma hash.")

st.divider()

password = st.text_input("Masukkan Password yang ingin diuji:", type="password")

if password:
    if len(password) < 6:
        st.error("❌ Error: Password terlalu pendek! Minimal 6 karakter.")
    else:
        analisis = analisa_kekuatan(password)
        hash_mod = hitung_hash_modulo(password)
        hash_sha = hitung_hash_sha256(password)

        st.subheader("📊 Hasil Analisis Keamanan")
        
        skor = analisis['skor']
        if skor <= 2:
            st.error(f"Tingkat Kekuatan: **{analisis['tingkat']}** (Skor: {skor}/5)")
            st.progress(0.25)
        elif skor in [3, 4]:
            st.warning(f"Tingkat Kekuatan: **{analisis['tingkat']}** (Skor: {skor}/5)")
            st.progress(0.65)
        else:
            st.success(f"Tingkat Kekuatan: **{analisis['tingkat']}** (Skor: {skor}/5)")
            st.progress(1.0)

        st.info(f"💡 **Rekomendasi:** {analisis['saran']}")

        col1, col2 = st.columns(2)
        with col1:
            st.write(f"- Huruf Besar: {'✅' if analisis['detail']['huruf_besar'] else '❌'}")
            st.write(f"- Huruf Kecil: {'✅' if analisis['detail']['huruf_kecil'] else '❌'}")
        with col2:
            st.write(f"- Angka: {'✅' if analisis['detail']['angka'] else '❌'}")
            st.write(f"- Simbol Unik: {'✅' if analisis['detail']['simbol'] else '❌'}")

        st.divider()

        st.subheader("🔢 Simulasi Hash (Metode Modulo vs SHA-256)")
        
        c1, c2 = st.columns(2)
        with c1:
            st.metric(label="Custom Hash Modulo (% 10007)", value=hash_mod)
            st.caption("Hasil penjumlahan nilai ASCII karakter yang di-modulo 10007.")
        
        with c2:
            st.subheader("SHA-256 Hash")
            st.code(hash_sha, language="text")
            st.caption("Hash standar kriptografi 64 karakter heksadesimal.")