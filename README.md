
# 🌍 Global Energy Transition Dashboard

An interactive Python dashboard and Jupyter Notebook for exploring energy production, electricity generation, energy consumption, CO₂ emissions, and economic development in **Italy, Kazakhstan, Germany, and China** from 2000 to 2025.

## Project Overview

**Project Topic: Powering the Planet**

This project investigates how countries produce and consume energy, how their electricity generation mix has evolved, and how economic development relates to environmental performance.

The project combines an interactive **Streamlit dashboard** with a **Jupyter Notebook** for reproducible data analysis, statistical calculations, data validation, and visualization.

## Research Questions

1. How has renewable electricity share changed over time?
2. How has the electricity generation mix evolved?
3. How do energy production and consumption differ across countries?
4. How have CO₂ emissions changed over time?
5. How are GDP and population related to CO₂ emissions?
6. Which countries achieved economic growth while reducing emissions?
7. What correlations exist between energy, economic, and environmental indicators?

## Dashboard Features

| Section | Description |
|---|---|
| Overview | Key performance indicators, research questions, findings, and methodology |
| Energy Trends | Renewable electricity trends and latest-year comparisons |
| Country Comparison | Average renewable electricity shares and changes over time |
| Electricity Mix | Stacked area charts of coal, oil, gas, nuclear energy, and renewables |
| Energy Consumption | Primary energy consumption, consumption per capita, electricity generation, demand, and energy intensity |
| CO₂ Emissions | Total emissions, emissions per capita, and emissions per GDP |
| Economy & Environment | Scatter plots, economic decoupling analysis, and correlation heatmaps |
| Statistical Analysis | Mean, median, population standard deviation, minimum, and maximum |
| Data Explorer | Interactive data table, indicator selection, and CSV export |
| Data Quality | Missing-value and duplicate-record checks |

Users can select countries, adjust the year range, and explore different indicators using interactive controls.

## Data Sources

The project uses two publicly available datasets from Our World in Data:

