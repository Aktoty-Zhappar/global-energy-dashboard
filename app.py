from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from src.data_processing import (
    filter_energy_data,
    merge_energy_co2
)
from src.analysis import calculate_statistics


st.set_page_config(
    page_title="Global Energy Dashboard",
    page_icon="🌍",
    layout="wide"
)


# Find and load the energy dataset
data_path = (
    Path(__file__).resolve().parent
    / "data"
    / "owid-energy-data.csv"
)

@st.cache_data
def load_data(data_path, co2_path):
    """Load and merge the energy and CO2 datasets."""

    energy_df = pd.read_csv(data_path)
    co2_df = pd.read_csv(co2_path)

    return merge_energy_co2(energy_df, co2_df)

try:
    co2_path = data_path.parent / "owid-co2-data.csv"

    df = load_data(data_path, co2_path)

except FileNotFoundError as error:
    st.error(f"Dataset not found: {error.filename}")
    st.stop()

except (pd.errors.ParserError, UnicodeError) as error:
    st.error(f"Unable to read the dataset: {error}")
    st.stop()

except (KeyError, pd.errors.MergeError) as error:
    st.error(f"Unable to merge the datasets: {error}")
    st.stop()


# Check required columns
required_columns = {
    "country",
    "year",
    "renewables_share_elec",
    "coal_share_elec",
    "gas_share_elec",
    "oil_share_elec",
    "nuclear_share_elec",
    "primary_energy_consumption",
    "energy_per_capita",
    "electricity_generation",
    "electricity_demand",
    "energy_per_gdp",
    "fossil_share_energy",
    "renewables_share_energy",
    "co2",
    "co2_per_capita",
    "co2_per_gdp",
    "gdp",
    "population"
} 

missing_columns = required_columns - set(df.columns)

if missing_columns:
    st.error(
        f"Required columns are missing: "
        f"{', '.join(sorted(missing_columns))}"
    )
    st.stop()



# Sidebar navigation
st.sidebar.title("🌍 Energy Dashboard")
st.sidebar.caption("Explore energy, emissions and economic development")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Overview",
        "📈 Energy Trends",
        "📊 Country Comparison",
        "⚡ Electricity Mix",
        "🔋 Energy Consumption",
        "🌍 CO₂ Emissions",
        "💰 Economy & Environment",
        "🧮 Statistical Analysis",
        "📋 Data Explorer",
        "✅ Data Quality"
    ]
)

st.sidebar.divider()
st.sidebar.subheader("Filters")

countries = ["Italy", "Kazakhstan", "Germany", "China"]

selected_countries = st.sidebar.multiselect(
    "Select countries:",
    options=countries,
    default=countries
)

if not selected_countries:
    st.warning("⚠️ Please select at least one country to continue.")
    st.stop()

year_range = st.sidebar.slider(
    "Select year range:",
    min_value=2000,
    max_value=2025,
    value=(2000, 2025)
)


# Filter data by country and year
filtered_data = filter_energy_data(
    df,
    selected_countries,
    year_range[0],
    year_range[1]
)






