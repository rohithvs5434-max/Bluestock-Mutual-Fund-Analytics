"""
BLUESTOCK FINTECH - MUTUAL FUND ANALYTICS PLATFORM
DAY 1: LIVE NAV DATA FETCH

Purpose:
    Fetch historical NAV data for selected mutual fund schemes from mfapi.in,
    convert the JSON response into Pandas DataFrames, and save the results
    as raw CSV files.

API:
    https://api.mfapi.in/mf/{scheme_code}
"""

from pathlib import Path
import time
import pandas as pd
import requests


# PROJECT PATHS
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

# MFAPI CONFIGURATION
BASE_API_URL = "https://api.mfapi.in/mf"

SCHEMES = {
    "125497": "HDFC_Top_100_Direct",
    "119551": "SBI_Bluechip",
    "120503": "ICICI_Bluechip",
    "118632": "Nippon_Large_Cap",
    "119092": "Axis_Bluechip",
    "120841": "Kotak_Bluechip",
}

# FETCH NAV DATA
def fetch_nav_data(scheme_code):
    """
    Fetch NAV history for one mutual fund scheme from mfapi.in.

    Parameters
    ----------
    scheme_code : str
        AMFI mutual fund scheme code.

    Returns
    -------
    dict or None
        JSON response returned by mfapi.in.
    """

    url = f"{BASE_API_URL}/{scheme_code}"

    print(f"\nRequesting: {url}")

    try:
        response = requests.get(
            url,
            timeout=30
        )

        print(f"HTTP Status Code: {response.status_code}")

        response.raise_for_status()

        json_data = response.json()

        return json_data

    except requests.exceptions.Timeout:
        print(
            f"ERROR: Request timed out for scheme "
            f"{scheme_code}."
        )

    except requests.exceptions.ConnectionError:
        print(
            "ERROR: Unable to connect to mfapi.in. "
            "Check your internet connection."
        )

    except requests.exceptions.HTTPError as error:
        print(
            f"HTTP ERROR for scheme {scheme_code}: "
            f"{error}"
        )

    except requests.exceptions.RequestException as error:
        print(
            f"REQUEST ERROR for scheme {scheme_code}: "
            f"{error}"
        )

    except ValueError:
        print(
            f"ERROR: Invalid JSON response received "
            f"for scheme {scheme_code}."
        )

    return None

# VALIDATE API RESPONSE
def validate_response(json_data, scheme_code):
    """
    Perform basic validation on the mfapi.in JSON response.
    """

    if json_data is None:
        return False

    if not isinstance(json_data, dict):
        print(
            f"ERROR: Unexpected response structure "
            f"for {scheme_code}."
        )
        return False

    if "data" not in json_data:
        print(
            f"ERROR: 'data' field not found in API response "
            f"for {scheme_code}."
        )
        return False

    if not json_data["data"]:
        print(
            f"ERROR: NAV history is empty for "
            f"{scheme_code}."
        )
        return False

    return True

# DISPLAY FUND METADATA
def display_metadata(json_data):
    """
    Print metadata returned by the API.
    """

    metadata = json_data.get("meta", {})

    print("\nFund Metadata")
    print("-" * 60)

    print(
        "Fund House       :",
        metadata.get("fund_house", "N/A")
    )

    print(
        "Scheme Type      :",
        metadata.get("scheme_type", "N/A")
    )

    print(
        "Scheme Category  :",
        metadata.get("scheme_category", "N/A")
    )

    print(
        "Scheme Code      :",
        metadata.get("scheme_code", "N/A")
    )

    print(
        "Scheme Name      :",
        metadata.get("scheme_name", "N/A")
    )

# CONVERT JSON TO DATAFRAME
def nav_to_dataframe(json_data, scheme_code):
    """
    Convert NAV history from the API response into a Pandas DataFrame.
    """

    nav_records = json_data["data"]

    df = pd.DataFrame(nav_records)

    if df.empty:
        return df

    # Add AMFI scheme code
    df["amfi_code"] = str(scheme_code)

    # Convert NAV to numeric
    df["nav"] = pd.to_numeric(
        df["nav"],
        errors="coerce"
    )

    # mfapi.in generally returns dates as DD-MM-YYYY
    df["date"] = pd.to_datetime(
        df["date"],
        format="%d-%m-%Y",
        errors="coerce"
    )

    # Reorder columns
    df = df[
        [
            "amfi_code",
            "date",
            "nav",
        ]
    ]

    # Sort oldest to newest for analytics
    df = df.sort_values(
        by="date"
    ).reset_index(drop=True)

    return df

