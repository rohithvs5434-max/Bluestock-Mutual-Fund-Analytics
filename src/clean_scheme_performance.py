from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = (
    BASE_DIR /
    "data" /
    "raw" /
    "07_scheme_performance.csv"
)

OUTPUT_DIR = (
    BASE_DIR /
    "data" /
    "processed"
)

OUTPUT_FILE = (
    OUTPUT_DIR /
    "clean_performance.csv"
)

OUTPUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


def clean_scheme_performance():

    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            f"Input file not found: {INPUT_FILE}"
        )

    df = pd.read_csv(
        INPUT_FILE
    )

    print(
        f"Rows before cleaning: {len(df)}"
    )

    duplicate_rows = df.duplicated().sum()

    print(
        f"Duplicate rows removed: "
        f"{duplicate_rows}"
    )

    df = df.drop_duplicates()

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
        "expense_ratio_pct"
    ]

    for column in numeric_columns:

        if column in df.columns:

            df[column] = pd.to_numeric(
                df[column],
                errors="coerce"
            )

    invalid_expense = (
        (df["expense_ratio_pct"] < 0) |
        (df["expense_ratio_pct"] > 10)
    ).sum()

    print(
        f"Invalid expense ratios: "
        f"{invalid_expense}"
    )

    df.loc[
        (df["expense_ratio_pct"] < 0) |
        (df["expense_ratio_pct"] > 10),
        "expense_ratio_pct"
    ] = pd.NA

    invalid_aum = (
        df["aum_crore"] < 0
    ).sum()

    print(
        f"Invalid AUM values: "
        f"{invalid_aum}"
    )

    df.loc[
        df["aum_crore"] < 0,
        "aum_crore"
    ] = pd.NA

    print("\nMissing Values:")
    print(
        df[numeric_columns]
        .isna()
        .sum()
    )

    print("\nNegative Sharpe Funds:")

    negative_sharpe = df[
        df["sharpe_ratio"] < 0
    ]

    print(
        negative_sharpe[
            [
                "scheme_name",
                "sharpe_ratio"
            ]
        ].to_string(
            index=False
        )
    )

    print("\nRisk Grade Distribution:")

    if "risk_grade" in df.columns:

        print(
            df["risk_grade"]
            .value_counts()
        )

    print(
        f"\nRows after cleaning: {len(df)}"
    )

    df.to_csv(
        OUTPUT_FILE,
        index=False
    )

    print(
        f"Saved: {OUTPUT_FILE}"
    )

    return df


if __name__ == "__main__":
    clean_scheme_performance()