# PAGE 1: OVERVIEW
if page == "🏠 Overview":
    st.title("🌍 Global Energy Transition Dashboard")
    st.write(
        "An interactive exploration of energy production, "
        "energy consumption, renewable electricity, "
        "CO₂ emissions and economic development "
        "in Italy, Kazakhstan, Germany and China."
    )

    st.header("About this project")

    st.write(
        "This project investigates the global energy transition "
        "using energy and CO₂ emissions datasets from "
        "Our World in Data (OWID). "
        "The analysis covers four countries from 2000 to 2025, "
        "subject to data availability."
    )

    st.subheader("Research Questions")

    st.markdown("""
    - How has the electricity mix changed over time?
    - How do energy production and consumption differ across countries?
    - How have CO₂ emissions evolved?
    - How are GDP and population related to CO₂ emissions?
    - Which countries achieved economic growth while reducing emissions?
    - What relationships exist between energy, economic and environmental indicators?
    """)

    # Key Performance Indicators
    st.subheader("Key Performance Indicators")

    col1, col2, col3, col4 = st.columns(4, gap="medium")

    with col1:
        with st.container(border=True):
            st.metric(
                "🌍 Countries",
                filtered_data["country"].nunique()
            )

    with col2:
        with st.container(border=True):
            st.metric(
                "📅 Years",
                filtered_data["year"].nunique()
            )

    with col3:
        with st.container(border=True):
            average_share = filtered_data["renewables_share_elec"].mean()

            st.metric(
                "⚡ Avg. Renewable Share",
                f"{average_share:.1f}%"
                if pd.notna(average_share) else "N/A"
            )

    with col4:
        with st.container(border=True):
            st.metric(
                "📊 Data Records",
                len(filtered_data)
            )

    st.caption(
        "Source: Our World in Data — Energy and CO₂ datasets. "
        "Average renewable share is calculated across "
        "the selected country-year observations."
    )

    # Key Insights
    st.divider()
    st.subheader("💡 Key Insights")

    insight_data = filtered_data.dropna(
        subset=["renewables_share_elec"]
    )

    if insight_data.empty:
        st.info("Select countries and years to see insights.")
    else:
        country_averages = (
            insight_data.groupby("country")["renewables_share_elec"]
            .mean()
        )

        top_country = country_averages.idxmax()
        top_average = country_averages.max()

        st.success(
            f"🏆 {top_country} has the highest average "
            f"renewable electricity share: {top_average:.1f}%."
        )

        country_changes = (
            insight_data.sort_values("year")
            .groupby("country")["renewables_share_elec"]
            .agg(["first", "last", "count"])
        )

        country_changes = country_changes[
            country_changes["count"] >= 2
        ].copy()

        if not country_changes.empty:
            country_changes["change"] = (
                country_changes["last"]
                - country_changes["first"]
            )

            fastest_country = country_changes["change"].idxmax()
            largest_change = country_changes["change"].max()

            st.info(
                f"📈 {fastest_country} has the largest change "
                f"in renewable electricity share: "
                f"{largest_change:+.1f} percentage points."
            )


    # Project Methodology
    st.divider()

    with st.expander("📚 Project Methodology", expanded=False):
        st.markdown("""
        ### Data Sources

        - [OWID Energy Dataset](https://github.com/owid/energy-data)
        - [OWID CO₂ Dataset](https://github.com/owid/co2-data)

        ### Data Processing

        - **Pandas:** loading, merging, filtering and grouping data.
        - **NumPy:** calculating descriptive statistics.
        - **Matplotlib:** creating charts and visualizations.
        - **Streamlit:** building the interactive dashboard.

        The datasets are merged using country and year
        as common identifiers.

        ### Analytical Methods

        - Descriptive statistics
        - Time-series analysis
        - Electricity mix analysis
        - Cross-country comparison
        - Scatter plots
        - Economic and emissions decoupling analysis
        - Pearson correlation analysis

        ### Analysis Period

        The project covers Italy, Kazakhstan, Germany
        and China from 2000 to 2025.

        GDP-related analyses are limited to available
        observations, ending in 2022.

        ### Data Quality and Limitations

        Missing values are excluded where necessary
        for each specific analysis.

        Correlation does not imply causation.

        The results describe the four selected countries
        and should not be generalized to the entire world.

        ### Interactive Features

        Users can select countries, adjust the year range,
        compare indicators and download filtered data.
        """)



    


# PAGE 2: ENERGY TRENDS
elif page == "📈 Energy Trends":
    st.header("📈 Renewable Electricity Trends")

    if filtered_data.empty:
        st.warning("No data available for the selected filters.")
    else:
        fig, ax = plt.subplots(figsize=(11, 5))

        for country in selected_countries:
            country_data = filtered_data[
                filtered_data["country"] == country
            ].sort_values("year")

            ax.plot(
                country_data["year"],
                country_data["renewables_share_elec"],
                label=country,
                linewidth=2
            )

        ax.set_title(
            f"Renewable Electricity Share "
            f"({year_range[0]}–{year_range[1]})"
        )
        ax.set_xlabel("Year")
        ax.set_ylabel("Renewable Electricity (%)")
        ax.legend()
        ax.grid(alpha=0.3)

        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

        
        st.divider()
        st.subheader("📌 Latest Year Analysis")

        latest_data = (
            filtered_data.dropna(
                subset=["renewables_share_elec"]
            )
            .sort_values("year")
            .groupby("country")
            .tail(1)
        )

        if not latest_data.empty:
            leader = latest_data.loc[
                latest_data["renewables_share_elec"].idxmax()
            ]

            st.metric(
                "🏆 Highest Latest Renewable Share",
                f"{leader['renewables_share_elec']:.1f}%",
                help=f"{leader['country']} ({int(leader['year'])})"
            )

            st.success(
                f"{leader['country']} has the highest latest "
                f"available renewable electricity share: "
                f"{leader['renewables_share_elec']:.1f}% "
                f"in {int(leader['year'])}."
            )

            
            st.subheader("📋 Latest Renewable Electricity by Country")

            latest_table = latest_data[
                ["country", "year", "renewables_share_elec"]
            ].copy()

            latest_table = latest_table.rename(
                columns={
                    "country": "Country",
                    "year": "Year",
                    "renewables_share_elec": "Renewable Share (%)"
                }
            )

            latest_table = latest_table.sort_values(
                "Renewable Share (%)",
                ascending=False
            )

            latest_table["Renewable Share (%)"] = (
                latest_table["Renewable Share (%)"].round(2)
            )

            st.dataframe(
                latest_table,
                use_container_width=True,
                hide_index=True
            )




