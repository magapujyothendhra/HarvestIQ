"""Finance calculations; confirm business conventions with the client first."""


def simple_interest(principal: float, annual_rate: float, days: int, *, day_basis: int = 365) -> float:
    """Calculate simple interest using a decimal annual rate.

    Example: annual_rate=0.12 means 12 percent per year.
    The rate and day_basis must be approved by the client before reporting.
    """
    if principal < 0:
        raise ValueError("principal must be non-negative")
    if annual_rate < 0:
        raise ValueError("annual_rate must be non-negative")
    if days < 0:
        raise ValueError("days must be non-negative")
    if day_basis <= 0:
        raise ValueError("day_basis must be positive")
    return principal * annual_rate * days / day_basis
