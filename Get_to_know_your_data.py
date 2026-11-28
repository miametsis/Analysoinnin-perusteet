import pandas as pd

df = pd.read_csv("openpowerlifting.csv")

print(df.head())
print(df.tail())
print(df.shape)
print(df.columns)
df.info()
print(df.describe())
print(df.isnull().sum())
print(df.nunique())
print(df["Sex"].value_counts())