# PAGE 3: COUNTRY COMPARISON
elif page == "📊 Country Comparison":
    st.header("📊 Country Comparison")

    # Average renewable electricity share
    average_data = (
        filtered_data.groupby("country")["renewables_share_elec"]
        .mean()
        .dropna()
        .sort_values(ascending=False)
    )

    st.subheader("Average Renewable Electricity Share")

    if not average_data.empty:
        fig2, ax2 = plt.subplots(figsize=(10, 5))

        bars = ax2.bar(
            average_data.index,
            average_data.values,
            color="#2A9D8F"
        )

        ax2.set_title(
            f"Average Renewable Electricity Share "
            f"({year_range[0]}–{year_range[1]})"
        )
        ax2.set_xlabel("Country")
        ax2.set_ylabel("Average renewable electricity (%)")
        ax2.set_ylim(0, max(average_data.values) * 1.2)
        ax2.grid(axis="y", alpha=0.3)
        ax2.bar_label(bars, fmt="%.1f%%", padding=3)

        fig2.tight_layout()
        st.pyplot(fig2)
        plt.close(fig2)
    else:
        st.warning("No data available for the selected countries.")

    # Change in renewable electricity share
    st.subheader("Change in Renewable Electricity Share")

    valid_data = filtered_data.dropna(
        subset=["renewables_share_elec"]
    )

    change_data = (
        valid_data.sort_values("year")
        .groupby("country")["renewables_share_elec"]
        .agg(["first", "last", "count"])
    )

    change_data = change_data[change_data["count"] >= 2].copy()
    change_data["change"] = (
        change_data["last"] - change_data["first"]
    )
    change_data = change_data.sort_values(
        "change", ascending=False
    )

    if not change_data.empty:
        fig3, ax3 = plt.subplots(figsize=(10, 5))

        colors = [
            "#2A9D8F" if value >= 0 else "#E76F51"
            for value in change_data["change"]
        ]

        bars = ax3.bar(
            change_data.index,
            change_data["change"],
            color=colors
        )

        ax3.axhline(0, color="black", linewidth=0.8)
        ax3.set_title("Change in Renewable Electricity Share")
        ax3.set_xlabel("Country")
        ax3.set_ylabel("Change (percentage points)")
        ax3.grid(axis="y", alpha=0.3)
        ax3.bar_label(bars, fmt="%+.1f", padding=3)

        fig3.tight_layout()
        st.pyplot(fig3)
        plt.close(fig3)
    else:
        st.info(
            "Select a period with at least two valid "
            "data points per country."
        )

    
    st.divider()
    st.subheader("💡 Country Comparison Insights")

    if not change_data.empty:
        top_growth_country = change_data["change"].idxmax()
        top_growth_value = change_data["change"].max()

        st.metric(
            "Largest Change",
            f"{top_growth_value:+.1f} pp",
            help=f"Country: {top_growth_country}"
        )

        st.info(
            f"{top_growth_country} recorded the largest "
            f"change in renewable electricity share "
            f"between the first and last available years "
            f"of the selected period: "
            f"{top_growth_value:+.1f} percentage points."
        )
    else:
        st.warning(
            "At least two valid yearly observations "
            "are needed to calculate changes."
        )


