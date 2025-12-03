import pandas as pd

def validate_manual(nama, id_user, tanggal, bahan, alat_berat):
    if not nama:
        return False, "Nama tidak boleh kosong."
    if id_user is None:
        return False, "ID harus diisi."
    if tanggal is None:
        return False, "Tanggal harus diisi."
    return True, None


def validate_excel(df):
    required = ["Nama", "ID", "Tanggal", "Bahan Galian", "Alat Berat"]
    missing = [c for c in required if c not in df.columns]

    if missing:
        return False, f"Kolom berikut tidak ada di file: {', '.join(missing)}"

    return True, None
