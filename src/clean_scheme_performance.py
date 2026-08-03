"""
BLUESTOCK FINTECH
DAY 2 - CLEAN SCHEME PERFORMANCE
"""

from pathlib import Path
import pandas as pd

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data/raw/07_scheme_performance.csv"
OUTPUT_DIR = BASE_DIR / "data/processed"
OUTPUT_FILE = OUTPUT_DIR / "clean_performance.csv"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 75)
print("Cleaning Scheme Performance Dataset")
print("=" * 75)

# Load Dataset
df = pd.read_csv(INPUT_FILE)
print(f"\nRows before cleaning : {len(df)}")

# Remove duplicates
duplicates = df.duplicated().sum()
print(f"Duplicate rows : {duplicates}")
df = df.drop_duplicates()

# Numeric Columns
numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Missing Values
print("\nMissing Values")
print("-" * 40)
print(df[numeric_columns].isnull().sum())

# Negative Sharpe Ratio
negative_sharpe = df[df["sharpe_ratio"] < 0]
print("\nFunds with Negative Sharpe Ratio :", len(negative_sharpe))

if len(negative_sharpe) > 0:
    print(
        negative_sharpe[
            ["scheme_name", "sharpe_ratio"]
        ]
    )

# Expense Ratio Validation
invalid_expense = df[
    (df["expense_ratio_pct"] < 0.1)
    | (df["expense_ratio_pct"] > 2.5)
]

print(
    "\nExpense Ratio outside 0.1%–2.5% :",
    len(invalid_expense)
)

if len(invalid_expense) > 0:

    print(
        invalid_expense[
            [
                "scheme_name",
                "expense_ratio_pct",
            ]
        ]
    )

# Return Validation
return_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
]

print("\nReturn Summary")
print("-" * 40)

print(df[return_columns].describe())

# Risk Grade Distribution
print("\nRisk Grade Distribution")
print("-" * 40)
print(df["risk_grade"].value_counts())

# Morningstar Rating Distribution
print("\nMorningstar Rating Distribution")
print("-" * 40)
print(df["morningstar_rating"].value_counts())

# Save Clean Dataset
df.to_csv(
    OUTPUT_FILE,
    index=False
)

print("\nRows after cleaning :", len(df))
print("\nSaved :", OUTPUT_FILE)

print("\nScheme Performance Cleaning Completed Successfully")