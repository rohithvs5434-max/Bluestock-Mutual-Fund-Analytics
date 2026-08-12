from pathlib import Path
import time

import pandas as pd
import requests


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
FUND_MASTER = RAW_DIR / "01_fund_master.csv"


# Project AMFI code -> current AMFI code and current AMFI scheme name
SCHEMES = {
    125497: {
        "current_code": 102000,
        "current_name": "HDFC Large Cap Fund - Growth Option - Regular Plan",
    },
    119551: {
        "current_code": 103504,
        "current_name": "SBI Large Cap FUND-REGULAR PLAN GROWTH",
    },
    120503: {
        "current_code": 108466,
        "current_name": "ICICI Prudential Large Cap Fund (erstwhile Bluechip Fund) - Growth",
    },
    118632: {
        "current_code": 106235,
        "current_name": "Nippon India Large Cap Fund- Growth Plan -Growth Option",
    },
    119092: {
        "current_code": 112277,
        "current_name": "Axis Large Cap Fund - Regular Plan - Growth",
    },
    120841: {
        "current_code": 114458,
        "current_name": "Kotak Large Cap Fund - Growth",
    },
}


# Keep the existing project filenames
OUTPUT_FILES = {
    125497: "live_nav_125497_HDFC_Top_100_Direct.csv",
    119551: "live_nav_119551_SBI_Bluechip.csv",
    120503: "live_nav_120503_ICICI_Bluechip.csv",
    118632: "live_nav_118632_Nippon_Large_Cap.csv",
    119092: "live_nav_119092_Axis_Bluechip.csv",
    120841: "live_nav_120841_Kotak_Bluechip.csv",
}


def normalize_name(name):
    return (
        str(name)
        .replace("\xa0", " ")
        .strip()
        .upper()
        .replace("  ", " ")
    )


def load_fund_master():
    if not FUND_MASTER.exists():
        raise FileNotFoundError(
            f"File not found: {FUND_MASTER}"
        )

    df = pd.read_csv(FUND_MASTER)

    required = [
        "amfi_code",
        "scheme_name",
        "fund_house",
        "plan",
    ]

    missing = [
        column
        for column in required
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            f"Missing columns in fund master: {missing}"
        )

    df["amfi_code"] = pd.to_numeric(
        df["amfi_code"],
        errors="coerce"
    )

    return df


def fetch_nav(current_code):
    url = f"https://api.mfapi.in/mf/{current_code}"

    try:
        response = requests.get(
            url,
            timeout=30
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.Timeout:
        print(
            f"Request timed out for AMFI code {current_code}"
        )
        return None

    except requests.exceptions.ConnectionError:
        print(
            f"Connection error for AMFI code {current_code}"
        )
        return None

    except requests.exceptions.HTTPError as error:
        print(
            f"HTTP error for AMFI code {current_code}: {error}"
        )
        return None

    except ValueError:
        print(
            f"Invalid JSON response for AMFI code {current_code}"
        )
        return None

    except requests.exceptions.RequestException as error:
        print(
            f"Request error for AMFI code {current_code}: {error}"
        )
        return None


def validate_metadata(current_code, expected_name, data):
    if not isinstance(data, dict):
        print("Invalid API response")
        return False

    metadata = data.get("meta", {})

    api_code = str(
        metadata.get("scheme_code", "")
    ).strip()

    api_name = str(
        metadata.get("scheme_name", "")
    ).strip()

    print(f"AMFI Code: {current_code}")
    print(f"Expected: {expected_name}")
    print(f"API: {api_name}")

    if api_code:
        if api_code != str(current_code):
            print("AMFI code mismatch")
            return False

    expected_normalized = normalize_name(
        expected_name
    )

    api_normalized = normalize_name(
        api_name
    )

    if expected_normalized != api_normalized:
        print("Scheme name mismatch")
        return False

    return True


def clean_nav_data(data):
    nav_data = data.get("data", [])

    if not nav_data:
        raise ValueError(
            "No NAV data returned"
        )

    df = pd.DataFrame(nav_data)

    if "date" not in df.columns:
        raise ValueError(
            "NAV response does not contain date column"
        )

    if "nav" not in df.columns:
        raise ValueError(
            "NAV response does not contain nav column"
        )

    df["date"] = pd.to_datetime(
        df["date"],
        dayfirst=True,
        errors="coerce"
    )

    df["nav"] = pd.to_numeric(
        df["nav"],
        errors="coerce"
    )

    df = df.dropna(
        subset=["date", "nav"]
    )

    df = df[df["nav"] > 0]

    df = df.drop_duplicates(
        subset=["date"]
    )

    df = df.sort_values(
        "date"
    )

    return df[
        ["date", "nav"]
    ]


def save_nav(project_code, current_code, df):
    output_file = (
        RAW_DIR /
        OUTPUT_FILES[project_code]
    )

    result = df.copy()

    result.insert(
        0,
        "amfi_code",
        project_code
    )

    result.insert(
        1,
        "source_amfi_code",
        current_code
    )

    result.to_csv(
        output_file,
        index=False,
        date_format="%Y-%m-%d"
    )

    return output_file


def process_scheme(project_code, scheme_info):
    current_code = scheme_info["current_code"]
    expected_name = scheme_info["current_name"]

    print()
    print("=" * 60)
    print(
        f"Project AMFI Code: {project_code}"
    )
    print(
        f"Current AMFI Code: {current_code}"
    )

    data = fetch_nav(
        current_code
    )

    if data is None:
        print(
            f"FAILED: {project_code}"
        )
        return False

    if not validate_metadata(
        current_code,
        expected_name,
        data
    ):
        print(
            f"FAILED: {project_code}"
        )
        print(
            "Reason: API and current AMFI mapping do not match"
        )
        return False

    try:
        df = clean_nav_data(
            data
        )

    except ValueError as error:
        print(
            f"FAILED: {project_code}"
        )
        print(
            f"Reason: {error}"
        )
        return False

    output_file = save_nav(
        project_code,
        current_code,
        df
    )

    print(
        f"Rows saved: {len(df):,}"
    )

    print(
        f"Saved: {output_file}"
    )

    print(
        f"SUCCESS: {project_code}"
    )

    return True


def main():
    print("Live NAV Fetch")
    print()

    try:
        master = load_fund_master()

        print(
            f"Fund master loaded: {len(master)} rows"
        )

    except Exception as error:
        print(
            f"ERROR: {error}"
        )
        return

    successful = []
    failed = []

    for project_code, scheme_info in SCHEMES.items():

        result = process_scheme(
            project_code,
            scheme_info
        )

        if result:
            successful.append(
                project_code
            )

        else:
            failed.append(
                project_code
            )

        time.sleep(1)

    print()
    print("=" * 60)
    print("Live NAV Fetch Summary")
    print(
        f"Total: {len(SCHEMES)}"
    )
    print(
        f"Successful: {len(successful)}"
    )
    print(
        f"Failed: {len(failed)}"
    )

    if successful:
        print(
            f"Successful codes: {successful}"
        )

    if failed:
        print(
            f"Failed codes: {failed}"
        )


if __name__ == "__main__":
    main()
