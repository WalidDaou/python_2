import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from load_csv import load


def parse_pop(value: object) -> float:
    """Convert population strings with k, M, or B suffixes to float."""
    text = str(value).strip()
    if text.endswith("B"):
        return float(text[:-1]) * 1e9
    if text.endswith("M"):
        return float(text[:-1]) * 1e6
    if text.endswith("k"):
        return float(text[:-1]) * 1e3
    return float(text)


def format_pop(value: float, _pos: int) -> str:
    """Format y-axis tick values with compact k, M, or B suffixes."""
    if value >= 1e9:
        return f"{value / 1e9:g}B"
    if value >= 1e6:
        return f"{value / 1e6:g}M"
    if value >= 1e3:
        return f"{value / 1e3:g}k"
    return f"{value:g}"


def main() -> None:
    """Load population data and compare Lebanon vs Belgium (1800-2050)."""
    try:
        df = load("population_total.csv")
        if df is None:
            return
        country1 = "Lebanon"
        country2 = "Belgium"
        if "country" not in df.columns:
            raise KeyError("Missing 'country' column in dataset.")
        year_cols = [str(y) for y in range(1800, 2051)]
        years = [int(y) for y in year_cols]
        for name in (country1, country2):
            row = df[df["country"] == name]
            if row.empty:
                raise ValueError(f"Country '{name}' not found in dataset.")
            pop_vals = [parse_pop(row[y].iloc[0]) for y in year_cols]
            plt.plot(years, pop_vals, label=name)
        plt.title("Population Projections")
        plt.xlabel("Year")
        plt.ylabel("Population")
        plt.gca().yaxis.set_major_formatter(FuncFormatter(format_pop))
        plt.legend(loc="lower right")
        plt.show()
    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
