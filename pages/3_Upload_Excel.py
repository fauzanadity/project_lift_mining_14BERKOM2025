import streamlit as st
import pandas as pd
from core.validator import validate_excel
from core.processor import proses_excel
import tempfile

def show():
    st.title(" Input Data via Excel")

    st.write("Upload file Excel sesuai format yang diberikan.")

    uploaded = st.file_uploader("Upload file Excel", type=["xlsx"])

    if uploaded:
        try:
            df = pd.read_excel(uploaded)
            valid, err = validate_excel(df)

            if not valid:
                st.error(err)
                return

            st.success("File valid! Memproses data...")

            hasil = proses_excel(df)
            df_hasil = pd.DataFrame(hasil)

            st.subheader(" Data Hasil Pemrosesan")
            st.dataframe(df_hasil, use_container_width=True)

            tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".xlsx")
            df_hasil.to_excel(tmp.name, index=False)

            st.download_button(
                label=" Download Excel",
                data=open(tmp.name, "rb"),
                file_name="hasil_excel.xlsx",
            )

        except Exception as e:
            st.error(f"Terjadi kesalahan: {e}")

    st.markdown("---")
    st.subheader(" Template Excel")
    st.write("Gunakan template berikut untuk input data:")
    st.download_button(
        "Download Template",
        data=open("assets/template_input.xlsx", "rb"),
        file_name="template_input.xlsx",
    )

if __name__ == "__main__":
    show()
