import streamlit as st

def show():
    st.title("Tentang Program")

    st.markdown("""
    ###  Pembuat
    *Adiel Arva Wikan Pangesthi - 16425045*\n\n
    *Zhafira Azka Hamsy Lubis - 16425115*\n\n
    *Fauzan Aditya Ramadhan - 16425375*\n\n  
    *Faris Rahmadani - 16425405*\n\n
    *Abdul Afif Al Kaysan - 16425435*\n\n

    ##  Dosen 
    *Dr. Indra Gunawan, S.Kom., M.Si.*
    
    ## Asisten Dosen
    *Abraham Gwen Bramanti (Teknik Perminyakan ITB 2023).*

    ##  Kritik & Saran
    Silakan masukkan kritik & saran di kolom berikut:

    """)

    st.text_area("Masukkan kritik & saran")


if __name__ == "__main__":
    show()