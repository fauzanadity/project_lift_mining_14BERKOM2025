import pandas as pd

def download_excel(df, filename="hasil_lift.xlsx"):
    df.to_excel(filename, index=False)
    return filename
