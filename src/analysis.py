
import numpy as np


def calculate_statistics(values):
    """Calculate descriptive statistics for numeric values."""

    clean_values = np.asarray(values, dtype=float)
    clean_values = clean_values[~np.isnan(clean_values)]

    if clean_values.size == 0:
        return None

    return {
        "Mean (%)": round(float(np.mean(clean_values)), 2),
        "Median (%)": round(float(np.median(clean_values)), 2),
        "Std Deviation": round(float(np.std(clean_values)), 2),
        "Minimum (%)": round(float(np.min(clean_values)), 2),
        "Maximum (%)": round(float(np.max(clean_values)), 2)
    }
