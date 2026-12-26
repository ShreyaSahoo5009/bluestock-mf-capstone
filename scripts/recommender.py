import pandas as pd
import numpy as np
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# File paths
NAV_FILE = BASE_DIR / "data" / "processed" / "nav_history_cleaned.csv"
FUND_FILE = BASE_DIR / "data" / "raw" / \
    "1788499983024-b042c300-01_fund_master.csv"


def recommend_funds(risk_appetite):

    # Define risk category mapping
    risk_mapping = {
        "Low": ["Low"],
        "Moderate": ["Moderate", "Moderately High"],
        "High": ["High", "Very High"]
    }

    # Validate user input
    if risk_appetite not in risk_mapping:
        print("Invalid risk appetite. Choose Low, Moderate, or High.")
        return

    # Load datasets
    nav = pd.read_csv(NAV_FILE)
    funds = pd.read_csv(FUND_FILE)

    # Convert dates and sort NAV observations
    nav["date"] = pd.to_datetime(nav["date"])
    nav = nav.sort_values(["amfi_code", "date"])

    # Calculate daily returns
    nav["daily_return"] = (
        nav.groupby("amfi_code")["nav"].pct_change()
    )

    # Calculate annualized Sharpe ratio (without risk-free rate)
    sharpe = (
        nav.groupby("amfi_code")["daily_return"]
        .agg(["mean", "std"])
        .reset_index()
    )

    sharpe["sharpe_ratio"] = (
        sharpe["mean"] / sharpe["std"]
    ) * np.sqrt(252)

    # Merge fund information with Sharpe ratios
    recommendations = funds.merge(
        sharpe[["amfi_code", "sharpe_ratio"]],
        on="amfi_code",
        how="inner"
    )

    # Filter by selected risk appetite
    recommendations = recommendations[
        recommendations["risk_category"].isin(
            risk_mapping[risk_appetite]
        )
    ]

    # Rank by Sharpe ratio
    recommendations = recommendations.sort_values(
        "sharpe_ratio",
        ascending=False
    )

    # Display top three funds
    result = recommendations[
        ["scheme_name", "risk_category", "sharpe_ratio"]
    ].head(3)

    print(f"\nTop 3 funds for {risk_appetite} risk appetite:\n")
    print(result.to_string(index=False))


if __name__ == "__main__":

    print("MUTUAL FUND RECOMMENDER")
    print("----------------------")

    appetite = input(
        "Enter your risk appetite (Low / Moderate / High): "
    ).strip().title()

    recommend_funds(appetite)