# ELECTRICITY MIX PAGE
elif page == "⚡ Electricity Mix":

    st.header("⚡ Electricity Mix Analysis")

    st.write(
        "Explore how electricity generation sources "
        "have evolved over time."
    )

    mix_country = st.selectbox(
        "Select a country:",
        selected_countries
    )




    mix_columns = [
        "coal_share_elec",
        "oil_share_elec",
        "gas_share_elec",
        "nuclear_share_elec",
        "renewables_share_elec"
    ]

    mix_data = filtered_data[
        filtered_data["country"] == mix_country
    ].sort_values("year")

    complete_mix = mix_data.dropna(subset=mix_columns)



    if complete_mix.empty:
        st.warning("No complete electricity mix data available.")

    else:
        latest_mix = complete_mix.iloc[-1]
        latest_year = int(latest_mix["year"])

        renewable_share = latest_mix["renewables_share_elec"]

        fossil_share = (
            latest_mix["coal_share_elec"]
            + latest_mix["oil_share_elec"]
            + latest_mix["gas_share_elec"]
        )

        nuclear_share = latest_mix["nuclear_share_elec"]

        st.caption(f"Latest complete data: {latest_year}")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("🌱 Renewables", f"{renewable_share:.2f}%")

        with col2:
            st.metric("🏭 Fossil Fuels", f"{fossil_share:.2f}%")

        with col3:
            st.metric("⚛️ Nuclear", f"{nuclear_share:.2f}%")
        fig, ax = plt.subplots(figsize=(11, 6))

        ax.stackplot(
            complete_mix["year"],
            complete_mix["coal_share_elec"],
            complete_mix["oil_share_elec"],
            complete_mix["gas_share_elec"],
            complete_mix["nuclear_share_elec"],
            complete_mix["renewables_share_elec"],
            labels=[
                "Coal",
                "Oil",
                "Gas",
                "Nuclear",
                "Renewables"
            ],
            colors=[
                "#525B66",
                "#A67C52",
                "#E9B949",
                "#527EAE",
                "#2A9D8F"
            ],
            alpha=0.9
        )

        ax.set_title(f"Electricity Generation Mix — {mix_country}")
        ax.set_xlabel("Year")
        ax.set_ylabel("Share of electricity (%)")
        ax.set_ylim(0, 100)
        ax.legend(loc="upper left")
        ax.grid(axis="y", alpha=0.2)

        fig.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        if len(complete_mix) < len(mix_data):
            st.info(
                "Years with incomplete electricity mix "
                "data are excluded from this chart."
            )




        st.subheader("Electricity Mix Ranking")

        ranking = latest_mix[mix_columns].astype(float)

        ranking.index = [
            "Coal",
            "Oil",
            "Gas",
            "Nuclear",
            "Renewables"
        ]

        ranking = ranking.sort_values(ascending=False)

        st.write(f"Electricity generation sources in {latest_year}")

        st.dataframe(
            ranking.round(2).reset_index().rename(
                columns={
                    "index": "Energy Source",
                    ranking.name: "Share (%)"
                }
            ),
            hide_index=True,
            use_container_width=True
        )


        source_colors = {
            "Coal": "#525B66",
            "Oil": "#A67C52",
            "Gas": "#E9B949",
            "Nuclear": "#527EAE",
            "Renewables": "#2A9D8F"
        }

        fig_rank, ax_rank = plt.subplots(figsize=(10, 4))

        bars = ax_rank.barh(
            ranking.index,
            ranking.values,
            color=[source_colors[source] for source in ranking.index]
        )

        ax_rank.invert_yaxis()
        ax_rank.set_xlim(0, 110)
        ax_rank.set_xlabel("Share of electricity (%)")
        ax_rank.set_title(f"Electricity Mix — {mix_country}, {latest_year}")

        ax_rank.bar_label(bars, fmt="%.2f%%", padding=5)
        ax_rank.grid(axis="x", alpha=0.2)

        fig_rank.tight_layout()

        st.pyplot(fig_rank)
        plt.close(fig_rank)



        dominant_source = ranking.idxmax()
        dominant_share = ranking.max()

        st.success(
            f"In {latest_year}, {dominant_source} was the "
            f"largest source of electricity in {mix_country}, "
            f"accounting for {dominant_share:.2f}% "
            "of total electricity generation."
        )




