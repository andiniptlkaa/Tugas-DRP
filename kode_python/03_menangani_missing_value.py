import pandas as pd

# MEMBACA DATA HASIL STANDARISASI
df = pd.read_csv(
    "data_hasil/02_standarisasi_teks.csv"
)

# MEMERIKSA JUMLAH MISSING VALUE SEBELUM PERBAIKAN
print("Missing value sebelum perbaikan:")
print(df.isna().sum())

# MENANGANI MISSING VALUE PADA KOLOM CATEGORY
df["category"] = df["category"].fillna("Tidak diketahui")

# MEMERIKSA JUMLAH MISSING VALUE SETELAH PERBAIKAN
print("\nMissing value setelah perbaikan:")
print(df.isna().sum())

# MENYIMPAN DATA HASIL PERBAIKAN
df.to_csv(
    "data_hasil/03_missing_value.csv",
    index=False
)

print("\nData hasil penanganan missing value berhasil disimpan.")