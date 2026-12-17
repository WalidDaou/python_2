import matplotlib.pyplot as plt
import pandas as pd
from load_csv import load


def parse_value(value: object) -> float:
    """Convert numeric strings with optional k, M, or B suffixes to float."""
    if pd.isna(value):
        return float("nan")
    text = str(value).strip()
    if text.endswith("B"):
        return float(text[:-1]) * 1e9
    if text.endswith("M"):
        return float(text[:-1]) * 1e6
    if text.endswith("k"):
        return float(text[:-1]) * 1e3
    return float(text)


def main() -> None:
    """Plot 1900 life expectancy against GDP per capita for all countries."""
    try:
        gdp_file = "income_per_person_gdppercapita_ppp_inflation_adjusted.csv"
        gdp_df = load(gdp_file)
        life_df = load("life_expectancy_years.csv")
        if gdp_df is None or life_df is None:
            return
        gdp_1900 = gdp_df[["country", "1900"]].rename(columns={"1900": "gdp"})
        life_1900 = life_df[["country", "1900"]].rename(
            columns={"1900": "life"}
        )
        gdp_1900["gdp"] = gdp_1900["gdp"].apply(parse_value)
        life_1900["life"] = life_1900["life"].apply(parse_value)
        merged = pd.merge(gdp_1900, life_1900, on="country").dropna()
        plt.scatter(merged["gdp"], merged["life"], label="1900")
        plt.xscale("log")
        plt.xticks([300, 1000, 10000], ["300", "1k", "10k"])
        plt.title("1900")
        plt.xlabel("Gross domestic product")
        plt.ylabel("Life Expectancy")
        plt.legend()
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
