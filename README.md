# 🌍 Global Energy Transition Dashboard

An interactive Python dashboard and Jupyter Notebook for exploring renewable electricity trends in **Italy, Kazakhstan, Germany, and China** from 2000 to 2025.

## Project Overview

This project investigates how the share of electricity generated from renewable sources has changed across four countries.

It combines an interactive **Streamlit dashboard** with a **Jupyter Notebook** for exploratory data analysis, statistical calculations, data validation, and visualization.

The project was developed using Python, Pandas, NumPy, and Matplotlib.

## Dashboard Features

| Section | Description |
|---|---|
| Overview | Key performance indicators and main findings |
| Energy Trends | Line charts showing renewable electricity trends |
| Country Comparison | Comparison of average shares and changes over time |
| Statistical Analysis | Mean, median, standard deviation, minimum, and maximum |
| Data Explorer | Interactive data table and CSV export |
| Data Quality | Missing-value and duplicate-record checks |

Users can select countries and adjust the year range using interactive sidebar filters.

## Data Source

**Our World in Data — Energy Dataset**

https://github.com/owid/energy-data

Main indicator: `renewables_share_elec`

This indicator represents the percentage of electricity generated from renewable sources.

The analysis covers 2000–2025 and includes 104 country-year observations across four countries.

## Key Findings

The change in renewable electricity share between 2000 and 2025 was approximately:

| Country | Change (percentage points) |
|---|---:|
| Germany | +52.87 |
| Italy | +29.93 |
| China | +20.40 |
| Kazakhstan | +0.28 |

Germany experienced the largest increase among the selected countries.

Correlation analysis also revealed strong positive linear relationships between year and renewable electricity share in Germany, Italy, and China.

Kazakhstan demonstrated a much weaker linear relationship over the same period.

These findings describe historical patterns and do not establish causation.

## Jupyter Notebook

The project includes an exploratory analysis notebook:

[Open Energy Analysis Notebook](notebooks/energy_analysis.ipynb)

The notebook demonstrates:

1. Data loading and inspection
2. Data cleaning and validation
3. Exploratory data analysis
4. Renewable electricity trend visualization
5. Descriptive statistical analysis
6. Renewable electricity growth analysis
7. Pearson correlation analysis
8. Interpretation and final conclusions
9. Limitations and future improvements

The notebook complements the interactive dashboard by documenting the analytical workflow step by step.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data loading, transformation, and filtering |
| NumPy | Statistical calculations |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Reproducible exploratory analysis |
| Git and GitHub | Version control and project documentation |

## Project Structure

```text
global-energy-dashboard/
├── app.py
├── data/
│   └── owid-energy-data.csv
├── figures/
│   ├── average_renewables.png
│   └── renewable_energy_trends.png
├── notebooks/
│   └── energy_analysis.ipynb
├── src/
│   ├── analysis.py
│   ├── data_processing.py
│   └── explore_data.py
├── test_analysis.py
├── test_data_processing.py
├── test_setup.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Aktoty-Zhappar/global-energy-dashboard.git
cd global-energy-dashboard
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run the Streamlit Dashboard

From the project directory, run:

```bash
python -m streamlit run app.py
```

The application should open in a browser, usually at:

http://localhost:8501

Use the sidebar to navigate between the dashboard sections and select countries or years.

## Run the Jupyter Notebook

Open the project in Visual Studio Code.

1. Install the Python and Jupyter extensions.
2. Open `notebooks/energy_analysis.ipynb`.
3. Select the project's Python virtual environment as the notebook kernel.
4. Choose **Run All** to execute the analysis.

## Testing

The project includes tests for statistical calculations and data processing.

Run:

```bash
python test_analysis.py
python test_data_processing.py
python test_setup.py
```

The tests help verify that the analysis and data-processing components work as expected.

## Limitations

- The analysis focuses on four countries.
- Renewable electricity share is different from total renewable energy consumption.
- Correlation does not imply causation.
- Historical patterns do not guarantee future outcomes.

## Future Improvements

- Expand the analysis to additional countries.
- Compare solar, wind, and hydropower separately.
- Include electricity generation measured in TWh.
- Explore relationships with GDP, population, and CO2 emissions.
- Add further interactive visualizations and forecasting methods.

## Author

**Aktoty Zhappar**

University of Milan

Coding for Data Science and Data Management — Python Project

## Data Attribution

Energy data: Our World in Data

https://github.com/owid/energy-data