# ENERGY CONSUMPTION PAGE
elif page == "🔋 Energy Consumption":

    st.header("🔋 Energy Consumption Analysis")

    st.write(
        "Explore energy consumption patterns "
        "and energy efficiency across countries."
    )

    consumption_indicator = st.selectbox(
        "Select an energy indicator:",
        [
            "Primary Energy Consumption",
            "Energy Consumption per Capita",
            "Electricity Generation",
            "Electricity Demand",
            "Energy Intensity"
        ]
    )



    indicator_map = {
        "Primary Energy Consumption": (
            "primary_energy_consumption", "TWh"
        ),
        "Energy Consumption per Capita": (
            "energy_per_capita", "kWh per person"
        ),
        "Electricity Generation": (
            "electricity_generation", "TWh"
        ),
        "Electricity Demand": (
            "electricity_demand", "TWh"
        ),
        "Energy Intensity": (
            "energy_per_gdp", "kWh per unit of GDP"
        )
    }

    column_name, unit = indicator_map[consumption_indicator]



    consumption_data = filtered_data[
        ["country", "year", column_name]
    ].sort_values(["country", "year"])

    valid_data = consumption_data.dropna(
        subset=[column_name]
    )



    if valid_data.empty:
        st.warning(
            "No data available for the selected indicator."
        )

    else:
        country_colors = {
            "Italy": "#2A9D8F",
            "Germany": "#457B9D",
            "Kazakhstan": "#E9B949",
            "China": "#E76F51"
        }





        fig, ax = plt.subplots(figsize=(11, 5))

        
        
        
        
        
        
        
        
        
        
        
        
        for country in selected_countries:
            country_data = consumption_data[
                consumption_data["country"] == country
            ]

            if country_data[column_name].notna().any():
                ax.plot(
                    country_data["year"],
                    country_data[column_name],
                    label=country,
                    color=country_colors[country],
                    linewidth=2,
                    marker="o",
                    markersize=3
                )

        ax.set_title(consumption_indicator)
        ax.set_xlabel("Year")
        ax.set_ylabel(unit)
        ax.legend()
        ax.grid(alpha=0.2)

        fig.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

        st.caption(
            f"Available data: "
            f"{valid_data['year'].min()}–"
            f"{valid_data['year'].max()}"
        )


        st.subheader("Country Ranking")

        country_counts = valid_data.groupby("year")[
            "country"
        ].nunique()

        common_years = country_counts[
            country_counts == len(selected_countries)
        ].index

        if len(common_years) == 0:
            st.warning(
                "No common year with data for all selected countries."
            )

        else:
            latest_year = int(common_years.max())

            ranking = valid_data[
                valid_data["year"] == latest_year
            ].sort_values(column_name, ascending=False)

            st.write(f"Country comparison in {latest_year}")

            st.dataframe(
                ranking[["country", column_name]]
                .rename(columns={
                    "country": "Country",
                    column_name: f"Value ({unit})"
                })
                .round(2),
                hide_index=True,
                use_container_width=True
            )


            leader = ranking.iloc[0]

            st.info(
                f"In {latest_year}, {leader['country']} "
                f"had the highest {consumption_indicator.lower()} "
                f"among the selected countries, "
                f"with {leader[column_name]:,.2f} {unit}."
            )



# CO2 EMISSIONS PAGE
elif page == "🌍 CO₂ Emissions":

    st.header("🌍 CO₂ Emissions Analysis")

    st.write(
        "Explore carbon dioxide emissions and "
        "environmental impacts across countries."
    )

    emission_indicator = st.selectbox(
        "Select an emission indicator:",
        [
            "Total CO₂ Emissions",
            "CO₂ Emissions per Capita",
            "CO₂ Emissions per GDP"
        ]
    )

    emission_map = {
        "Total CO₂ Emissions": (
            "co2", "Million tonnes"
        ),
        "CO₂ Emissions per Capita": (
            "co2_per_capita", "Tonnes per person"
        ),
        "CO₂ Emissions per GDP": (
            "co2_per_gdp", "kg CO₂ per unit of GDP"
        )
    }

    column_name, unit = emission_map[emission_indicator]

    emission_data = filtered_data[
        ["country", "year", column_name]
    ].sort_values(["country", "year"])

    valid_data = emission_data.dropna(
        subset=[column_name]
    )


    if valid_data.empty:
        st.warning(
            "No data available for the selected indicator."
        )

    else:
        country_colors = {
            "Italy": "#2A9D8F",
            "Germany": "#457B9D",
            "Kazakhstan": "#E9B949",
            "China": "#E76F51"
        }

        fig, ax = plt.subplots(figsize=(11, 5))

        for country in selected_countries:
            country_data = emission_data[
                emission_data["country"] == country
            ]

            if country_data[column_name].notna().any():
                ax.plot(
                    country_data["year"],
                    country_data[column_name],
                    label=country,
                    color=country_colors[country],
                    linewidth=2,
                    marker="o",
                    markersize=3
                )

        ax.set_title(emission_indicator)
        ax.set_xlabel("Year")
        ax.set_ylabel(unit)
        ax.legend()
        ax.grid(alpha=0.2)

        fig.tight_layout()
        st.pyplot(fig)
        plt.close(fig)

        st.caption(
            f"Available data: "
            f"{valid_data['year'].min()}–"
            f"{valid_data['year'].max()}"
        )


        st.subheader("Country Ranking")

        country_counts = valid_data.groupby(
            "year"
        )["country"].nunique()

        common_years = country_counts[
            country_counts == len(selected_countries)
        ].index

        if len(common_years) == 0:
            st.warning(
                "No common year with data for all selected countries."
            )

        else:
            latest_year = int(common_years.max())

            ranking = valid_data[
                valid_data["year"] == latest_year
            ].sort_values(column_name, ascending=False)

            st.write(f"Country comparison in {latest_year}")

            st.dataframe(
                ranking[["country", column_name]]
                .rename(columns={
                    "country": "Country",
                    column_name: f"Value ({unit})"
                }).round(3),
                hide_index=True,
                use_container_width=True
            )

            leader = ranking.iloc[0]

            st.info(
                f"In {latest_year}, {leader['country']} "
                f"had the highest {emission_indicator.lower()} "
                f"among the selected countries, "
                f"with {leader[column_name]:,.3f} {unit}."
            )



