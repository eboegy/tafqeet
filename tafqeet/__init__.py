"""tafqeet - Arabic number-to-words for contracts, invoices and receipts."""

from .core import (
    AED,
    EGP,
    EGP_PIASTRE,
    SAR,
    USD,
    Currency,
    amount_in_words,
    number_in_words,
    parse_amount,
)
from .digits import to_arabic_indic, to_western_digits

__version__ = "0.1.0"

__all__ = [
    "AED",
    "Currency",
    "EGP",
    "EGP_PIASTRE",
    "SAR",
    "USD",
    "amount_in_words",
    "number_in_words",
    "parse_amount",
    "to_arabic_indic",
    "to_western_digits",
    "__version__",
]
