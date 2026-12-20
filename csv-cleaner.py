import pandas as pd


def clean_csv(input_file: str, output_file: str) -> None:
    df = pd.read_csv(input_file)
    df = df.dropna(how="all").drop_duplicates()
    df.to_csv(output_file, index=False)
    print(f"Cleaned data saved to {output_file}")


if __name__ == "__main__":
    clean_csv("raw_data.csv", "cleaned_data.csv")
