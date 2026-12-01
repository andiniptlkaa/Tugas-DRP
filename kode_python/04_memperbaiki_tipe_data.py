import pandas as pd

# Membaca data hasil penanganan missing value
df = pd.read_csv(
    "data_hasil/03_missing_value.csv"
)

# Memperbaiki tipe data pada kolom numerik
kolom_angka = ["subscribers", "video views", "video count"]

for kolom in kolom_angka:
    df[kolom] = df[kolom].str.replace(",", "", regex=False).astype(int)

# Memeriksa tipe data setelah perbaikan
print("Tipe data setelah perbaikan:")
print(df.dtypes)

# Menyimpan hasil perbaikan
df.to_csv(
    "data_hasil/04_perbaikan_tipe_data.csv",
    index=False
)

print("\nData berhasil disimpan.")