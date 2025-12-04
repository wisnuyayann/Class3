import streamlit as st

st.set_page_config(page_title="Simple Calculator", page_icon="🧮")

st.title("🧮 Simple Calculator")

st.write("Masukkan dua angka dan pilih operasi aritmetika.")

# Input angka
col1, col2 = st.columns(2)
with col1:
    a = st.number_input("Angka pertama", value=0.0, format="%.4f")
with col2:
    b = st.number_input("Angka kedua", value=0.0, format="%.4f")

# Pilih operasi
operasi = st.selectbox(
    "Pilih operasi",
    ("Penjumlahan (+)", "Pengurangan (-)", "Perkalian (×)", "Pembagian (÷)")
)

# Tombol hitung
if st.button("Hitung"):
    if operasi == "Penjumlahan (+)":
        hasil = a + b
        simbol = "+"
    elif operasi == "Pengurangan (-)":
        hasil = a - b
        simbol = "-"
    elif operasi == "Perkalian (×)":
        hasil = a * b
        simbol = "×"
    else:  # Pembagian
        simbol = "÷"
        if b == 0:
            st.error("Error: Pembagian dengan nol tidak diperbolehkan.")
            hasil = None
        else:
            hasil = a / b

    if hasil is not None:
        st.success(f"Hasil: {a} {simbol} {b} = {hasil}")