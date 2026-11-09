
import numpy as np
from src.analysis import calculate_statistics


def test_calculate_statistics():
    """Check that statistical calculations are correct."""

    values = np.array([10, 20, 30, 40, 50])

    result = calculate_statistics(values)

    assert result["Mean (%)"] == 30.0
    assert result["Median (%)"] == 30.0
    assert result["Minimum (%)"] == 10.0
    assert result["Maximum (%)"] == 50.0

    print("All statistical tests passed!")


if __name__ == "__main__":
    test_calculate_statistics()
