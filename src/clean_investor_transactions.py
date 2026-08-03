"""
BLUESTOCK FINTECH
DAY 2 - CLEAN INVESTOR TRANSACTIONS
"""

from pathlib import Path
import pandas as pd

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data/raw/08_investor_transactions.csv"
OUTPUT_DIR = BASE_DIR / "data/processed"
OUTPUT_FILE = OUTPUT_DIR / "clean_transactions.csv"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

print("=" * 70)
print("Loading Investor Transactions Dataset")
print("=" * 70)

df = pd.read_csv(INPUT_FILE)
print(f"Rows before cleaning : {len(df)}")

# Remove duplicate rows
duplicates = df.duplicated().sum()
print(f"Duplicate rows found : {duplicates}")
df = df.drop_duplicates()

# Standardize transaction types
if "transaction_type" in df.columns:

    df["transaction_type"] = (
        df["transaction_type"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    mapping = {
        "Sip": "SIP",
        "Lumpsum": "Lumpsum",
        "Lump Sum": "Lumpsum",
        "Redemption": "Redemption"
    }

    df["transaction_type"] = (
        df["transaction_type"]
        .replace(mapping)
    )

# Validate amount
if "amount_inr" in df.columns:

    df["amount_inr"] = pd.to_numeric(
        df["amount_inr"],
        errors="coerce"
    )

    invalid_amount = (df["amount_inr"] <= 0).sum()

    print(f"Invalid Amount Rows : {invalid_amount}")

    df = df[df["amount_inr"] > 0]

# Convert dates
if "transaction_date" in df.columns:

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"],
        errors="coerce"
    )

# Validate KYC status
if "kyc_status" in df.columns:

    df["kyc_status"] = (
        df["kyc_status"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    print("\nKYC Status Distribution\n")
    print(df["kyc_status"].value_counts())

# Missing values
print("\nMissing Values\n")
print(df.isnull().sum())

# Save cleaned data
df.to_csv(
    OUTPUT_FILE,
    index=False,
    date_format="%Y-%m-%d"
)

print("\nRows after cleaning :", len(df))
print("\nSaved :", OUTPUT_FILE)

print("\nInvestor Transactions Cleaning Completed Successfully")