
import numpy as np


def calculate_statistics(values):
    """
    Calculate descriptive statistics for numeric values.

    Parameters:
        values: Array-like collection of numeric values.

    Returns:
        Dictionary containing mean, median, population
        standard deviation, minimum and maximum.
        Returns None if no valid values are available.

    Notes:
        Missing and infinite values are excluded.
        Results are rounded to two decimal places.
    """

    clean_values = np.asarray(values, dtype=float)
    clean_values = clean_values[np.isfinite(clean_values)]

    if clean_values.size == 0:
        return None

    return {
        "Mean (%)": round(float(np.mean(clean_values)), 2),
        "Median (%)": round(float(np.median(clean_values)), 2),
        "Std Deviation": round(float(np.std(clean_values, ddof=0)), 2),
        "Minimum (%)": round(float(np.min(clean_values)), 2),
        "Maximum (%)": round(float(np.max(clean_values)), 2)
    }
