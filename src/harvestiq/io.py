"""Input and query helpers for HarvestIQ."""

from pathlib import Path
import duckdb
import pandas as pd


def read_csv(path: str | Path) -> pd.DataFrame:
    """Read a CSV file into a pandas DataFrame."""
    return pd.read_csv(path)


def query_parquet(path: str | Path, sql: str) -> pd.DataFrame:
    """Run a DuckDB SQL query against a Parquet file."""
    safe_path = str(path).replace("'", "''")
    return duckdb.sql(sql.replace("{parquet_path}", safe_path)).df()
