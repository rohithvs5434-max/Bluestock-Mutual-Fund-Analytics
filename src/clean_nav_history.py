from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "data" / "raw" / "02_nav_history.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"
OUTPUT_FILE = OUTPUT_DIR / "clean_nav.csv"

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


def clean_nav_history():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    df = pd.read_csv(INPUT_FILE)

    required_columns = [
        "amfi_code",
        "date",
        "nav"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing columns: {missing_columns}"
        )

    print(f"Rows before cleaning: {len(df)}")

    df["amfi_code"] = pd.to_numeric(
        df["amfi_code"],
        errors="coerce"
    )

    df["date"] = pd.to_datetime(
        df["date"],
        errors="coerce"
    )

    df["nav"] = pd.to_numeric(
        df["nav"],
        errors="coerce"
    )

    df = df.dropna(
        subset=[
            "amfi_code",
            "date"
        ]
    )

    duplicate_rows = df.duplicated().sum()

    print(
        f"Duplicate rows removed: {duplicate_rows}"
    )

    df = df.drop_duplicates()

    invalid_nav = (
        df["nav"].isna() |
        (df["nav"] <= 0)
    ).sum()

    print(
        f"Invalid NAV rows removed: {invalid_nav}"
    )

    df = df[
        df["nav"].notna() &
        (df["nav"] > 0)
    ]

    df = df.sort_values(
        [
            "amfi_code",
            "date"
        ]
    )

    cleaned_funds = []

    for amfi_code, fund_df in df.groupby(
        "amfi_code"
    ):

        fund_df = fund_df.copy()

        fund_df = fund_df.set_index(
            "date"
        )

        full_dates = pd.date_range(
            start=fund_df.index.min(),
            end=fund_df.index.max(),
            freq="D"
        )

        fund_df = fund_df.reindex(
            full_dates
        )

        fund_df["amfi_code"] = amfi_code

        fund_df["nav"] = (
            fund_df["nav"]
            .ffill()
        )

        fund_df.index.name = "date"

        fund_df = fund_df.reset_index()

        cleaned_funds.append(
            fund_df[
                [
                    "amfi_code",
                    "date",
                    "nav"
                ]
            ]
        )

    df = pd.concat(
        cleaned_funds,
        ignore_index=True
    )

    df = df.dropna(
        subset=[
            "nav"
        ]
    )

    df = df[
        df["nav"] > 0
    ]

    df = df.sort_values(
        [
            "amfi_code",
            "date"
        ]
    )

    df = df.reset_index(
        drop=True
    )

    print(
        f"Rows after cleaning: {len(df)}"
    )

    print(
        f"Funds processed: "
        f"{df['amfi_code'].nunique()}"
    )

    print(
        f"Remaining missing NAVs: "
        f"{df['nav'].isna().sum()}"
    )

    print(
        f"Remaining invalid NAVs: "
        f"{(df['nav'] <= 0).sum()}"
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
    clean_nav_history()