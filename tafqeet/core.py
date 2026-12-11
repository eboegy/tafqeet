"""Arabic number-to-words conversion (tafqeet / تفقيط).

The rules here follow the convention used in Egyptian contract and banking
documents: the number is written out in full, the currency noun agrees with the
last number in the phrase, and the result is wrapped in "فقط ... لا غير".

Two entry points:

* :func:`number_in_words` turns a whole number into Arabic words.
* :func:`amount_in_words` turns a money amount into a full sentence with a
  currency noun.

The module is pure Python with no dependencies.
"""

from __future__ import annotations

from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from typing import List, Optional, Tuple, Union

__all__ = [
    "Currency",
    "EGP",
    "EGP_PIASTRE",
    "SAR",
    "AED",
    "USD",
    "number_in_words",
    "amount_in_words",
    "parse_amount",
]

Number = Union[int, float, str, Decimal]

_ONES = {
    1: "واحد",
    2: "اثنان",
    3: "ثلاثة",
    4: "أربعة",
    5: "خمسة",
    6: "ستة",
    7: "سبعة",
    8: "ثمانية",
    9: "تسعة",
}

_TEENS = {
    10: "عشرة",
    11: "أحد عشر",
    12: "اثنا عشر",
    13: "ثلاثة عشر",
    14: "أربعة عشر",
    15: "خمسة عشر",
    16: "ستة عشر",
    17: "سبعة عشر",
    18: "ثمانية عشر",
    19: "تسعة عشر",
}

_TENS = {
    2: "عشرون",
    3: "ثلاثون",
    4: "أربعون",
    5: "خمسون",
    6: "ستون",
    7: "سبعون",
    8: "ثمانون",
    9: "تسعون",
}

_HUNDREDS = {
    1: "مائة",
    2: "مائتان",
    3: "ثلاثمائة",
    4: "أربعمائة",
    5: "خمسمائة",
    6: "ستمائة",
    7: "سبعمائة",
    8: "ثمانمائة",
    9: "تسعمائة",
}

#: Hundreds in the construct state, used when the word is followed by a noun
#: ("مائتا جنيه").
_HUNDREDS_CONSTRUCT = {2: "مائتا"}

MAX_AMOUNT = Decimal("999999999999.99")


@dataclass(frozen=True)
class Currency:
    """The noun forms a currency needs for the number to agree with it.

    Arabic changes the noun depending on the number before it, so every
    currency needs five forms:

    * ``singular`` - one ("جنيه")
    * ``dual`` - two ("جنيهان")
    * ``plural`` - three to ten ("جنيهات")
    * ``accusative`` - eleven to ninety-nine ("جنيهًا")
    * ``genitive`` - a hundred and above ("جنيه")
    """

    singular: str
    dual: str
    plural: str
    accusative: str
    genitive: str


EGP = Currency(
    singular="جنيه",
    dual="جنيهان",
    plural="جنيهات",
    accusative="جنيهًا",
    genitive="جنيه",
)

EGP_PIASTRE = Currency(
    singular="قرش",
    dual="قرشان",
    plural="قروش",
    accusative="قرشًا",
    genitive="قرش",
)

SAR = Currency(
    singular="ريال",
    dual="ريالان",
    plural="ريالات",
    accusative="ريالًا",
    genitive="ريال",
)

AED = Currency(
    singular="درهم",
    dual="درهمان",
    plural="دراهم",
    accusative="درهمًا",
    genitive="درهم",
)

USD = Currency(
    singular="دولار",
    dual="دولاران",
    plural="دولارات",
    accusative="دولارًا",
    genitive="دولار",
)


@dataclass(frozen=True)
class _Scale:
    """A thousand-scale word with the forms Arabic needs for it."""

    one: str
    two: str
    two_construct: str
    few: str
    many: str
    many_construct: str
    bare: str


# Ordered from the highest scale down to thousands.
_SCALES = [
    _Scale(
        one="مليار",
        two="ملياران",
        two_construct="مليارا",
        few="مليارات",
        many="مليارًا",
        many_construct="مليار",
        bare="مليار",
    ),
    _Scale(
        one="مليون",
        two="مليونان",
        two_construct="مليونا",
        few="ملايين",
        many="مليونًا",
        many_construct="مليون",
        bare="مليون",
    ),
    _Scale(
        one="ألف",
        two="ألفان",
        two_construct="ألفا",
        few="آلاف",
        many="ألفًا",
        many_construct="ألف",
        bare="ألف",
    ),
]


def _join(parts: List[str]) -> str:
    """Join Arabic words with the conjunction "و"."""
    return " و".join(part for part in parts if part)


def _hundreds_word(hundreds: int, construct: bool = False) -> str:
    if construct and hundreds in _HUNDREDS_CONSTRUCT:
        return _HUNDREDS_CONSTRUCT[hundreds]
    return _HUNDREDS[hundreds]


