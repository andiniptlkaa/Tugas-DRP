import pandas as pd

df = pd.read_csv("most_subscribed_youtube_channels.csv")

print(df.shape)
print(df.head())

#cek kesehatan data
df.info()
print(df.isna().sum())

#cek duplicate
print("jumlah data duplicate",df.duplicated().sum())

#cek penulisan
print(df["Youtuber"].value_counts())

#cek kolom dengan type float atau int
print(df[["rank","started"]].describe())