"""Initial Pandera schemas for project input tables."""

import pandera as pa
from pandera import Column, DataFrameSchema

AUCTION_SCHEMA = DataFrameSchema(
    {
        "date": Column(pa.DateTime, nullable=False, coerce=True),
        "colour_grade": Column(str, nullable=False),
        "auction_price": Column(float, nullable=False, coerce=True),
    },
    strict=False,
)

KOLHAPUR_SCHEMA = DataFrameSchema(
    {
        "date": Column(pa.DateTime, nullable=False, coerce=True),
        "colour_grade": Column(str, nullable=False),
        "kolhapur_price": Column(float, nullable=False, coerce=True),
    },
    strict=False,
)
