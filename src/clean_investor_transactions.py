from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR /
    "data" /
    "raw" /
    "08_investor_transactions.csv"
)

OUTPUT_DIR = (
    BASE_DIR /
    "data" /
    "processed"
)

OUTPUT_FILE = (
    OUTPUT_DIR /
    "clean_transactions.csv"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


def clean_transactions():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    df = pd.read_csv(INPUT_FILE)

    print(
        f"Rows before cleaning: {len(df)}"
    )

    duplicate_rows = df.duplicated().sum()

    print(
        f"Duplicate rows removed: {duplicate_rows}"
    )

    df = df.drop_duplicates()

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"],
        errors="coerce"
    )

    invalid_dates = (
        df["transaction_date"].isna()
    ).sum()

    print(
        f"Invalid transaction dates: {invalid_dates}"
    )

    df = df.dropna(
        subset=[
            "transaction_date"
        ]
    )

    df["amount_inr"] = pd.to_numeric(
        df["amount_inr"],
        errors="coerce"
    )

    invalid_amounts = (
        df["amount_inr"].isna() |
        (df["amount_inr"] <= 0)
    ).sum()

    print(
        f"Invalid transaction amounts: "
        f"{invalid_amounts}"
    )

    df = df[
        df["amount_inr"].notna() &
        (df["amount_inr"] > 0)
    ]

    df["transaction_type"] = (
        df["transaction_type"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    transaction_mapping = {
        "SIP": "SIP",
        "LUMPSUM": "Lumpsum",
        "LUMP SUM": "Lumpsum",
        "REDEMPTION": "Redemption"
    }

    df["transaction_type"] = (
        df["transaction_type"]
        .replace(transaction_mapping)
    )

    valid_types = [
        "SIP",
        "Lumpsum",
        "Redemption"
    ]

    invalid_types = (
        ~df["transaction_type"]
        .isin(valid_types)
    ).sum()

    print(
        f"Invalid transaction types: "
        f"{invalid_types}"
    )

    df = df[
        df["transaction_type"].isin(
            valid_types
        )
    ]

    if "kyc_status" in df.columns:

        df["kyc_status"] = (
            df["kyc_status"]
            .astype(str)
            .str.strip()
            .str.title()
        )

    df = df.sort_values(
        "transaction_date"
    )

    df = df.reset_index(
        drop=True
    )

    print(
        f"Rows after cleaning: {len(df)}"
    )

    print("\nTransaction Type Distribution:")
    print(
        df["transaction_type"]
        .value_counts()
    )

    print("\nMissing Values:")
    print(
        df.isna().sum()
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False,
        date_format="%Y-%m-%d"
    )

    print(
        f"Saved: {OUTPUT_FILE}"
    )

    return df


if __name__ == "__main__":
    clean_transactions()