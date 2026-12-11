"""Tests for Arabic-Indic digit conversion."""

from tafqeet import to_arabic_indic, to_western_digits


def test_to_western_digits():
    assert to_western_digits("١٢٣٤٥٦٧٨٩٠") == "1234567890"
    assert to_western_digits("المبلغ ١٢٣٤ جنيه") == "المبلغ 1234 جنيه"


def test_to_arabic_indic():
    assert to_arabic_indic("0123456789") == "٠١٢٣٤٥٦٧٨٩"
    assert to_arabic_indic("2026-12-11") == "٢٠٢٦-١٢-١١"


def test_conversion_leaves_text_alone():
    text = "لا يوجد أرقام هنا"
    assert to_western_digits(text) == text
    assert to_arabic_indic(text) == text
