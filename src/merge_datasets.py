from pathlib import Path
import pandas as pd
from src.data_processing import (
    filter_energy_data,
    merge_energy_co2
)

project_folder = Path(__file__).resolve().parent.parent

energy_df = pd.read_csv(
    project_folder / "data" / "owid-energy-data.csv"
)

co2_df = pd.read_csv(
    project_folder / "data" / "owid-co2-data.csv"
)

countries = ["Italy", "Kazakhstan", "Germany", "China"]

# Filter both datasets
energy_selected = filter_energy_data(
    energy_df, countries, 2000, 2025
)

co2_selected = filter_energy_data(
    co2_df, countries, 2000, 2025
)

# Merge datasets
merged_data = merge_energy_co2(
    energy_selected, co2_selected
)


print("\nEnergy dataset shape:")
print(energy_selected.shape)

print("\nCO2 dataset shape:")
print(co2_selected.shape)

print("\nMerged dataset shape:")
print(merged_data.shape)

print("\nMerged data:")
print(
    merged_data[
        [
            "country",
            "year",
            "renewables_share_elec",
            "gdp",
            "co2",
            "co2_per_capita"
        ]
    ].head(10)
)

print("\nMissing CO2 values:")
print(merged_data["co2"].isna().sum())

print("\nDuplicate country-year records:")
print(
    merged_data.duplicated(
        subset=["country", "year"]
    ).sum()
)