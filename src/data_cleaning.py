"""
data_cleaning.py

Purpose:
    sales data is loaded, cleans up the data and prints it in a cleaned csv
    Cleans names of columns, strips whitespace, converts columns to numbers,
    takes care of missing values , and removes invalid rows.
"""

import pandas as pd

# --- Copilot-assisted function ---
def load_data(file_path: str) -> pd.DataFrame:
    """Load CSV file into a pandas DataFrame"""
    df = pd.read_csv(file_path)
    return df

# --- Copilot-assisted function ---
def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Standardize column names: lowercase, no spaces, underscores"""
    df = df.copy()
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")
    return df

def strip_whitespace(df: pd.DataFrame) -> pd.DataFrame:
    """Remove leading/trailing whitespace from string columns"""
    df = df.copy()
    for col in df.select_dtypes(include="object"):
        df[col] = df[col].str.strip()
    return df

def convert_columns_to_numeric(df: pd.DataFrame) -> pd.DataFrame:
    """Convert price and qty columns to numeric, coerce errors to NaN"""
    df = df.copy()
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df["qty"] = pd.to_numeric(df["qty"], errors="coerce")
    return df

def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Drop rows where price or qty is missing"""
    df = df.copy()
    df = df.dropna(subset=["price", "qty"])
    return df

def remove_invalid_rows(df: pd.DataFrame) -> pd.DataFrame:
    """Remove rows with negative price or qty"""
    df = df.copy()
    df = df[(df["price"] >= 0) & (df["qty"] >= 0)]
    return df

if __name__ == "__main__":
    raw_path = "data/raw/sales_data_raw.csv"
    cleaned_path = "data/processed/sales_data_clean.csv"

    # Loads the data and cleans it 
    df_raw = load_data(raw_path)
    df_clean = clean_column_names(df_raw)
    df_clean = strip_whitespace(df_clean)
    df_clean = convert_columns_to_numeric(df_clean)  # makes sure colums are numbers 
    df_clean = handle_missing_values(df_clean)
    df_clean = remove_invalid_rows(df_clean)

    # Saves the cleaned data 
    df_clean.to_csv(cleaned_path, index=False)

    # Prints a preview of the cleaned data 
    print("Cleaning complete. First few rows:")
    print(df_clean.head())
