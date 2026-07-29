"""
BLUESTOCK FINTECH - MUTUAL FUND ANALYTICS PLATFORM
DAY 1: DATA INGESTION AND INITIAL DATA QUALITY CHECK

Purpose:
    1. Load all 10 provided mutual fund datasets.
    2. Inspect shape, data types, and sample records.
    3. Detect missing values and duplicate rows.
    4. Explore the mutual fund master dataset.
    5. Validate AMFI scheme codes between fund_master and nav_history.
    6. Produce a short data quality summary.
"""

from pathlib import Path
import pandas as pd

# PROJECT PATHS
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
REPORTS_DIR = BASE_DIR / "reports"
REPORTS_DIR.mkdir(parents=True, exist_ok=True)

# DATASET FILES
DATASET_FILES = {
    "fund_master": "01_fund_master.csv",
    "nav_history": "02_nav_history.csv",
    "aum_by_fund_house": "03_aum_by_fund_house.csv",
    "monthly_sip_inflows": "04_monthly_sip_inflows.csv",
    "category_inflows": "05_category_inflows.csv",
    "industry_folio_count": "06_industry_folio_count.csv",
    "scheme_performance": "07_scheme_performance.csv",
    "investor_transactions": "08_investor_transactions.csv",
    "portfolio_holdings": "09_portfolio_holdings.csv",
    "benchmark_indices": "10_benchmark_indices.csv",
}

# LOAD DATASETS
def load_datasets():
    """
    Load all CSV datasets from the data/raw directory.

    Returns
    -------
    dict
        Dictionary containing dataset names as keys and Pandas DataFrames
        as values.
    """

    datasets = {}

    print("\n" + "=" * 80)
    print("BLUESTOCK MUTUAL FUND ANALYTICS - DATA INGESTION")
    print("=" * 80)

    for dataset_name, file_name in DATASET_FILES.items():

        file_path = RAW_DATA_DIR / file_name

        print(f"\nLoading: {file_name}")

        if not file_path.exists():
            print(f"ERROR: File not found -> {file_path}")
            continue

        try:
            df = pd.read_csv(file_path)

            datasets[dataset_name] = df

            print("Status : Successfully loaded")
            print(f"Shape  : {df.shape}")

        except Exception as error:
            print(f"ERROR while loading {file_name}: {error}")

    return datasets

# DATASET INSPECTION
def inspect_datasets(datasets):
    """
    Display shape, data types, and first five rows for every dataset.
    """

    print("\n\n" + "=" * 80)
    print("DATASET INSPECTION")
    print("=" * 80)

    for dataset_name, df in datasets.items():

        print("\n" + "-" * 80)
        print(f"DATASET: {dataset_name.upper()}")
        print("-" * 80)

        # Shape
        print("\nSHAPE:")
        print(df.shape)

        # Data types
        print("\nDATA TYPES:")
        print(df.dtypes)

        # First five records
        print("\nFIRST 5 ROWS:")
        print(df.head())

        print("\n")

# BASIC DATA QUALITY CHECK
def data_quality_check(datasets):
    """
    Check missing values and duplicate records in all datasets.

    Returns
    -------
    list
        Summary information for each dataset.
    """

    print("\n" + "=" * 80)
    print("BASIC DATA QUALITY CHECK")
    print("=" * 80)

    quality_summary = []

    for dataset_name, df in datasets.items():

        rows, columns = df.shape

        total_missing = int(df.isnull().sum().sum())
        duplicate_rows = int(df.duplicated().sum())

        missing_columns = df.isnull().sum()
        missing_columns = missing_columns[missing_columns > 0]

        print("\n" + "-" * 80)
        print(f"Dataset: {dataset_name}")
        print("-" * 80)

        print(f"Rows             : {rows}")
        print(f"Columns          : {columns}")
        print(f"Missing values   : {total_missing}")
        print(f"Duplicate rows   : {duplicate_rows}")

        if not missing_columns.empty:
            print("\nColumns containing missing values:")

            for column, count in missing_columns.items():
                print(f"  {column}: {count}")
        else:
            print("\nNo missing values detected.")

        quality_summary.append(
            {
                "dataset": dataset_name,
                "rows": rows,
                "columns": columns,
                "missing_values": total_missing,
                "duplicate_rows": duplicate_rows,
            }
        )

    return quality_summary

