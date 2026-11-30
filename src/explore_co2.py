from pathlib import Path
import pandas as pd

# Locate the dataset
project_folder = Path(__file__).resolve().parent.parent

file_path = project_folder / "data" / "owid-co2-data.csv"

# Load the dataset
df = pd.read_csv(file_path)

# Explore the dataset
print("Dataset shape:", df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nColumn names:")
for column in df.columns:
    print(column)



# Select countries
countries = ["Italy", "Kazakhstan", "Germany", "China"]

# Select relevant columns
columns = [
    "country",
    "year",
    "population",
    "gdp",
    "co2",
    "co2_per_capita",
    "co2_per_gdp"
]

# Filter the dataset
selected_data = df[
    (df["country"].isin(countries))
    & (df["year"].between(2000, 2025))
][columns].copy()

print("\nFiltered dataset shape:")
print(selected_data.shape)

print("\nSelected data:")
print(selected_data.head(10))



print("\nMissing values by column:")
print(selected_data.isna().sum())

print("\nMissing values by country:")
print(
    selected_data.groupby("country")
    .agg(lambda x: x.isna().sum())
)

print("\nDuplicate country-year records:")
print(
    selected_data.duplicated(
        subset=["country", "year"]
    ).sum()
)

print("\nDescriptive statistics:")
print(selected_data.describe())


print("\nLatest available years:")

for column in ["co2", "co2_per_capita", "gdp", "co2_per_gdp"]:
    print(f"\n{column}:")

    valid_data = selected_data.dropna(subset=[column])

    print(
        valid_data.groupby("country")["year"].max()
    )