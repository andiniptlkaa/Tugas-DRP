import pandas as pd

# Membaca data
df = pd.read_csv("most_subscribed_youtube_channels.csv")
print("Ukuran Data:")
print(df.shape)
print("\n5 Data Pertama:")
print(df.head())

# Memeriksa kondisi data
df.info()
print(df.isna().sum())
print("Jumlah Data Duplikat:", df.duplicated().sum())

# Memeriksa konsistensi data
print("\nNama Channel YouTube:")
print(df["Youtuber"].value_counts().head(20))
print("\nKategori Channel:")
print(df["category"].value_counts())
print("\nTahun Mulai Channel:")
print(df["started"].value_counts().sort_index())

# Mengubah tipe data numerik
kolom_numerik = ["rank", "subscribers", "video views", "video count", "started"]

for kolom in ["subscribers", "video views", "video count"]:
    df[kolom] = pd.to_numeric(
        df[kolom].astype(str).str.replace(",", "", regex=False),
        errors="coerce"
    )

# Statistik deskriptif
print("\nStatistik Deskriptif:")
print(df[kolom_numerik].describe())

# Memeriksa dan menghapus spasi berlebih
kolom_teks = ["Youtuber", "category"]

print("\nJumlah Data Unik Setelah Strip:")
for kolom in kolom_teks:
    print(kolom, df[kolom].astype("string").str.strip().nunique())

for kolom in kolom_teks:
    df[kolom] = df[kolom].str.strip()

# Memeriksa nilai minimum, median, dan maksimum
print("\nNilai Minimum, Median, dan Maksimum:")
print(df.describe().T[["min", "50%", "max"]])

# Memeriksa keunikan rank
print("\nApakah Jumlah Rank Sama dengan Total Baris?")
print(df["rank"].nunique() == len(df))
print("\nData dengan Rank yang Sama:")
print(df[df.duplicated("rank", keep=False)])

# Memeriksa keunikan nama channel
print("\nJumlah Channel YouTube Unik:")
print(df["Youtuber"].nunique())
print("\nData dengan Nama Channel yang Sama:")
print(df[df.duplicated("Youtuber", keep=False)])

# Memeriksa nilai kosong dan nilai nol
print("\nJumlah Kategori Channel Kosong:")
print(df["category"].isna().sum())
print("\nJumlah Subscribers Bernilai 0:")
print((df["subscribers"] == 0).sum())
print("\nJumlah Video Views Bernilai 0:")
print((df["video views"] == 0).sum())
print("\nJumlah Video Count Bernilai 0:")
print((df["video count"] == 0).sum())

# Memeriksa nilai negatif
print("\nJumlah Nilai Negatif:")
for kolom in ["subscribers", "video views", "video count", "started"]:
    print(kolom, (df[kolom] < 0).sum())

# Memeriksa rentang tahun mulai channel
print("\nRentang Tahun Mulai Channel:")
print("Tahun Paling Awal:", df["started"].min())
print("Tahun Paling Akhir:", df["started"].max())

# Memeriksa ulang data kosong dan duplikat
print("\nJumlah Data Kosong:")
print(df.isna().sum())
print("\nJumlah Data Duplikat:")
print(df.duplicated().sum())

# Menghapus data duplikat
df = df.drop_duplicates()

# Memeriksa ukuran data setelah cleansing
print("\nUkuran Data Setelah Cleansing:")
print(df.shape)

# Menyimpan preview data
df.head(100).to_csv("preview_youtube_channels.csv", index=False)