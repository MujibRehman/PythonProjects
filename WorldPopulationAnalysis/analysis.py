import pandas as pd
import numpy as np
from pathlib import Path
from visualizations import (
    plot_population_trend,
    plot_continent_population,
    plot_growth_rate
)


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "population.csv"


def load_data(file_path):
    """
    Load population data into a DataFrame.
    """
    return pd.read_csv(file_path)


def clean_data(df):
    """
    Ensure correct data types and sorting.
    """
    df["year"] = df["year"].astype(int)
    df["population"] = df["population"].astype(int)
    return df.sort_values(["country", "year"])


def calculate_growth_rate(df):
    """
    Calculate population growth rate using NumPy.
    """
    df["growth_rate"] = np.nan

    for country in df["country"].unique():
        country_data = df[df["country"] == country]
        populations = country_data["population"].values

        growth = (populations[1:] - populations[:-1]) / populations[:-1] * 100
        df.loc[country_data.index[1:], "growth_rate"] = np.round(growth, 2)

    return df


def analyze_population(df):
    """
    Perform population analysis.
    """
    print("\n🌍 World Population Analysis\n")

    # Latest population per country
    latest_year = df["year"].max()
    latest_population = df[df["year"] == latest_year]

    print("📌 Population in", latest_year)
    print(latest_population[["country", "population"]])

    # Continent-wise population
    continent_population = (
        latest_population.groupby("continent")["population"].sum()
    )

    print("\n🌐 Continent-wise Population:")
    print(continent_population)

    return latest_population, continent_population


def export_results(df, continent_population):
    """
    Export analysis results to CSV files.
    """
    df.to_csv(BASE_DIR / "population_with_growth.csv", index=False)
    continent_population.to_csv(BASE_DIR / "continent_population.csv")

def main():
    df = load_data(DATA_FILE)
    df = clean_data(df)
    df = calculate_growth_rate(df)

    latest_population, continent_population = analyze_population(df)
    export_results(df, continent_population)

    # 📊 Visualizations
    plot_population_trend(df, "Pakistan")
    plot_growth_rate(df, "Pakistan")
    plot_continent_population(continent_population)

    print("\n✅ Analysis completed and visualizations displayed.")

if __name__ == "__main__":
    main()