# FUND MASTER EXPLORATION
def explore_fund_master(fund_master):
    """
    Explore important categorical fields from the fund master dataset.
    """

    print("\n\n" + "=" * 80)
    print("FUND MASTER EXPLORATION")
    print("=" * 80)

    print(f"\nTotal schemes: {len(fund_master)}")

    # Fund houses
    print("\n1. UNIQUE FUND HOUSES")
    print("-" * 40)

    fund_houses = sorted(
        fund_master["fund_house"].dropna().unique()
    )

    for fund_house in fund_houses:
        print(f"  - {fund_house}")

    print(f"\nTotal fund houses: {len(fund_houses)}")

    # Categories
    print("\n2. UNIQUE CATEGORIES")
    print("-" * 40)

    categories = sorted(
        fund_master["category"].dropna().unique()
    )

    for category in categories:
        print(f"  - {category}")

    print(f"\nTotal categories: {len(categories)}")
    
    # Sub-categories
    print("\n3. UNIQUE SUB-CATEGORIES")
    print("-" * 40)

    sub_categories = sorted(
        fund_master["sub_category"].dropna().unique()
    )

    for sub_category in sub_categories:
        print(f"  - {sub_category}")

    print(f"\nTotal sub-categories: {len(sub_categories)}")

    # Risk categories
    print("\n4. UNIQUE RISK CATEGORIES")
    print("-" * 40)

    risk_categories = sorted(
        fund_master["risk_category"].dropna().unique()
    )

    for risk in risk_categories:
        print(f"  - {risk}")

    print(f"\nTotal risk categories: {len(risk_categories)}")

    # Plans
    print("\n5. PLAN TYPES")
    print("-" * 40)

    print(fund_master["plan"].value_counts(dropna=False))

    # Schemes per fund house
    print("\n6. NUMBER OF SCHEMES BY FUND HOUSE")
    print("-" * 40)

    scheme_count = (
        fund_master.groupby("fund_house")["amfi_code"]
        .count()
        .sort_values(ascending=False)
    )

    print(scheme_count)

# AMFI CODE EXPLORATION
def explore_amfi_codes(fund_master):
    """
    Display basic information about AMFI scheme codes.

    AMFI scheme codes are identifiers assigned to mutual fund schemes.
    They should be treated as identifiers rather than numerical measures.
    """

    print("\n\n" + "=" * 80)
    print("AMFI SCHEME CODE EXPLORATION")
    print("=" * 80)

    codes = fund_master["amfi_code"]

    print(f"\nTotal scheme records     : {len(codes)}")
    print(f"Unique AMFI codes        : {codes.nunique()}")
    print(f"Duplicate AMFI codes     : {codes.duplicated().sum()}")
    print(f"Missing AMFI codes       : {codes.isnull().sum()}")

    print("\nSample AMFI codes:")

    print(
        fund_master[
            ["amfi_code", "fund_house", "scheme_name", "plan"]
        ].head(10).to_string(index=False)
    )

    print(
        "\nNOTE: AMFI codes uniquely identify mutual fund schemes. "
        "Different plans of the same fund, such as Regular and Direct, "
        "can have different AMFI scheme codes."
    )

# AMFI CODE VALIDATION
def validate_amfi_codes(fund_master, nav_history):
    """
    Validate that every AMFI code in fund_master is available in nav_history.

    Returns
    -------
    list
        AMFI codes that are missing from NAV history.
    """

    print("\n\n" + "=" * 80)
    print("AMFI CODE VALIDATION")
    print("=" * 80)

    fund_codes = set(
        fund_master["amfi_code"].dropna().astype(str).str.strip()
    )

    nav_codes = set(
        nav_history["amfi_code"].dropna().astype(str).str.strip()
    )

    missing_in_nav = sorted(fund_codes - nav_codes)
    extra_in_nav = sorted(nav_codes - fund_codes)

    print(f"\nUnique codes in fund_master : {len(fund_codes)}")
    print(f"Unique codes in nav_history : {len(nav_codes)}")

    print(
        f"Fund master codes missing from NAV history: "
        f"{len(missing_in_nav)}"
    )

    if missing_in_nav:
        print("\nMissing AMFI codes:")

        for code in missing_in_nav:
            print(f"  - {code}")

    else:
        print(
            "\nVALIDATION PASSED: Every AMFI code in fund_master "
            "exists in nav_history."
        )

    print(
        f"\nNAV history codes not present in fund_master: "
        f"{len(extra_in_nav)}"
    )

    if extra_in_nav:
        print("\nExtra NAV codes:")

        for code in extra_in_nav:
            print(f"  - {code}")

    return missing_in_nav

