"""
Risk-based mutual fund recommender.

Ranks mutual funds by Sharpe Ratio within the
risk grade corresponding to the investor's
risk appetite.
"""

from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
SCORECARD_FILE = BASE_DIR / "reports" / "fund_scorecard.csv"


def load_scorecard():
    """Load the mutual fund performance scorecard."""
    return pd.read_csv(SCORECARD_FILE)


def recommend_funds(risk_appetite, top_n=3):
    """Return top funds by Sharpe Ratio for a risk appetite."""

    risk_mapping = {
        "low": "Low",
        "moderate": "Moderate",
        "high": "High"
    }

    appetite = str(risk_appetite).strip().lower()

    if appetite not in risk_mapping:
        raise ValueError(
            "Risk appetite must be Low, Moderate, or High."
        )

    df = load_scorecard()

    df["Sharpe_Ratio"] = pd.to_numeric(
        df["Sharpe_Ratio"],
        errors="coerce"
    )

    filtered = df[
        df["risk_grade"]
        .astype(str)
        .str.strip()
        .str.lower()
        == risk_mapping[appetite].lower()
    ].dropna(
        subset=["Sharpe_Ratio"]
    )

    return (
        filtered
        .sort_values(
            "Sharpe_Ratio",
            ascending=False
        )
        .head(top_n)
        [
            [
                "scheme_name",
                "fund_house",
                "category",
                "risk_grade",
                "Sharpe_Ratio"
            ]
        ]
    )


if __name__ == "__main__":
    risk_appetite = input(
        "Enter risk appetite (Low/Moderate/High): "
    )

    result = recommend_funds(risk_appetite)

    if result.empty:
        print("No matching funds found.")
    else:
        print("\nRecommended Funds:\n")
        print(result.to_string(index=False))
