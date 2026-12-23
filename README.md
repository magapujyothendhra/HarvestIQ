# HarvestIQ — Data Foundation and Market Analytics

Phase 1 project for Panchganga Gul Adat.

## Project goals
- Load and validate Patti and sale records.
- Prepare clean, traceable tables for analysis.
- Compare each auction with the Kolhapur yard price for the **same date and colour grade**.
- Calculate farmer funds held before trader payment and estimate interest only after the client confirms the rate and day-count convention.

## Requirements
- Python 3.11 or newer
- DuckDB
- pandas
- Pandera

## Windows setup
Open a terminal in the project folder and run:

```powershell
python --version
py -3.11 -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If the `py -3.11` launcher is unavailable, create the environment with `python -m venv .venv` after confirming that `python --version` is 3.11 or newer.

## Verify required imports
```powershell
python -c "import duckdb, pandas, pandera; print('All required imports successful')"
```

## Run tests
```powershell
python -m pytest
```

## Project structure
```
HarvestIQ/
├── data/
│   ├── raw/
│   ├── processed/
│   └── external/
├── notebooks/
├── reports/
├── src/harvestiq/
│   ├── __init__.py
│   ├── finance.py
│   ├── io.py
│   ├── market.py
│   └── validation.py
├── tests/
├── requirements.txt
└── README.md
```

## Data handling
Do not commit client-provided Patti, sale, farmer, trader, or payment files to a public repository. Keep source data private and use anonymised samples for development. Confirm the data dictionary, interest rate, and day-count convention with the client before producing financial results.

## Current status
This is the Phase 1 starter scaffold. The actual file schemas and business rules must be confirmed against the client's documents before production use.
