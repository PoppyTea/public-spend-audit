"""Cleaning helpers for the HMRC "spending over £25,000" CSV."""

import re
from decimal import Decimal

# Shape of the Amount column, e.g. "£64,820.40", "-£0.02", "£13".
# Optional minus, then £, then digits with correct thousands commas
# (or none), then up to two decimal places.
_AMOUNT = re.compile(r"-?£(\d{1,3}(,\d{3})+|\d+)(\.\d{1,2})?")

_PENNY = Decimal("0.01")


class TrashInputError(ValueError):
    """Raised when a value cannot be read as a money amount."""


def parse_amount(raw: str) -> Decimal:
    """Turn "-£368,164.66" into Decimal("-368164.66").

    Always returns exactly two decimal places. Never uses float.
    """
    if not isinstance(raw, str):
        raise TrashInputError(f"expected text, got {type(raw).__name__}: {raw!r}")

    text = raw.strip()
    if not _AMOUNT.fullmatch(text):
        raise TrashInputError(f"not an amount: {raw!r}")

    digits = text.replace("£", "").replace(",", "")
    # At most two decimals are allowed above, so this never rounds;
    # it only pads, e.g. 13 -> 13.00.
    return Decimal(digits).quantize(_PENNY)
