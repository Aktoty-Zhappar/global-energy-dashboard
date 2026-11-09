
# Global Energy Transition Dashboard

## Project Overview

An interactive Python dashboard for analyzing renewable
electricity trends in Italy, Kazakhstan, Germany, and China
between 2000 and 2025.

## Data Source

Our World in Data — Energy Dataset.

https://github.com/owid/energy-data

Main indicator: `renewables_share_elec`, representing the
percentage of electricity generated from renewable sources.

## Technologies

- Python
- Pandas — data loading and filtering
- NumPy — statistical analysis
- Matplotlib — data visualization
- Streamlit — interactive dashboard

## Dashboard Features

- Overview with key performance indicators
- Renewable electricity trends
- Country comparison
- Statistical analysis
- Data exploration and CSV download
- Data quality checks
- Interactive country and year filters

## How to Run

1. Install the dependencies:

   pip install -r requirements.txt

2. Run the application:

   streamlit run app.py

3. Open the local URL shown in the terminal.

## Testing

Run the following commands:

    python test_analysis.py
    python test_data_processing.py

## Project Structure

- `app.py` — Streamlit interface
- `src/data_processing.py` — data filtering
- `src/analysis.py` — statistical calculations
- `data/` — energy dataset
- `requirements.txt` — dependencies
