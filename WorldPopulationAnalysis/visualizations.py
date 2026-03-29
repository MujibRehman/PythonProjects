import matplotlib.pyplot as plt


def plot_population_trend(df, country):
    """
    Line chart: Population growth over time for a country.
    """
    country_data = df[df["country"] == country]

    plt.figure()
    plt.plot(country_data["year"], country_data["population"])
    plt.xlabel("Year")
    plt.ylabel("Population")
    plt.title(f"Population Growth Trend - {country}")
    plt.show()


def plot_continent_population(continent_population):
    """
    Bar chart: Continent-wise population.
    """
    plt.figure()
    continent_population.plot(kind="bar")
    plt.xlabel("Continent")
    plt.ylabel("Population")
    plt.title("Continent-wise Population Distribution")
    plt.show()


def plot_growth_rate(df, country):
    """
    Line chart: Population growth rate (%) over time.
    """
    country_data = df[df["country"] == country]

    plt.figure()
    plt.plot(country_data["year"], country_data["growth_rate"], marker="o")
    plt.xlabel("Year")
    plt.ylabel("Growth Rate (%)")
    plt.title(f"Population Growth Rate - {country}")
    plt.show()
