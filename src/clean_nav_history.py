from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data/raw/02_nav_history.csv"
OUTPUT_DIR = BASE_DIR / "data/processed"
OUTPUT_FILE = OUTPUT_DIR / "clean_nav.csv"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 70)
print("Cleaning NAV History Dataset")
print("=" * 70)

# Load dataset
df = pd.read_csv(INPUT_FILE)

print(f"Rows before cleaning : {len(df)}")

# Convert date
df["date"] = pd.to_datetime(df["date"], errors="coerce")

# Sort
df = df.sort_values(["amfi_code", "date"])

# Remove duplicates
duplicates = df.duplicated().sum()
print(f"Duplicate rows : {duplicates}")

df = df.drop_duplicates()

# Convert NAV to numeric
df["nav"] = pd.to_numeric(df["nav"], errors="coerce")

# Forward fill NAV within each AMFI code
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Remove invalid NAV
invalid_nav = (df["nav"] <= 0).sum()

print(f"Invalid NAV values : {invalid_nav}")

df = df[df["nav"] > 0]

# Missing values
print("\nMissing Values")
print(df.isnull().sum())

# Save cleaned file
df.to_csv(
    OUTPUT_FILE,
    index=False,
    date_format="%Y-%m-%d"
)

print("\nRows after cleaning :", len(df))
print("\nSaved :", OUTPUT_FILE)
print("\nNAV History Cleaning Completed Successfully")