# ECONOMY AND ENVIRONMENT PAGE
elif page == "💰 Economy & Environment":

    st.header("💰 Economy & Environment")

    st.write(
        "Explore the relationships between economic growth, "
        "population, energy consumption and CO₂ emissions."
    )

    analysis_type = st.selectbox(
        "Select an analysis:",
        [
            "GDP vs CO₂ Emissions",
            "Population vs CO₂ Emissions",
            "Economic Growth and Emissions",
            "Correlation Matrix"
        ]
    )


    if analysis_type in [
        "GDP vs CO₂ Emissions",
        "Population vs CO₂ Emissions"
    ]:

        if analysis_type == "GDP vs CO₂ Emissions":
            x_column = "gdp"
            x_label = "GDP (trillion units)"
            scale = 1e12

        else:
            x_column = "population"
            x_label = "Population (millions)"
            scale = 1e6

        scatter_data = filtered_data[
            ["country", "year", x_column, "co2"]
        ].dropna(subset=[x_column, "co2"])



        if scatter_data.empty:
            st.warning(
                "No data available for the selected period."
            )

        else:
            country_colors = {
                "Italy": "#2A9D8F",
                "Germany": "#457B9D",
                "Kazakhstan": "#E9B949",
                "China": "#E76F51"
            }

            fig, ax = plt.subplots(figsize=(11, 6))

            for country in selected_countries:

                country_data = scatter_data[
                    scatter_data["country"] == country
                ]

                if not country_data.empty:
                    ax.scatter(
                        country_data[x_column] / scale,
                        country_data["co2"],
                        label=country,
                        color=country_colors[country],
                        alpha=0.7,
                        s=45
                    )

            ax.set_title(analysis_type)
            ax.set_xlabel(x_label)
            ax.set_ylabel("CO₂ Emissions (million tonnes)")
            ax.legend()
            ax.grid(alpha=0.2)

            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

            st.caption(
                f"Available data: "
                f"{scatter_data['year'].min()}–"
                f"{scatter_data['year'].max()}. "
                "Each point represents one country in one year."
            )



    elif analysis_type == "Economic Growth and Emissions":

        st.subheader("Economic Growth and CO₂ Emissions")

        st.write(
            "Identify countries that achieved economic "
            "growth while reducing CO₂ emissions."
        )

        growth_data = filtered_data[
            ["country", "year", "gdp", "co2"]
        ].dropna(subset=["gdp", "co2"])

        growth_data = growth_data.sort_values(
            ["country", "year"]
        )


        country_counts = growth_data.groupby(
            "year"
        )["country"].nunique()

        common_years = country_counts[
            country_counts == len(selected_countries)
        ].index

        if len(common_years) < 2:
            st.warning(
                "At least two common years are required."
            )

        else:
            start_year = int(common_years.min())
            end_year = int(common_years.max())

            st.write(
                f"Comparison period: {start_year}–{end_year}"
            )


            results = []

            for country in selected_countries:

                country_data = growth_data[
                    growth_data["country"] == country
                ]

                first = country_data[
                    country_data["year"] == start_year
                ].iloc[0]

                last = country_data[
                    country_data["year"] == end_year
                ].iloc[0]

                gdp_growth = (
                    (last["gdp"] - first["gdp"])
                    / first["gdp"] * 100
                )

                co2_growth = (
                    (last["co2"] - first["co2"])
                    / first["co2"] * 100
                )

                if gdp_growth > 0 and co2_growth < 0:
                    status = "Absolute Decoupling"

                elif gdp_growth > 0 and co2_growth < gdp_growth:
                    status = "Relative Decoupling"

                elif gdp_growth > 0:
                    status = "No Decoupling"

                else:
                    status = "No Economic Growth"

                results.append({
                    "Country": country,
                    "GDP Growth (%)": gdp_growth,
                    "CO2 Change (%)": co2_growth,
                    "Status": status
                })


            growth_results = pd.DataFrame(results)

            with st.expander("Understanding decoupling"):
                st.markdown("""
            - **Absolute Decoupling:** GDP increases while CO2 emissions decrease.
            - **Relative Decoupling:** GDP increases faster than CO2 emissions.
            - **No Decoupling:** CO2 emissions grow at least as fast as GDP.
            - **No Economic Growth:** GDP does not increase.

            The classification compares the first and last
            common years with available data.
            """)

            st.dataframe(
                growth_results.round(2),
                hide_index=True,
                use_container_width=True
            )


            fig, ax = plt.subplots(figsize=(11, 6))

            x = np.arange(len(growth_results))
            width = 0.35

            ax.bar(
                x - width / 2,
                growth_results["GDP Growth (%)"],
                width,
                label="GDP Growth",
                color="#2A9D8F"
            )

            ax.bar(
                x + width / 2,
                growth_results["CO2 Change (%)"],
                width,
                label="CO₂ Change",
                color="#E76F51"
            )

            ax.set_xticks(x)
            ax.set_xticklabels(growth_results["Country"])

            ax.set_title(
                f"Economic Growth and CO₂ Emissions "
                f"({start_year}–{end_year})"
            )

            ax.set_ylabel("Percentage Change (%)")
            ax.axhline(0, color="black", linewidth=0.8)
            ax.legend()
            ax.grid(axis="y", alpha=0.2)

            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)



    elif analysis_type == "Correlation Matrix":

        st.subheader("Correlation Analysis")

        st.write(
            "Explore linear relationships between economic, "
            "energy and environmental indicators."
        )

        correlation_country = st.selectbox(
            "Select a country:",
            selected_countries
        )

        correlation_columns = {
            "gdp": "GDP",
            "population": "Population",
            "primary_energy_consumption": "Energy Consumption",
            "renewables_share_elec": "Renewable Electricity (%)",
            "co2": "CO₂ Emissions",
            "co2_per_capita": "CO₂ per Capita"
        }

        correlation_data = filtered_data[
            filtered_data["country"] == correlation_country
        ][list(correlation_columns.keys())]

        correlation_data = correlation_data.rename(
            columns=correlation_columns
        ).dropna()


        if len(correlation_data) < 3:
            st.warning(
                "At least three complete observations are required."
            )

        else:
            correlation_matrix = correlation_data.corr(
                method="pearson"
            )

            st.dataframe(
                correlation_matrix.round(2),
                use_container_width=True
            )

            st.caption(
                f"Number of complete observations: "
                f"{len(correlation_data)}"
            )



            fig, ax = plt.subplots(figsize=(9, 7))

            heatmap = ax.imshow(
                correlation_matrix,
                cmap="RdBu_r",
                vmin=-1,
                vmax=1
            )

            labels = correlation_matrix.columns

            ax.set_xticks(np.arange(len(labels)))
            ax.set_yticks(np.arange(len(labels)))

            ax.set_xticklabels(
                labels,
                rotation=45,
                ha="right"
            )

            ax.set_yticklabels(labels)


            for i in range(len(labels)):
                for j in range(len(labels)):

                    value = correlation_matrix.iloc[i, j]

                    ax.text(
                        j,
                        i,
                        f"{value:.2f}" if pd.notna(value) else "N/A",
                        ha="center",
                        va="center",
                        color="white" if abs(value) > 0.6 else "black"
                    )

            fig.colorbar(
                heatmap,
                ax=ax,
                label="Pearson Correlation"
            )

            ax.set_title(
                f"Correlation Heatmap — {correlation_country}"
            )

            fig.tight_layout()
            st.pyplot(fig)
            plt.close(fig)

            st.caption(
                "Correlation does not imply causation. "
                "Relationships may also reflect common time trends."
            )






