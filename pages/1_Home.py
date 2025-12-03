import streamlit as st
import pandas as pd

def show():
    st.title("Mining Lift Manager")
    st.subheader("Sistem Manajemen Lift Tambang Bawah Tanah")

    st.markdown("""
    Selamat datang di **Mining Lift Manager** 🚡⛏  
    Sebuah sistem yang dirancang untuk membantu manajer dalam mengatur penggunaan lift tambang berdasarkan  
    **tanggal, bahan galian, dan keberadaan alat berat** ⚙️

    ### 🎯 Tujuan Program
    Program ini dibuat untuk:
    - Mengatur pemakaian **4 jenis lift** tambang 🏗️
    - Memastikan pemilihan lift sesuai aturan teknis 📐
    - Menyediakan **input manual** & **upload file Excel** 📄
    - Menghasilkan tabel akhir yang dapat didownload dalam format Excel 📥

    ### 📜 Aturan Lift
    - **Tanggal Ganjil:** Sudirman & Hassanudin 🔢
    - **Tanggal Genap:** Pattimura & Iskandar Muda 🔄
    - **Lift Alat Berat:** Hassanudin 🚜
    - **Lift Bijih Tembaga:** Iskandar Muda 🪨
    - **Lift Batuan Tinggi Karbon:** Hassanudin ⚫
    """)

    st.markdown("### 🧾 Tabel Keterangan Lift")

    # Membuat tabel
    data_lift = {
        "Nama Lift": ["Sudirman", "Hassanudin", "Pattimura", "Iskandar Muda"],
        "Keterangan": [
            "Digunakan pada tanggal ganjil",
            "Tanggal ganjil, alat berat, batuan karbon",
            "Digunakan pada tanggal genap",
            "Tanggal genap, bahan galian bijih tembaga"
        ]
    }

    df_lift = pd.DataFrame(data_lift)

    # Tampilkan TANPA index
    st.dataframe(df_lift, hide_index=True)


if __name__ == "__main__":
    show()
