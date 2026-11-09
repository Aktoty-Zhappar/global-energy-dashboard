
import pandas as pd


def filter_energy_data(df, countries, start_year, end_year):
    """Filter energy data by selected countries and year range."""

    filtered = df[
        (df["country"].isin(countries))
        & (df["year"].between(start_year, end_year))
    ]

    return filtered.copy()
