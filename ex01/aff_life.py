import matplotlib.pyplot as plt
from load_csv import load


def main() -> None:
    """Load life expectancy data and plot projections for Lebanon."""
    try:
        df = load("life_expectancy_years.csv")
        if df is None:
            return
        country = "Lebanon"
        if "country" not in df.columns:
            raise KeyError("Missing 'country' column in dataset.")
        row = df[df["country"] == country]
        if row.empty:
            raise ValueError(f"Country '{country}' not found in dataset.")
        years = [int(col) for col in df.columns if col != "country"]
        values = row.iloc[0, 1:].astype(float).tolist()
        plt.plot(years, values)
        plt.title(f"{country} Life expectancy Projections")
        plt.xlabel("Year")
        plt.ylabel("Life expectancy")
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
