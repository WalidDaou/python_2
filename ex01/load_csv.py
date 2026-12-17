import os
import pandas as pd


def load(path: str) -> pd.DataFrame | None:
    """Load a CSV dataset from path, print its dimensions, and return it."""
    try:
        if not isinstance(path, str) or not path.strip():
            raise ValueError("Path must be a non-empty string.")
        if not path.endswith(".csv"):
            raise ValueError("File must have a .csv extension.")
        if not os.path.isfile(path):
            raise FileNotFoundError(f"File not found: {path}")
        df = pd.read_csv(path)
        print(f"Loading dataset of dimensions {df.shape}")
        return df
    except Exception as error:
        print(f"Error: {error}")
        return None


def main() -> None:
    """Run a basic load test on life_expectancy_years.csv."""
    print(load("life_expectancy_years.csv"))


if __name__ == "__main__":
    main()
