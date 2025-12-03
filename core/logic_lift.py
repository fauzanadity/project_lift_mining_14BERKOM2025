def tentukan_lift(tanggal, bahan, alat_berat):
    hari_ganjil = tanggal % 2 != 0

    # Lift Tanggal (Hari)
    if hari_ganjil:
        lift_tanggal = ["Sudirman", "Hassanudin"]
    else:
        lift_tanggal = ["Pattimura", "Iskandar Muda"]

    # Lift berdasarkan bahan galian
    lift_bahan = None
    if bahan == "Bijih Tembaga":
        lift_bahan = "Iskandar Muda"
    elif bahan == "Batuan Kaya Karbon":
        lift_bahan = "Hassanudin"

    # Lift alat berat
    lift_alat_berat = "Hassanudin" if alat_berat == "Ya" else None

    # Prioritas: Human → Bahan Galian → Alat Berat
    if lift_bahan:
        return lift_bahan
    if lift_alat_berat:
        return lift_alat_berat

    return lift_tanggal[0]