- [OWID Energy Dataset](https://github.com/owid/energy-data)
- [OWID CO₂ Dataset](https://github.com/owid/co2-data)

### Dataset Overview

| Dataset | Rows | Columns |
|---|---:|---:|
| Original Energy Dataset | 23,377 | 130 |
| Original CO₂ Dataset | 56,269 | 79 |
| Integrated and Filtered Dataset | 104 | 133 |

The datasets are merged using `country` and `year` as common identifiers through a validated one-to-one left join.

### Scope of Analysis

- Countries: Italy, Kazakhstan, Germany, and China
- Period: 2000–2025, subject to data availability
- Unit of observation: one country in one year
- Total observations: 104
- Indicators and identifiers included in the data quality assessment: 17
- Missing values in the selected columns: 45
- Duplicate country-year records: 0

Missing values are excluded where necessary rather than replaced with zeros.

## Methodology

The analytical workflow consists of:

1. Loading and inspecting CSV datasets.
2. Filtering observations by country and year.
3. Integrating energy and CO₂ data.
4. Checking missing values and duplicate records.
5. Calculating descriptive statistics using NumPy.
6. Analyzing historical trends and cross-country differences.
7. Visualizing electricity generation, consumption, and emissions.
8. Investigating economic growth and emissions decoupling.
9. Calculating Pearson correlation coefficients.
10. Presenting results through an interactive dashboard.

Reusable functions are implemented in separate Python modules to improve modularity and maintainability.

## Key Findings

### Renewable Electricity Transition

Changes in renewable electricity share between 2000 and 2025:

| Country | Average Share (%) | Change (percentage points) |
|---|---:|---:|
| Germany | 26.35 | +52.87 |
| Italy | 30.95 | +29.93 |
| China | 22.35 | +20.40 |
| Kazakhstan | 11.41 | +0.28 |

Germany achieved the largest increase in renewable electricity share, while Italy recorded the highest average share over the analyzed period.

![Renewable Electricity Trends](figures/renewable_energy_trends.png)

![Average Renewable Electricity Share](figures/average_renewables.png)

### Electricity Mix

- Germany demonstrates a substantial transition towards renewable electricity and away from coal and nuclear energy.
- Italy has increased its renewable electricity share.
- China has expanded renewable electricity generation, although coal remains its dominant electricity source.
- Kazakhstan remains heavily dependent on coal.

### Energy Consumption

China experienced the largest increase in total primary energy consumption among the selected countries.

Germany and Italy showed an overall decline in energy consumption per capita.

Total consumption and consumption per capita provide different perspectives on national energy use.

### Economic Growth and CO₂ Emissions

GDP and CO₂ emissions changes between 2000 and 2022:

| Country | GDP Growth (%) | CO₂ Change (%) | Classification |
|---|---:|---:|---|
| Italy | +14.61 | -28.28 | Absolute Decoupling |
| Kazakhstan | +252.79 | +92.93 | Relative Decoupling |
| Germany | +43.81 | -25.47 | Absolute Decoupling |
| China | +353.01 | +219.63 | Relative Decoupling |

**Absolute decoupling:** GDP increases while CO₂ emissions decrease.

**Relative decoupling:** GDP increases while emissions remain unchanged or increase more slowly than GDP.

Italy and Germany achieved absolute decoupling, while China and Kazakhstan achieved relative decoupling over the analyzed period.

### Correlation Analysis

Pearson correlation is used to investigate relationships between economic, energy, and environmental indicators.

For Italy, the analysis of 23 complete yearly observations shows:

- Renewable electricity share and CO₂ emissions: -0.98.
- Primary energy consumption and CO₂ emissions: +0.99.

These correlations describe historical linear relationships and do not establish causation.

## Jupyter Notebook

[Open Energy Analysis Notebook](notebooks/energy_analysis.ipynb)

The notebook documents the analytical workflow, including:

- Loading, filtering, and merging both datasets.
- Data cleaning and validation.
- Exploratory data analysis.
- Renewable electricity trends.
- Descriptive statistical analysis.
- Cross-country comparisons.
- Electricity generation mix.
- Energy consumption analysis.
- CO₂ emissions analysis.
- GDP and population scatter plots.
- Economic decoupling analysis.
- Pearson correlation matrices and heatmaps.
- Final conclusions and limitations.

The notebook complements the interactive dashboard by providing a reproducible, step-by-step analysis.

## Technologies

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| Pandas | Data loading, merging, filtering, and aggregation |
| NumPy | Numerical and statistical calculations |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Reproducible exploratory analysis |
| Git and GitHub | Version control and project documentation |

## Project Structure

```text
global-energy-dashboard/
├── app.py
├── data/
│   ├── owid-energy-data.csv
│   └── owid-co2-data.csv
├── figures/
│   ├── average_renewables.png
│   └── renewable_energy_trends.png
├── notebooks/
│   └── energy_analysis.ipynb
├── src/
│   ├── analysis.py
│   ├── data_processing.py
│   ├── explore_data.py
│   ├── explore_co2.py
│   ├── inspect_dataset.py
│   └── merge_datasets.py
├── test_analysis.py
├── test_data_processing.py
├── test_setup.py
├── requirements.txt
├── .gitignore
└── README.md
```

### Python Modules

| File | Purpose |
|---|---|
| app.py | Main Streamlit application |
| src/analysis.py | Reusable descriptive statistical functions |
| src/data_processing.py | Data filtering and dataset integration |
| src/explore_data.py | Initial energy data exploration and visualization |
| src/explore_co2.py | CO₂ dataset exploration |
| src/inspect_dataset.py | Data inspection and electricity mix validation |
| src/merge_datasets.py | Dataset integration and validation |

## Installation

Python 3.12 is recommended.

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

On macOS or Linux:

```bash
source .venv/bin/activate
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

The application should open in a browser at:

http://localhost:8501

Use the sidebar to navigate between the ten dashboard sections and select countries and years.

## Run the Jupyter Notebook

Open the project in Visual Studio Code.

1. Install the Python and Jupyter extensions.
2. Open `notebooks/energy_analysis.ipynb`.
3. Select the project's Python virtual environment as the notebook kernel.
4. Restart the kernel and choose **Run All**.
5. Review the generated tables, charts, and conclusions.

## Run the Exploratory Scripts

The individual data exploration scripts can also be executed from the project directory:

```bash
python -m src.explore_data
python -m src.explore_co2
python -m src.inspect_dataset
python -m src.merge_datasets
```

## Testing

The project includes automated tests for statistical calculations and data processing.

Run:

```bash
python test_analysis.py
python test_data_processing.py
python test_setup.py
```

### Test Coverage

| Test | Purpose |
|---|---|
| Statistical calculations | Validate mean, median, standard deviation, minimum, and maximum |
| Missing values | Verify correct handling of NaN values |
| Empty and invalid values | Verify handling of empty arrays and non-finite values |
| Data filtering | Validate country and year selection |
| Dataset merging | Verify left-join behavior |
| Invalid year range | Verify error handling for incorrect year ranges |
| Duplicate keys | Verify one-to-one merge validation |

The statistical and data-processing test scripts contain seven test functions in total.

## Error Handling

The project includes checks for:

- Missing dataset files.
- CSV parsing and encoding errors.
- Missing required columns.
- Invalid year ranges.
- Duplicate merge keys.
- Empty data selections.
- Insufficient observations for statistical analysis.
- Missing indicator values.

## Limitations

- The analysis focuses on four countries and is not representative of the entire world.
- Electricity generation mix is different from the total energy mix.
- GDP-related indicators are available only until 2022.
- Primary energy consumption and consumption per capita are available until 2024.
- Kazakhstan's electricity mix data for 2025 are incomplete.
- Pearson correlation measures linear relationships and does not imply causation.
- Economic decoupling is assessed using changes between two endpoints.
- Historical patterns do not guarantee future outcomes.

## Future Improvements

- Expand the analysis to additional countries.
- Compare solar, wind, and hydropower separately.
- Include energy prices and energy policy indicators.
- Investigate the effects of energy policies on emissions.
- Explore forecasting methods for future energy transition trends.

## Conclusion

The results demonstrate that energy transition pathways differ substantially across countries.

Germany and Italy have made significant progress towards renewable electricity and reducing CO₂ emissions, while China and Kazakhstan face different challenges related to energy demand and dependence on fossil fuels.

The combination of modular Python code, reproducible notebook analysis, automated tests, and interactive visualizations provides a practical framework for exploring energy and environmental data.

## Author

**Aktoty Zhappar**

University of Milan

Coding for Data Science and Data Management — Python Project

## Data Attribution

Data provided by Our World in Data and its underlying data providers.

- https://github.com/owid/energy-data
- https://github.com/owid/co2-data
