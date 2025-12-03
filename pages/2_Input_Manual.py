import streamlit as st
from core.validator import validate_manual
from core.processor import proses_manual
import pandas as pd
from utils.excel_helper import download_excel
import tempfile

def show():
    st.title("Input Manual Data Pengguna Lift")

    if "manual_data" not in st.session_state:
        st.session_state.manual_data = []

    st.subheader("Masukkan Data")

    nama = st.text_input("Nama")
    id_user = st.number_input("ID", min_value=1, step=1)
    tanggal = st.date_input("Tanggal")
    bahan = st.selectbox("Jenis Bahan Galian", ["Bijih Tembaga", "Batuan Kaya Karbon"])
    alat_berat = st.selectbox("Apakah membawa alat berat?", ["Tidak", "Ya"])

    if st.button("Tambah Data"):
        valid, err = validate_manual(nama, id_user, tanggal, bahan, alat_berat)

        if not valid:
            st.error(err)
        else:
            row = proses_manual(nama, id_user, tanggal, bahan, alat_berat)
            st.session_state.manual_data.append(row)
            st.success("Data berhasil ditambahkan!")

    st.subheader("Tabel Data Masukan")

    if st.session_state.manual_data:
        df = pd.DataFrame(st.session_state.manual_data)
        st.dataframe(df, use_container_width=True)

        tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx")
        df.to_excel(tmp.name, index=False)

        st.download_button(
            label=" Download Excel",
            data=open(tmp.name, "rb"),
            file_name="hasil_manual.xlsx",
        )

if __name__ == "__main__":
    show()