# PAGE 4: STATISTICAL ANALYSIS
elif page == "🧮 Statistical Analysis":
    st.header("🧮 Statistical Analysis with NumPy")
    st.write(
    "Descriptive statistics of renewable electricity "
    "shares for the selected countries and years."
    )

    st.caption(
        "Standard deviation is calculated using ddof=0 "
        "(population standard deviation)."
    )

    statistics = []

    for country in selected_countries:
        country_data = filtered_data[
            filtered_data["country"] == country
        ]["renewables_share_elec"].dropna()

        if len(country_data) > 0:
            values = country_data.to_numpy()
            result = calculate_statistics(values)

            if result is not None:
                statistics.append({
                    "Country": country,
                    **result
                })

            

    if statistics:
        statistics_df = pd.DataFrame(statistics)
        st.dataframe(
            statistics_df,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No data available for statistical analysis.")


# PAGE 5: DATA EXPLORER
elif page == "📋 Data Explorer":
    st.header("📋 Explore the Dataset")
    st.write(
        "Explore and download filtered energy, "
        "economic and emissions data."
    )

    available_columns = {
        "Renewable Electricity Share": "renewables_share_elec",
        "Coal Electricity Share": "coal_share_elec",
        "Gas Electricity Share": "gas_share_elec",
        "Oil Electricity Share": "oil_share_elec",
        "Nuclear Electricity Share": "nuclear_share_elec",
        "Primary Energy Consumption": "primary_energy_consumption",
        "Energy per Capita": "energy_per_capita",
        "Energy Intensity": "energy_per_gdp",
        "Electricity Generation": "electricity_generation",
        "Electricity Demand": "electricity_demand",
        "Population": "population",
        "GDP": "gdp",
        "Total CO₂ Emissions": "co2",
        "CO₂ per Capita": "co2_per_capita",
        "CO₂ per GDP": "co2_per_gdp"
    }


    selected_indicators = st.multiselect(
        "Select indicators:",
        options=list(available_columns.keys()),
        default=[
            "Renewable Electricity Share",
            "GDP",
            "Total CO₂ Emissions"
        ]
    )

    selected_columns = ["country", "year"]

    for indicator in selected_indicators:
        selected_columns.append(
            available_columns[indicator]
        )

    table_data = filtered_data[
        selected_columns
    ].sort_values(["country", "year"])

    st.dataframe(
        table_data,
        use_container_width=True,
        hide_index=True
    )

    csv = table_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download filtered data as CSV",
        data=csv,
        file_name="energy_transition_data.csv",
        mime="text/csv"
    )


