from core.logic_lift import tentukan_lift

def proses_manual(nama, id_user, tanggal, bahan, alat_berat):
    lift = tentukan_lift(tanggal.day, bahan, alat_berat)

    data = {
        "Nama": nama,
        "ID": id_user,
        "Tanggal": tanggal,
        "Bahan Galian": bahan,
        "Alat Berat": alat_berat,
        "Lift": lift
    }
    return data


def proses_excel(df):
    rows = []
    for _, row in df.iterrows():
        lift = tentukan_lift(
            row["Tanggal"].day,
            row["Bahan Galian"],
            row["Alat Berat"]
        )
        row["Lift"] = lift
        rows.append(row)
    return rows