# BASIC DATA QUALITY VALIDATION
def check_nav_quality(df):
    """
    Print basic quality checks for downloaded NAV data.
    """

    print("\nNAV Data Quality")
    print("-" * 60)

    print(f"Rows            : {len(df)}")
    print(
        f"Missing dates   : "
        f"{df['date'].isna().sum()}"
    )
    print(
        f"Missing NAVs    : "
        f"{df['nav'].isna().sum()}"
    )
    print(
        f"NAV <= 0        : "
        f"{(df['nav'] <= 0).sum()}"
    )

    duplicates = df.duplicated(
        subset=["amfi_code", "date"]
    ).sum()

    print(
        f"Duplicate dates : {duplicates}"
    )

    if not df.empty:

        print(
            f"First NAV date  : "
            f"{df['date'].min().date()}"
        )

        print(
            f"Latest NAV date : "
            f"{df['date'].max().date()}"
        )

# SAVE RAW CSV
def save_nav_csv(df, scheme_code, scheme_name):
    """
    Save downloaded NAV history as a CSV file.
    """

    filename = (
        f"live_nav_{scheme_code}_{scheme_name}.csv"
    )

    output_path = RAW_DATA_DIR / filename

    df.to_csv(
        output_path,
        index=False,
        date_format="%Y-%m-%d"
    )

    print(
        f"\nSaved CSV: {output_path}"
    )

    return output_path

# FETCH ONE SCHEME
def process_scheme(scheme_code, scheme_name):
    """
    Fetch, validate, transform, inspect and save one scheme.
    """

    print("\n" + "=" * 80)
    print(
        f"FETCHING: {scheme_name} "
        f"(AMFI CODE: {scheme_code})"
    )
    print("=" * 80)

    json_data = fetch_nav_data(
        scheme_code
    )

    if not validate_response(
        json_data,
        scheme_code
    ):
        print(
            f"FAILED: {scheme_name}"
        )
        return None

    display_metadata(
        json_data
    )

    df = nav_to_dataframe(
        json_data,
        scheme_code
    )

    if df.empty:
        print(
            f"ERROR: No NAV records available for "
            f"{scheme_name}."
        )
        return None

    print("\nFirst 5 records:")
    print(df.head())

    print("\nLast 5 records:")
    print(df.tail())

    check_nav_quality(
        df
    )

    save_nav_csv(
        df,
        scheme_code,
        scheme_name
    )

    print(
        f"\nSUCCESS: {scheme_name}"
    )

    return df

# MAIN PROGRAM
def main():

    print("\n" + "=" * 80)
    print("BLUESTOCK FINTECH - LIVE NAV DATA INGESTION")
    print("=" * 80)

    successful_downloads = []
    failed_downloads = []

    for scheme_code, scheme_name in SCHEMES.items():

        result = process_scheme(
            scheme_code,
            scheme_name
        )

        if result is not None:
            successful_downloads.append(
                scheme_code
            )
        else:
            failed_downloads.append(
                scheme_code
            )

        # Small pause between API requests
        time.sleep(1)

    print("\n\n" + "=" * 80)
    print("LIVE NAV INGESTION SUMMARY")
    print("=" * 80)

    print(
        f"\nTotal schemes requested : "
        f"{len(SCHEMES)}"
    )

    print(
        f"Successful downloads    : "
        f"{len(successful_downloads)}"
    )

    print(
        f"Failed downloads        : "
        f"{len(failed_downloads)}"
    )

    if successful_downloads:
        print(
            "\nSuccessful AMFI codes:"
        )

        for code in successful_downloads:
            print(
                f"  {code} - {SCHEMES[code]}"
            )

    if failed_downloads:
        print(
            "\nFailed AMFI codes:"
        )

        for code in failed_downloads:
            print(
                f"  {code} - {SCHEMES[code]}"
            )

    if len(successful_downloads) == len(SCHEMES):

        print("\n" + "=" * 80)
        print(
            "ALL LIVE NAV DATA FETCHED SUCCESSFULLY"
        )
        print("=" * 80)

    else:

        print("\n" + "=" * 80)
        print(
            "LIVE NAV INGESTION COMPLETED WITH SOME FAILURES"
        )
        print("=" * 80)


if __name__ == "__main__":
    main()