import pandas as pd


def summarize_csv(file_path: str) -> None:
    df = pd.read_csv(file_path)
    print(f"Rows: {len(df)}, Columns: {len(df.columns)}")
    print("Columns:", list(df.columns))
    print("Missing values per column:")
    print(df.isnull().sum())


summarize_csv("cleaned_data.csv")