def _tens_words(remainder: int) -> List[str]:
    """Words for 1..99, in the order Arabic says them."""
    if remainder == 0:
        return []
    if remainder < 10:
        return [_ONES[remainder]]
    if remainder in _TEENS:
        return [_TEENS[remainder]]
    if remainder % 10 == 0:
        return [_TENS[remainder // 10]]
    return [_ONES[remainder % 10], _TENS[remainder // 10]]


def _group_words(group: int, construct_last: bool = False) -> List[str]:
    """Words for 1..999, without any scale word."""
    hundreds, remainder = divmod(group, 100)
    parts: List[str] = []
    if hundreds:
        parts.append(_hundreds_word(hundreds, construct=construct_last and remainder == 0))
    parts.extend(_tens_words(remainder))
    return parts


def _integer_to_words(number: int, construct: bool = False) -> str:
    """Turn a non-negative integer into Arabic words.

    ``construct`` puts the last word in the construct state, for when the phrase
    is followed by a noun: 200 becomes "مائتا" rather than "مائتان".
    """
    if number < 0:
        raise ValueError("number must not be negative")
    if number == 0:
        return "صفر"

    groups: List[int] = []
    remaining = number
    while remaining:
        remaining, group = divmod(remaining, 1000)
        groups.append(group)

    non_empty = [index for index, group in enumerate(groups) if group]
    lowest = min(non_empty)

    segments: List[str] = []
    for index in range(len(groups) - 1, -1, -1):
        group = groups[index]
        if group == 0:
            continue
        is_last = index == lowest

        if index == 0:
            segments.append(_join(_group_words(group, construct_last=construct and is_last)))
            continue

        scale = _SCALES[3 - index]
        if group == 1:
            segments.append(scale.one)
        elif group == 2:
            segments.append(scale.two_construct if construct and is_last else scale.two)
        else:
            last_two = group % 100
            if last_two == 0:
                words = _join(_group_words(group, construct_last=True))
                segments.append(f"{words} {scale.bare}")
            elif 3 <= last_two <= 10:
                words = _join(_group_words(group))
                segments.append(f"{words} {scale.few}")
            else:
                words = _join(_group_words(group))
                scale_word = scale.many_construct if construct and is_last else scale.many
                segments.append(f"{words} {scale_word}")

    return _join(segments)


def number_in_words(number: Number) -> str:
    """Turn a whole number into Arabic words.

    >>> number_in_words(1234)
    'ألف ومائتان وأربعة وثلاثون'
    """
    value = _to_decimal(number)
    if value != value.to_integral_value():
        raise ValueError("number_in_words takes whole numbers; use amount_in_words for money")
    if value < 0:
        raise ValueError("number must not be negative")
    if value > MAX_AMOUNT:
        raise ValueError(f"number is larger than the supported maximum ({MAX_AMOUNT})")
    return _integer_to_words(int(value))


def parse_amount(value: Number) -> Tuple[int, int]:
    """Split a money amount into whole units and hundredths.

    >>> parse_amount("1234.56")
    (1234, 56)
    """
    amount = _to_decimal(value).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    if amount < 0:
        raise ValueError("amount must not be negative")
    if amount > MAX_AMOUNT:
        raise ValueError(f"amount is larger than the supported maximum ({MAX_AMOUNT})")
    whole = int(amount)
    fraction = int((amount - whole) * 100)
    return whole, fraction


def _to_decimal(value: Number) -> Decimal:
    if isinstance(value, Decimal):
        return value
    try:
        return Decimal(str(value).strip())
    except (InvalidOperation, ValueError) as error:
        raise ValueError(f"not a number: {value!r}") from error


def _noun_phrase(number: int, currency: Currency) -> str:
    """A number followed by its currency noun, with the noun agreeing."""
    if number == 1:
        return f"{currency.singular} واحد"
    if number == 2:
        return currency.dual

    words = _integer_to_words(number, construct=True)
    last_two = number % 100
    if 3 <= last_two <= 10:
        return f"{words} {currency.plural}"
    if 11 <= last_two <= 99:
        return f"{words} {currency.accusative}"
    return f"{words} {currency.genitive}"


def amount_in_words(
    value: Number,
    currency: Currency = EGP,
    fraction: Optional[Currency] = EGP_PIASTRE,
    prefix: str = "فقط",
    suffix: str = "لا غير",
) -> str:
    """Write a money amount out in Arabic words.

    >>> amount_in_words("1234.56")
    'فقط ألف ومائتان وأربعة وثلاثون جنيهًا وستة وخمسون قرشًا لا غير'

    Pass ``fraction=None`` for a currency without a sub-unit.
    """
    whole, hundredths = parse_amount(value)

    parts: List[str] = []
    if whole or fraction is None or hundredths == 0:
        parts.append(_noun_phrase(whole, currency))
    if hundredths and fraction is not None:
        parts.append(_noun_phrase(hundredths, fraction))

    body = _join(parts)
    if prefix and suffix:
        return f"{prefix} {body} {suffix}"
    if prefix:
        return f"{prefix} {body}"
    if suffix:
        return f"{body} {suffix}"
    return body