# PAGE 6: DATA QUALITY
elif page == "✅ Data Quality":
    st.header("✅ Data Quality Check")

    quality_columns = [
        "country",
        "year",
        "population",
        "gdp",
        "renewables_share_elec",
        "coal_share_elec",
        "gas_share_elec",
        "oil_share_elec",
        "nuclear_share_elec",
        "primary_energy_consumption",
        "energy_per_capita",
        "energy_per_gdp",
        "electricity_generation",
        "electricity_demand",
        "co2",
        "co2_per_capita",
        "co2_per_gdp"
    ]

    quality_data = filtered_data[quality_columns]

    missing_values = quality_data.isna().sum()
    duplicate_rows = quality_data.duplicated(
        subset=["country", "year"]
    ).sum()

    quality_summary = pd.DataFrame({
        "Column": missing_values.index,
        "Missing Values": missing_values.values,
        "Missing (%)": (
            quality_data.isna().mean().values * 100
        ).round(2)
    })

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Missing Values", int(missing_values.sum()))

    with col2:
        st.metric("Duplicate Rows", int(duplicate_rows))

    st.write("Missing values by column:")

    st.dataframe(
        quality_summary,
        use_container_width=True,
        hide_index=True
    )

    if quality_data.empty:
        st.info("No records match the selected filters.")

    elif duplicate_rows > 0:
        st.error("Duplicate country-year records detected.")

    elif missing_values.sum() > 0:
        st.warning(
            "Some indicators contain missing values."
        )

        st.info(
            "Missing values may reflect limited data "
            "availability. They are excluded where "
            "necessary for each specific analysis."
        )

    else:
        st.success(
            "No missing values or duplicate "
            "country-year records detected."
        )
