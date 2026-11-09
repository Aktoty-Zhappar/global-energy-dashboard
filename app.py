import streamlit as st
import numpy as np
from src.data_processing import filter_energy_data
from src.analysis import calculate_statistics

st.set_page_config(
    page_title="Global Energy Dashboard",
    page_icon="🌍",
    layout="wide"
)




from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt


# Find and load the energy dataset
data_path = (
    Path(__file__).resolve().parent
    / "data"
    / "owid-energy-data.csv"
)

try:
    df = pd.read_csv(data_path)

except FileNotFoundError:
    st.error(
        "Dataset not found. Please check that "
        "owid-energy-data.csv exists in the data folder."
    )
    st.stop()

except (pd.errors.ParserError, UnicodeError) as error:
    st.error(
        f"Unable to read the dataset: {error}"
    )
    st.stop()

# Check required columns
required_columns = {
    "country",
    "year",
    "renewables_share_elec"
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
st.sidebar.caption("Explore global renewable electricity data")

page = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Overview",
        "📈 Energy Trends",
        "📊 Country Comparison",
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
        "Explore renewable electricity trends "
        "in Italy, Kazakhstan, Germany, and China."
    )

    st.header("About this project")
    st.write(
        "This dashboard analyzes data from Our World in Data "
        "between 2000 and 2025."
    )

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
                "⚡ Average Share",
                f"{average_share:.1f}%"
                if pd.notna(average_share) else "N/A"
            )

    with col4:
        with st.container(border=True):
            st.metric(
                "📊 Data Records",
                len(filtered_data)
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
        ### Data Source
        This project uses the **Our World in Data Energy Dataset**.

        ### Data Processing
        - **Pandas:** loading, filtering and grouping data.
        - **NumPy:** calculating statistical indicators.
        - **Matplotlib:** creating charts and visualizations.
        - **Streamlit:** building the interactive dashboard.

        ### Key Indicator
        **Renewable Electricity Share (%)** represents
        the percentage of electricity generated from
        renewable energy sources.

        ### Analysis Period
        The dashboard analyzes data from **2000 to 2025**
        for Italy, Kazakhstan, Germany, and China.

        ### Interactive Features
        Users can select countries, adjust the year range,
        compare trends and download filtered data.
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



# PAGE 4: STATISTICAL ANALYSIS
elif page == "🧮 Statistical Analysis":
    st.header("🧮 Statistical Analysis with NumPy")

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
    st.write("Filtered renewable electricity data:")

    table_data = filtered_data[
        ["country", "year", "renewables_share_elec"]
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
        file_name="renewable_electricity_data.csv",
        mime="text/csv"
    )


# PAGE 6: DATA QUALITY
elif page == "✅ Data Quality":
    st.header("✅ Data Quality Check")

    quality_data = filtered_data[
        ["country", "year", "renewables_share_elec"]
    ]

    missing_values = quality_data.isna().sum()
    duplicate_rows = quality_data.duplicated().sum()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Missing Values", int(missing_values.sum()))

    with col2:
        st.metric("Duplicate Rows", int(duplicate_rows))

    st.write("Missing values by column:")

    st.dataframe(
        missing_values.reset_index().rename(
            columns={"index": "Column", 0: "Missing Values"}
        ),
        use_container_width=True,
        hide_index=True
    )

    if quality_data.empty:
        st.info("No records match the selected filters.")
    elif missing_values.sum() == 0 and duplicate_rows == 0:
        st.success(
            "No missing values or duplicate rows "
            "in the selected data."
        )
    else:
        st.warning("Some data quality issues were detected.")
