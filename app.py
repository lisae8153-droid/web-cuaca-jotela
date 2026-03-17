import streamlit as st
import random

# Judul halaman
st.set_page_config(page_title="Website Cuaca", page_icon="🌦️")

# Judul utama
st.title("🌦️ Website Cuaca Sederhana")
st.write("Masukkan nama kota untuk melihat informasi cuaca.")

# Input nama kota
kota = st.text_input("📍 Masukkan nama kota:")

# Daftar cuaca sederhana
daftar_cuaca = ["Cerah ☀️", "Berawan ☁️", "Hujan 🌧️", "Mendung 🌥️", "Badai ⛈️"]

# Tombol cek cuaca
if st.button("Cek Cuaca"):
    if kota.strip() == "":
        st.warning("Silakan masukkan nama kota terlebih dahulu!")
    else:
        suhu = random.randint(20, 35)
        kelembapan = random.randint(50, 95)
        angin = random.randint(5, 30)
        kondisi = random.choice(daftar_cuaca)

        st.success(f"Cuaca di {kota}")
        st.write(f"**Kondisi:** {kondisi}")
        st.write(f"**Suhu:** {suhu}°C")
        st.write(f"**Kelembapan:** {kelembapan}%")
        st.write(f"**Kecepatan Angin:** {angin} km/jam")

# Footer
st.write("---")
st.caption("Dibuat dengan Python + Streamlit")
