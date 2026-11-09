
import pandas as pd
from src.data_processing import filter_energy_data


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


if __name__ == "__main__":
    test_filter_energy_data()
