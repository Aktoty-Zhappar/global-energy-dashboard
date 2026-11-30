import pandas as pd


def filter_energy_data(df, countries, start_year, end_year):
    """
    Filter energy data by selected countries and year range.

    Parameters:
        df: Input pandas DataFrame.
        countries: List of selected countries.
        start_year: First year of the selected period.
        end_year: Last year of the selected period.

    Returns:
        A copy of the filtered DataFrame.
    """

    if start_year > end_year:
        raise ValueError(
            "Start year must not exceed end year."
        )

    filtered = df[
        (df["country"].isin(countries))
        & (df["year"].between(start_year, end_year))
    ]

    return filtered.copy()


def merge_energy_co2(energy_df, co2_df):
    """
    Merge energy and CO2 datasets by country and year.

    Parameters:
        energy_df: Energy dataset as a pandas DataFrame.
        co2_df: CO2 emissions dataset as a pandas DataFrame.

    Returns:
        A merged DataFrame preserving all energy records.

    Raises:
        pandas.errors.MergeError: If country-year keys
        are not unique.
    """

    co2_columns = [
        "country",
        "year",
        "co2",
        "co2_per_capita",
        "co2_per_gdp"
    ]

    return pd.merge(
        energy_df,
        co2_df[co2_columns],
        on=["country", "year"],
        how="left",
        validate="one_to_one"
    )