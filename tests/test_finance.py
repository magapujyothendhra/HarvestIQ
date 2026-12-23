from harvestiq.finance import simple_interest


def test_simple_interest():
    assert simple_interest(10000, 0.12, 30) == 10000 * 0.12 * 30 / 365
