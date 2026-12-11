"""Tests for the number and amount conversion."""

import pytest

from tafqeet import EGP, Currency, amount_in_words, number_in_words, parse_amount


@pytest.mark.parametrize(
    "number,expected",
    [
        (0, "صفر"),
        (1, "واحد"),
        (2, "اثنان"),
        (3, "ثلاثة"),
        (9, "تسعة"),
        (10, "عشرة"),
        (11, "أحد عشر"),
        (12, "اثنا عشر"),
        (13, "ثلاثة عشر"),
        (19, "تسعة عشر"),
        (20, "عشرون"),
        (21, "واحد وعشرون"),
        (22, "اثنان وعشرون"),
        (30, "ثلاثون"),
        (99, "تسعة وتسعون"),
        (100, "مائة"),
        (101, "مائة وواحد"),
        (200, "مائتان"),
        (300, "ثلاثمائة"),
        (555, "خمسمائة وخمسة وخمسون"),
        (999, "تسعمائة وتسعة وتسعون"),
        (1000, "ألف"),
        (1001, "ألف وواحد"),
        (2000, "ألفان"),
        (3000, "ثلاثة آلاف"),
        (10000, "عشرة آلاف"),
        (11000, "أحد عشر ألفًا"),
        (21000, "واحد وعشرون ألفًا"),
        (100000, "مائة ألف"),
        (200000, "مائتا ألف"),
        (250000, "مائتان وخمسون ألفًا"),
        (1000000, "مليون"),
        (2000000, "مليونان"),
        (3000000, "ثلاثة ملايين"),
        (1234, "ألف ومائتان وأربعة وثلاثون"),
        (1234567, "مليون ومائتان وأربعة وثلاثون ألفًا وخمسمائة وسبعة وستون"),
        (1000000000, "مليار"),
        (2000000000, "ملياران"),
    ],
)
def test_number_in_words(number, expected):
    assert number_in_words(number) == expected


def test_number_in_words_rejects_negative():
    with pytest.raises(ValueError):
        number_in_words(-1)


def test_number_in_words_rejects_fraction():
    with pytest.raises(ValueError):
        number_in_words(1.5)


def test_number_in_words_rejects_too_large():
    with pytest.raises(ValueError):
        number_in_words(10**13)


@pytest.mark.parametrize(
    "amount,expected",
    [
        ("1234.56", "فقط ألف ومائتان وأربعة وثلاثون جنيهًا وستة وخمسون قرشًا لا غير"),
        (1, "فقط جنيه واحد لا غير"),
        (2, "فقط جنيهان لا غير"),
        (3, "فقط ثلاثة جنيهات لا غير"),
        (10, "فقط عشرة جنيهات لا غير"),
        (11, "فقط أحد عشر جنيهًا لا غير"),
        (100, "فقط مائة جنيه لا غير"),
        (200, "فقط مائتا جنيه لا غير"),
        (1000, "فقط ألف جنيه لا غير"),
        (2000, "فقط ألفا جنيه لا غير"),
        (11000, "فقط أحد عشر ألف جنيه لا غير"),
        (1000000, "فقط مليون جنيه لا غير"),
        ("5.5", "فقط خمسة جنيهات وخمسون قرشًا لا غير"),
        ("0.75", "فقط خمسة وسبعون قرشًا لا غير"),
        (0, "فقط صفر جنيه لا غير"),
    ],
)
def test_amount_in_words(amount, expected):
    assert amount_in_words(amount) == expected


def test_amount_in_words_without_fraction_currency():
    assert amount_in_words(1200, fraction=None) == "فقط ألف ومائتا جنيه لا غير"


def test_amount_in_words_with_custom_currency():
    kuwaiti_dinar = Currency(
        singular="دينار",
        dual="ديناران",
        plural="دنانير",
        accusative="دينارًا",
        genitive="دينار",
    )
    fils = Currency(
        singular="فلس",
        dual="فلسان",
        plural="فلوس",
        accusative="فلسًا",
        genitive="فلس",
    )
    assert (
        amount_in_words("3.25", currency=kuwaiti_dinar, fraction=fils)
        == "فقط ثلاثة دنانير وخمسة وعشرون فلسًا لا غير"
    )


def test_amount_in_words_rounds_half_up():
    assert amount_in_words("1.005") == "فقط جنيه واحد وقرش واحد لا غير"


def test_amount_in_words_rejects_negative():
    with pytest.raises(ValueError):
        amount_in_words("-1.00")


def test_parse_amount():
    assert parse_amount("1234.56") == (1234, 56)
    assert parse_amount(7) == (7, 0)
    assert parse_amount("0.05") == (0, 5)


def test_egp_forms():
    assert EGP.accusative == "جنيهًا"
