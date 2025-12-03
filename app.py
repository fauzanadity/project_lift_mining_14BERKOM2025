import streamlit as st

st.set_page_config(
    page_title="Mining Lift Manager",
    page_icon="⛏️",
    layout="wide"
)

st.sidebar.title("🚇 Navigasi")
st.sidebar.write("Gunakan menu di sidebar untuk berpindah halaman.")

st.title("⛏️ Sistem Manajemen Lift Tambang")
st.write("Selamat datang di Mining Lift Manager.")
st.markdown(
            """
            - Program ini dibuat sebagai bagian dari tugas matakuliah WI1102 - Berpikir Komputasional.

            - Program ini dibangun dengan bahasa pemrograman Python dan framework Streamlit.

            - Program ini diharapkan dapat membantu anda dalam mengatur penggunaan lift tambang berdasarkan  
            tanggal, bahan galian, dan keberadaan alat berat

            Semoga membantu!
        """
        )