# ADDITIONAL ANOMALY CHECKS
def anomaly_checks(datasets):
    """
    Perform basic domain-specific anomaly checks.
    """

    print("\n\n" + "=" * 80)
    print("INITIAL ANOMALY CHECKS")
    print("=" * 80)

    # NAV history
    if "nav_history" in datasets:

        nav = datasets["nav_history"]

        invalid_nav = nav[
            pd.to_numeric(nav["nav"], errors="coerce") <= 0
        ]

        print(
            f"\nNAV values <= 0: {len(invalid_nav)}"
        )

        duplicate_nav = nav.duplicated(
            subset=["amfi_code", "date"]
        ).sum()

        print(
            f"Duplicate AMFI code + date combinations: "
            f"{duplicate_nav}"
        )

    # Fund master
    if "fund_master" in datasets:

        fund = datasets["fund_master"]

        duplicate_codes = fund["amfi_code"].duplicated().sum()

        print(
            f"\nDuplicate AMFI codes in fund_master: "
            f"{duplicate_codes}"
        )

        if "expense_ratio_pct" in fund.columns:

            invalid_expense = fund[
                (fund["expense_ratio_pct"] < 0)
                | (fund["expense_ratio_pct"] > 5)
            ]

            print(
                f"Suspicious expense ratios (<0 or >5%): "
                f"{len(invalid_expense)}"
            )

    # Transactions
    if "investor_transactions" in datasets:

        transactions = datasets["investor_transactions"]

        invalid_amount = transactions[
            pd.to_numeric(
                transactions["amount_inr"],
                errors="coerce"
            ) <= 0
        ]

        print(
            f"\nTransactions with amount <= 0: "
            f"{len(invalid_amount)}"
        )

        print("\nTransaction types:")

        print(
            transactions[
                "transaction_type"
            ].value_counts(dropna=False)
        )

        print("\nKYC status values:")

        print(
            transactions[
                "kyc_status"
            ].value_counts(dropna=False)
        )

    # Scheme performance
    if "scheme_performance" in datasets:

        performance = datasets["scheme_performance"]

        if "sharpe_ratio" in performance.columns:

            negative_sharpe = (
                performance["sharpe_ratio"] < 0
            ).sum()

            print(
                f"\nFunds with negative Sharpe ratio: "
                f"{negative_sharpe}"
            )

# SAVE DATA QUALITY REPORT
def save_quality_report(
    quality_summary,
    missing_amfi_codes
):
    """
    Save the Day 1 data-quality summary as a text file.
    """

    report_path = REPORTS_DIR / "day1_data_quality_summary.txt"

    with open(report_path, "w", encoding="utf-8") as report:

        report.write(
            "BLUESTOCK FINTECH - DAY 1 DATA QUALITY SUMMARY\n"
        )

        report.write("=" * 60 + "\n\n")

        report.write("DATASET SUMMARY\n")
        report.write("-" * 60 + "\n")

        for item in quality_summary:

            report.write(
                f"{item['dataset']}: "
                f"{item['rows']} rows, "
                f"{item['columns']} columns, "
                f"{item['missing_values']} missing values, "
                f"{item['duplicate_rows']} duplicate rows\n"
            )

        report.write("\nAMFI CODE VALIDATION\n")
        report.write("-" * 60 + "\n")

        if len(missing_amfi_codes) == 0:

            report.write(
                "PASS: Every AMFI code in fund_master "
                "exists in nav_history.\n"
            )

        else:

            report.write(
                f"FAIL: {len(missing_amfi_codes)} AMFI codes "
                f"from fund_master are missing in nav_history.\n"
            )

            report.write(
                "Missing codes: "
                + ", ".join(missing_amfi_codes)
                + "\n"
            )

        report.write("\nINITIAL ASSESSMENT\n")
        report.write("-" * 60 + "\n")

        report.write(
            "All ten provided datasets were inspected for "
            "structure, missing values and duplicate records. "
            "Further cleaning and transformation will be "
            "performed during Day 2 of the project.\n"
        )

    print(
        f"\nData quality report saved to:\n{report_path}"
    )

# MAIN PROGRAM

def main():

    # Step 1: Load all datasets
    datasets = load_datasets()

    expected_count = len(DATASET_FILES)
    loaded_count = len(datasets)

    print("\n" + "=" * 80)
    print(
        f"Datasets successfully loaded: "
        f"{loaded_count}/{expected_count}"
    )
    print("=" * 80)

    if loaded_count != expected_count:

        print(
            "\nERROR: Not all datasets were loaded."
        )

        print(
            "Check that all 10 CSV files are inside data/raw."
        )

        return

    # Step 2: Inspect datasets
    inspect_datasets(datasets)

    # Step 3: Basic quality checks
    quality_summary = data_quality_check(datasets)

    # Step 4: Explore fund master
    explore_fund_master(
        datasets["fund_master"]
    )

    # Step 5: Understand AMFI codes
    explore_amfi_codes(
        datasets["fund_master"]
    )

    # Step 6: Validate AMFI codes
    missing_amfi_codes = validate_amfi_codes(
        datasets["fund_master"],
        datasets["nav_history"]
    )

    # Step 7: Initial anomaly checks
    anomaly_checks(datasets)

    # Step 8: Save quality report
    save_quality_report(
        quality_summary,
        missing_amfi_codes
    )

    print("\n\n" + "=" * 80)
    print("DAY 1 DATA INGESTION COMPLETED SUCCESSFULLY")
    print("=" * 80)


if __name__ == "__main__":
    main()