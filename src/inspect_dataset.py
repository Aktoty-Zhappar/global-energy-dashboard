from pathlib import Path
import pandas as pd

# Load the dataset
project_folder = Path(__file__).resolve().parent.parent
file_path = project_folder / "data" / "owid-energy-data.csv"

df = pd.read_csv(file_path)

# Select countries and years
countries = ["Italy", "Kazakhstan", "Germany", "China"]

selected_data = df[
    df["country"].isin(countries)
    & df["year"].between(2000, 2025)
].copy()

# Select indicators for the extended analysis
columns = [
    "country",
    "year",
    "population",
    "gdp",
    "coal_share_elec",
    "gas_share_elec",
    "oil_share_elec",
    "nuclear_share_elec",
    "renewables_share_elec",
    "solar_share_elec",
    "wind_share_elec",
    "hydro_share_elec",
    "biofuel_share_elec",
    "other_renewables_share_elec_exc_biofuel",
    "primary_energy_consumption",
    "energy_per_capita",
    "energy_per_gdp",
    "electricity_generation",
    "electricity_demand",
    "fossil_share_energy",
    "renewables_share_energy",
    "low_carbon_share_elec",
    "carbon_intensity_elec",
    "greenhouse_gas_emissions"
]

selected_data = selected_data[columns]

# Display dataset dimensions
print("Dataset shape:", selected_data.shape)

# Check missing values
print("\nMissing values by column:")
print(selected_data.isna().sum())

# Check missing values by country
print("\nMissing values by country:")
print(
    selected_data.groupby("country").apply(
        lambda group: group.isna().sum(),
        include_groups=False
    ).T
)

# Display descriptive statistics
print("\nDescriptive statistics:")
print(selected_data.describe().T)

# Check duplicate country-year observations
print("\nDuplicate country-year records:")
print(
    selected_data.duplicated(
        subset=["country", "year"]
    ).sum()
)


# Identify years with missing observations
print("\nYears with missing data:")

for column in [
    "gdp",
    "energy_per_gdp",
    "primary_energy_consumption",
    "energy_per_capita",
    "nuclear_share_elec"
]:
    print(f"\n{column}:")

    missing_data = selected_data[
        selected_data[column].isna()
    ]

    print(
        missing_data[["country", "year"]]
        .to_string(index=False)
    )


# Validate electricity mix
mix_columns = [
    "coal_share_elec",
    "gas_share_elec",
    "oil_share_elec",
    "nuclear_share_elec",
    "renewables_share_elec"
]

mix_total = selected_data[mix_columns].sum(
    axis=1,
    min_count=len(mix_columns)
)

print("\nElectricity mix total:")
print(mix_total.describe())

print("\nIncomplete or inconsistent electricity mix:")

invalid_mix = (
    mix_total.isna()
    | ((mix_total - 100).abs() > 0.1)
)

print(
    selected_data.loc[
        invalid_mix,
        ["country", "year"] + mix_columns
    ].to_string(index=False)
)