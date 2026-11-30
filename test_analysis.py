
import numpy as np
from src.analysis import calculate_statistics


def test_calculate_statistics():
    """Check that statistical calculations are correct."""

    values = np.array([10, 20, 30, 40, 50])

    result = calculate_statistics(values)

    assert result["Mean (%)"] == 30.0
    assert result["Median (%)"] == 30.0
    assert result["Std Deviation"] == 14.14
    assert result["Minimum (%)"] == 10.0
    assert result["Maximum (%)"] == 50.0

    print("All statistical tests passed!")


def test_missing_values():
    """Check that missing values are excluded."""

    values = np.array([10, np.nan, 20, 30])

    result = calculate_statistics(values)

    assert result["Mean (%)"] == 20.0
    assert result["Median (%)"] == 20.0

    print("Missing values test passed!")


def test_empty_values():
    """Check handling of empty and invalid data."""

    assert calculate_statistics([]) is None
    assert calculate_statistics([np.nan]) is None
    assert calculate_statistics([np.inf]) is None

    print("Empty and invalid values tests passed!")


if __name__ == "__main__":
    test_calculate_statistics()
    test_missing_values()
    test_empty_values()
