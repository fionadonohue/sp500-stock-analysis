import pandas as pd

df = pd.read_csv("data/sp500_sample.csv")

numerical_columns = ["Close", "Volume", "Daily Return (%)"]

for column in numerical_columns:
    print("\n", column)
    print("Mean:", df[column].mean())
    print("Median:", df[column].median())
    print("Minimum:", df[column].min())
    print("Maximum:", df[column].max())
    print("Variance:", df[column].var())
    print("Missing values:", df[column].isna().sum())



"""Analyze the categorical variable"""
print("\nSector counts:")
print(df["GICS Sector"].value_counts())

print("\nSector percentages:")
print(df["GICS Sector"].value_counts(normalize=True) * 100)
print("Missing sectors:", df["GICS Sector"].isna().sum())

"""Relationship between variables"""
print("\Correlation between volume and daily return:")
print(df["Volume"].corr(df["Daily Return (%)"]))

