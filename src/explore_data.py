from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Find the CSV file in our project
project_folder = Path(__file__).resolve().parent.parent
(project_folder / "figures").mkdir(exist_ok=True)
file_path = project_folder / "data" / "owid-energy-data.csv"

# Load the dataset
df = pd.read_csv(file_path)

# Explore the dataset
print("Dataset shape:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())



# Select the countries for our analysis
countries = ["Italy", "Kazakhstan", "Germany", "China"]

# Keep only the selected countries
selected_data = df[df["country"].isin(countries)]

# Keep data from 2000 to 2025
selected_data = selected_data[
    selected_data["year"].between(2000, 2025)
]

# Choose the columns we need
selected_data = selected_data[
    ["country", "year", "renewables_share_elec"]
]

# Show the first 10 rows
print("\nSelected energy data:")
print(selected_data.head(10))

# Check how many rows we selected
print("\nNumber of rows:", len(selected_data))





# Create a figure
plt.figure(figsize=(11, 6))

# Draw a separate line for each country
for country in countries:
    country_data = selected_data[
        selected_data["country"] == country
    ].sort_values("year")

    plt.plot(
        country_data["year"],
        country_data["renewables_share_elec"],
        marker="o",
        markersize=3,
        label=country
    )

# Add labels and a title
plt.title("Renewable Electricity Share by Country")
plt.xlabel("Year")
plt.ylabel("Renewable electricity (%)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

# Save the graph
output_path = project_folder / "figures" / "renewable_energy_trends.png"
plt.savefig(output_path, dpi=150)

# Display the graph
plt.show()





print("\nRenewable electricity statistics:")

for country in countries:
    country_data = selected_data[
        selected_data["country"] == country
    ]

    values = country_data["renewables_share_elec"].dropna().to_numpy()

    if len(values) == 0:
        print(f"{country}: No available data")
        continue

    average = np.mean(values)
    minimum = np.min(values)
    maximum = np.max(values)

    print(f"\n{country}")
    print(f"Average: {average:.2f}%")
    print(f"Minimum: {minimum:.2f}%")
    print(f"Maximum: {maximum:.2f}%")




# Calculate average renewable electricity share
average_by_country = (
    selected_data.groupby("country")["renewables_share_elec"]
    .mean()
    .sort_values(ascending=False)
)

# Create a bar chart
plt.figure(figsize=(9, 5))

plt.bar(
    average_by_country.index,
    average_by_country.values,
    color=["#2A9D8F", "#457B9D", "#E9C46A", "#E76F51"]
)

plt.title("Average Renewable Electricity Share (2000-2025)")
plt.xlabel("Country")
plt.ylabel("Average renewable electricity (%)")
plt.ylim(0, average_by_country.max() * 1.15)
plt.grid(axis="y", alpha=0.3)

# Add percentage labels
for index, value in enumerate(average_by_country.values):
    plt.text(index, value + 0.5, f"{value:.1f}%", ha="center")

plt.tight_layout()

# Save the second chart
output_path = project_folder / "figures" / "average_renewables.png"
plt.savefig(output_path, dpi=150)

plt.show()



print("\nChange in renewable electricity share:")

for country in countries:
    country_data = selected_data[
        selected_data["country"] == country
    ].sort_values("year")

    country_data = country_data.dropna(
        subset=["renewables_share_elec"]
    )

    if len(country_data) < 2:
        print(f"{country}: Insufficient data")
        continue

    first_value = country_data.iloc[0]["renewables_share_elec"]
    last_value = country_data.iloc[-1]["renewables_share_elec"]

    change = last_value - first_value

    print(f"{country}: {change:+.2f} percentage points")