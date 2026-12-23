import pandas as pd

from harvestiq.market import compare_with_kolhapur


def test_market_match_requires_same_date_and_grade():
    auctions = pd.DataFrame({
        "date": ["2026-12-21", "2026-12-21"],
        "colour_grade": ["A", "B"],
        "auction_price": [5000.0, 4800.0],
    })
    benchmark = pd.DataFrame({
        "date": ["2026-12-21", "2026-12-22"],
        "colour_grade": ["A", "A"],
        "kolhapur_price": [5100.0, 5200.0],
    })
    result = compare_with_kolhapur(auctions, benchmark)
    assert result.loc[0, "kolhapur_price"] == 5100.0
    assert pd.isna(result.loc[1, "kolhapur_price"])
