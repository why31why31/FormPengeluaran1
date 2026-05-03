import streamlit as st
import pandas as pd
from datetime import datetime

# Pengaturan judul halaman
st.set_page_config(page_title="Input Nota Pengeluaran", layout="centered")

st.title("📝 Form Pengeluaran Kantor")
st.write("Silakan isi detail pengeluaran berdasarkan form standar.")

# --- Bagian Form Input ---
with st.form("expense_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    
    with col1:
        nama = st.text_input("Nama")
        tanggal = st.date_input("Tanggal", datetime.now())
    
    with col2:
        keperluan = st.text_area("Keperluan Kantor", placeholder="Contoh: Kunjungan teknis ke klien")

    st.divider()
    st.subheader("Detail Biaya (Rupiah)")
    
    # Input angka untuk biaya-biaya
    bensin = st.number_input("Bensin", min_value=0, step=1000)
    makan = st.number_input("Uang Makan", min_value=0, step=1000)
    toll = st.number_input("Toll", min_value=0, step=1000)
    swab = st.number_input("Swab Antigen/PCR", min_value=0, step=1000)
    parkir = st.number_input("Parkir", min_value=0, step=1000)
    lain_lain = st.number_input("Lain-lain", min_value=0, step=1000)

    st.divider()
    st.subheader("📎 Lampiran Bukti")
    
    # Tombol upload untuk masing-masing kategori
    bukti_toll = st.file_uploader("Upload Bukti Toll", type=['jpg', 'png', 'pdf'])
    bukti_hotel = st.file_uploader("Upload Bukti Hotel", type=['jpg', 'png', 'pdf'])
    bukti_makan = st.file_uploader("Upload Bukti Makan", type=['jpg', 'png', 'pdf'])
    bukti_parkir = st.file_uploader("Upload Bukti Parkir/Lainnya", type=['jpg', 'png', 'pdf'], accept_multiple_files=True)

    # Kalkulasi Total Otomatis
    total = bensin + makan + toll + swab + parkir + lain_lain
    st.info(f"**Total Pengeluaran: Rp {total:,.0f}**")

    # Tombol Submit
    submit_button = st.form_submit_button("Simpan Data")

if submit_button:
    if nama and keperluan:
        st.success(f"Data untuk {nama} berhasil direkam!")
        # Di sini Anda bisa menambahkan logika untuk menyimpan ke Database atau Excel baru
    else:
        st.error("Mohon isi Nama dan Keperluan terlebih dahulu.")