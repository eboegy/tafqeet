"""Arabic-Indic digits: conversion both ways.

Egyptian contracts, invoices and official forms are often typed with the
Arabic-Indic digits (٠١٢٣٤٥٦٧٨٩) while software expects Western ones (0123456789).
"""

from __future__ import annotations

__all__ = ["to_arabic_indic", "to_western_digits"]

_ARABIC_INDIC = "٠١٢٣٤٥٦٧٨٩"
_EXTENDED_ARABIC_INDIC = "۰۱۲۳۴۵۶۷۸۹"
_WESTERN = "0123456789"

_TO_WESTERN = {ord(arabic): western for arabic, western in zip(_ARABIC_INDIC, _WESTERN)}
_TO_WESTERN.update(
    {ord(extended): western for extended, western in zip(_EXTENDED_ARABIC_INDIC, _WESTERN)}
)
_TO_ARABIC = {ord(western): arabic for western, arabic in zip(_WESTERN, _ARABIC_INDIC)}


def to_western_digits(text: str) -> str:
    """Replace Arabic-Indic digits with Western ones, leaving other characters alone.

    >>> to_western_digits("المبلغ ١٢٣٤٫٥٦ جنيه")
    'المبلغ 1234٫56 جنيه'
    """
    return text.translate(_TO_WESTERN)


def to_arabic_indic(text: str) -> str:
    """Replace Western digits with Arabic-Indic ones, leaving other characters alone.

    >>> to_arabic_indic("2026-12-11")
    '٢٠٢٦-١٢-١١'
    """
    return text.translate(_TO_ARABIC)
