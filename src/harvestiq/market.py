"""Market comparison rules."""

import pandas as pd


def compare_with_kolhapur(
    auctions: pd.DataFrame,
    kolhapur_prices: pd.DataFrame,
    *,
    auction_date: str = "date",
    auction_grade: str = "colour_grade",
    auction_price: str = "auction_price",
    benchmark_date: str = "date",
    benchmark_grade: str = "colour_grade",
    benchmark_price: str = "kolhapur_price",
) -> pd.DataFrame:
    """Match benchmark price on the exact same date and colour grade.

    Expected inputs are dataframes with the columns named by the parameters.
    Unmatched auction rows are retained with a missing benchmark value.
    """
    left = auctions.copy()
    right = kolhapur_prices.copy()
    left[auction_date] = pd.to_datetime(left[auction_date]).dt.date
    right[benchmark_date] = pd.to_datetime(right[benchmark_date]).dt.date
    return left.merge(
        right[[benchmark_date, benchmark_grade, benchmark_price]],
        left_on=[auction_date, auction_grade],
        right_on=[benchmark_date, benchmark_grade],
        how="left",
        validate="many_to_one",
    )
