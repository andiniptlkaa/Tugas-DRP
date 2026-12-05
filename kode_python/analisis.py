import pandas as pd

# Membaca data yang sudah bersih
df = pd.read_csv(
    "data_hasil/05_data_bersih.csv"
)

# Memeriksa data
print("Ringkasan Dataset")
print("Jumlah baris:", df.shape[0])
print("Jumlah kolom:", df.shape[1])

print("\nInformasi Tipe Data")
df.info()

# Memeriksa data awal
print("\nData Awal")
print(df.head())


# Pemetaan kolom
pemetaan_kolom = pd.DataFrame({
    "Kolom": [
        "started",
        "rank",
        "subscribers",
        "video views",
        "video count",
        "category",
        "Youtuber"
    ],
    "Jenis": [
        "Waktu",
        "Angka",
        "Angka",
        "Angka",
        "Angka",
        "Kategori",
        "Identitas"
    ]
})

print("\nPemetaan Kolom")
print(pemetaan_kolom)

# Menyimpan hasil pemetaan
pemetaan_kolom.to_csv(
    "hasil_analisis/pemetaan_kolom.csv",
    index=False
)


# Menghitung KPI
jumlah_channel = df["Youtuber"].nunique()
total_subscribers = df["subscribers"].sum()
rata_rata_subscribers = df["subscribers"].mean()
total_views = df["video views"].sum()
total_video = df["video count"].sum()

# Membuat tabel KPI
kpi = pd.DataFrame({
    "KPI": [
        "Jumlah Channel",
        "Total Subscribers",
        "Rata-rata Subscribers",
        "Total Video Views",
        "Total Video"
    ],
    "Nilai": [
        jumlah_channel,
        total_subscribers,
        round(rata_rata_subscribers, 2),
        total_views,
        total_video
    ]
})

print("\nHasil Perhitungan KPI")
print(kpi)

# Menyimpan hasil KPI
kpi.to_csv(
    "hasil_analisis/kpi.csv",
    index=False
)


# Pengelompokan berdasarkan kategori
grouping = df.groupby("category").agg(
    jumlah_channel=("Youtuber", "count"),
    total_subscribers=("subscribers", "sum"),
    rata_rata_subscribers=("subscribers", "mean")
).reset_index()

# Mengurutkan berdasarkan total subscribers
grouping = grouping.sort_values(
    by="total_subscribers",
    ascending=False
)

print("\nHasil Grouping Berdasarkan Kategori")
print(grouping)

# Menyimpan hasil grouping
grouping.to_csv(
    "hasil_analisis/grouping.csv",
    index=False
)


# Analisis tren berdasarkan tahun
tren = df.groupby("started").agg(
    jumlah_channel=("Youtuber", "count"),
    total_subscribers=("subscribers", "sum")
).reset_index()

# Mengurutkan berdasarkan tahun
tren = tren.sort_values(
    by="started"
)

# Menghitung pertumbuhan jumlah channel
tren["pertumbuhan (%)"] = (
    tren["jumlah_channel"].pct_change() * 100
).round(2)

print("\nAnalisis Tren Berdasarkan Tahun")
print(tren)

# Mencari tahun dengan jumlah channel terbanyak
tahun_tertinggi = tren.loc[
    tren["jumlah_channel"].idxmax()
]

print("\nTahun dengan Jumlah Channel Terbanyak")
print(tahun_tertinggi)

# Menyimpan hasil tren
tren.to_csv(
    "hasil_analisis/tren.csv",
    index=False
)


# Analisis peringkat channel
peringkat = df.sort_values(
    by="subscribers",
    ascending=False
).head(10)

# Memilih kolom yang diperlukan
peringkat = peringkat[
    ["rank", "Youtuber", "category", "subscribers", "video views"]
]

print("\n10 Channel dengan Subscribers Terbanyak")
print(peringkat)

# Menyimpan hasil peringkat
peringkat.to_csv(
    "hasil_analisis/peringkat.csv",
    index=False
)


# Membuat kelompok tahun
df["kelompok_tahun"] = pd.cut(
    df["started"],
    bins=[0, 2009, 2014, 2019, 2025],
    labels=[
        "Sebelum 2010",
        "2010-2014",
        "2015-2019",
        "2020 ke atas"
    ]
)

# Membuat tabel silang
pivot = pd.pivot_table(
    df,
    index="category",
    columns="kelompok_tahun",
    values="Youtuber",
    aggfunc="count",
    fill_value=0,
    observed=False
)

print("\nTabel Silang Kategori dan Kelompok Tahun")
print(pivot)

# Menyimpan hasil tabel silang
pivot.to_csv(
    "hasil_analisis/pivot.csv"
)
