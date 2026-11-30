
import pandas as pd
from src.data_processing import filter_energy_data, merge_energy_co2


def test_filter_energy_data():
    """Check country and year filtering."""

    test_df = pd.DataFrame({
        "country": ["Italy", "Italy", "Germany", "China"],
        "year": [2020, 2021, 2020, 2022],
        "renewables_share_elec": [40, 42, 45, 30]
    })

    result = filter_energy_data(
        test_df,
        ["Italy"],
        2020,
        2021
    )

    assert len(result) == 2
    assert set(result["country"]) == {"Italy"}
    assert set(result["year"]) == {2020, 2021}

    print("All data filtering tests passed!")


def test_merge_energy_co2():
    """Check that energy and CO2 datasets merge correctly."""

    energy_df = pd.DataFrame({
        "country": ["Italy", "Germany"],
        "year": [2020, 2020],
        "renewables_share_elec": [40, 45]
    })

    co2_df = pd.DataFrame({
        "country": ["Italy"],
        "year": [2020],
        "co2": [300],
        "co2_per_capita": [5.0],
        "co2_per_gdp": [0.2]
    })

    result = merge_energy_co2(energy_df, co2_df)

    assert len(result) == 2
    assert "co2" in result.columns

    italy = result[result["country"] == "Italy"]
    germany = result[result["country"] == "Germany"]

    assert italy["co2"].iloc[0] == 300
    assert pd.isna(germany["co2"].iloc[0])

    print("Dataset merge test passed!")



def test_invalid_year_range():
    """Check that an invalid year range raises an error."""

    test_df = pd.DataFrame({
        "country": ["Italy"],
        "year": [2020]
    })

    try:
        filter_energy_data(
            test_df,
            ["Italy"],
            2025,
            2000
        )

    except ValueError:
        print("Invalid year range test passed!")

    else:
        raise AssertionError(
            "Expected ValueError was not raised."
        )


def test_duplicate_keys():
    """Check that duplicate country-year keys raise an error."""

    energy_df = pd.DataFrame({
        "country": ["Italy"],
        "year": [2020]
    })

    co2_df = pd.DataFrame({
        "country": ["Italy", "Italy"],
        "year": [2020, 2020],
        "co2": [300, 310],
        "co2_per_capita": [5.0, 5.2],
        "co2_per_gdp": [0.2, 0.21]
    })

    try:
        merge_energy_co2(energy_df, co2_df)

    except pd.errors.MergeError:
        print("Duplicate keys test passed!")

    else:
        raise AssertionError(
            "Expected MergeError was not raised."
        )



if __name__ == "__main__":
    test_filter_energy_data()
    test_merge_energy_co2()
    test_invalid_year_range()
    test_duplicate_keys()
