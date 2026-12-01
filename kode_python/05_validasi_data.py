
import pandas as pd

# Membaca data hasil perbaikan tipe data
df = pd.read_csv(
    "data_hasil/04_perbaikan_tipe_data.csv"
)

# Memeriksa ukuran dataset
print("\nRingkasan Dataset")
print("Jumlah baris:", df.shape[0])
print("Jumlah kolom:", df.shape[1])
print("Ukuran dataset:", df.shape)

# Memeriksa tipe data
print("\nInformasi Tipe Data")
df.info()

print("\nJumlah masing-masing tipe data:")
print(df.dtypes.value_counts())

# Memeriksa missing values
print("\nPemeriksaan Missing Values")

tabel_missing = pd.DataFrame({
    "Jumlah Kosong": df.isna().sum(),
    "Persentase (%)": (df.isna().mean() * 100).round(2)
})

print(tabel_missing[tabel_missing["Jumlah Kosong"] > 0])
print("Total seluruh data kosong:", df.isna().sum().sum())

# Memeriksa data duplikat
print("\nPemeriksaan Data Duplikat")
print("Jumlah baris duplikat:", df.duplicated().sum())

# Memeriksa variabel kategorik
print("\nPemeriksaan Variabel Kategorik")

kolom_kategorik = ["Youtuber", "category"]

for kolom in kolom_kategorik:
    print("\nVariabel:", kolom)
    print("Jumlah kategori unik:", df[kolom].nunique())
    print(df[kolom].value_counts(dropna=False).head(10))

# Memeriksa tipe data kolom numerik
print("\nPemeriksaan Kolom Numerik")

kolom_numerik = [
    "rank",
    "subscribers",
    "video views",
    "video count",
    "started"
]

for kolom in kolom_numerik:
    print(kolom, ":", df[kolom].dtype)

# Memeriksa statistik deskriptif
print("\nStatistik Deskriptif")
print(df[kolom_numerik].describe().T)

# Memeriksa keunikan rank dan nama channel
print("\nPemeriksaan Keunikan Data")
print("Jumlah rank unik:", df["rank"].nunique())
print("Jumlah nama channel unik:", df["Youtuber"].nunique())
print("Jumlah rank duplikat:", df.duplicated("rank").sum())
print("Jumlah nama channel duplikat:", df.duplicated("Youtuber").sum())

# Memeriksa nilai nol
print("\nPemeriksaan Nilai Nol")

for kolom in ["subscribers", "video views", "video count"]:
    print(kolom, (df[kolom] == 0).sum())

# Memeriksa nilai negatif
print("\nPemeriksaan Nilai Negatif")

for kolom in kolom_numerik:
    print(kolom, (df[kolom] < 0).sum())

# Memeriksa rentang tahun mulai channel
print("\nRentang Tahun Mulai Channel")
print("Tahun paling awal:", df["started"].min())
print("Tahun paling akhir:", df["started"].max())

# Ringkasan kondisi data akhir
print("\nRingkasan Hasil Validasi")
print("Jumlah baris akhir:", len(df))
print("Jumlah kolom akhir:", len(df.columns))
print("Jumlah missing values:", df.isna().sum().sum())
print("Jumlah data duplikat:", df.duplicated().sum())

# Menyimpan data hasil validasi
df.to_csv(
    "data_hasil/05_data_bersih.csv",
    index=False
)

print("\nValidasi data selesai!")
print("File berhasil disimpan: data_hasil/05_data_bersih.csv")
