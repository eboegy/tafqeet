# tafqeet · تفقيط

[![CI](https://github.com/eboegy/tafqeet/actions/workflows/ci.yml/badge.svg)](https://github.com/eboegy/tafqeet/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](pyproject.toml)

Arabic number-to-words for contracts, invoices and receipts.

Every Arabic contract and invoice states the amount twice: in digits and in
words. Writing the words by hand is slow and easy to get wrong, and a mistake in
an amount is not a small mistake. This library does that conversion, with the
currency noun agreeing with the number.

```python
from tafqeet import amount_in_words

amount_in_words("1234.56")
# فقط ألف ومائتان وأربعة وثلاثون جنيهًا وستة وخمسون قرشًا لا غير
```

Pure Python, no dependencies, works from Python 3.9.

## Install

Until the package is on PyPI, install it from the repository:

```bash
pip install "tafqeet @ git+https://github.com/eboegy/tafqeet.git"
```

Or, for development:

```bash
git clone https://github.com/eboegy/tafqeet.git
cd tafqeet
pip install -e ".[dev]"
```

## Use

### An amount with a currency

```python
from tafqeet import amount_in_words

amount_in_words(1)          # فقط جنيه واحد لا غير
amount_in_words(2)          # فقط جنيهان لا غير
amount_in_words(3)          # فقط ثلاثة جنيهات لا غير
amount_in_words(11)         # فقط أحد عشر جنيهًا لا غير
amount_in_words(200)        # فقط مائتا جنيه لا غير
amount_in_words(2000)       # فقط ألفا جنيه لا غير
amount_in_words(11000)      # فقط أحد عشر ألف جنيه لا غير
amount_in_words("0.75")     # فقط خمسة وسبعون قرشًا لا غير
```

### A number on its own

```python
from tafqeet import number_in_words

number_in_words(0)        # صفر
number_in_words(21)       # واحد وعشرون
number_in_words(200000)   # مائتا ألف
number_in_words(1234567)  # مليون ومائتان وأربعة وثلاثون ألفًا وخمسمائة وسبعة وستون
```

### Another currency

A currency is five noun forms, because Arabic changes the noun with the number:

```python
from tafqeet import Currency, amount_in_words

dinar = Currency(
    singular="دينار",      # one
    dual="ديناران",        # two
    plural="دنانير",       # three to ten
    accusative="دينارًا",  # eleven to ninety-nine
    genitive="دينار",      # a hundred and above
)
fils = Currency(
    singular="فلس", dual="فلسان", plural="فلوس", accusative="فلسًا", genitive="فلس",
)

amount_in_words("3.25", currency=dinar, fraction=fils)
# فقط ثلاثة دنانير وخمسة وعشرون فلسًا لا غير
```

`EGP` (with `EGP_PIASTRE`), `SAR`, `AED` and `USD` are included. Pass
`fraction=None` for a currency with no sub-unit, and `prefix=""` or `suffix=""`
if the document should not carry "فقط" or "لا غير".

### Arabic-Indic digits

```python
from tafqeet import to_arabic_indic, to_western_digits

to_western_digits("المبلغ ١٢٣٤ جنيه")   # المبلغ 1234 جنيه
to_arabic_indic("2026-12-11")           # ٢٠٢٦-١٢-١١
```

## The rules it applies

- 1 takes the singular with the word after it: `جنيه واحد`.
- 2 takes the dual: `جنيهان`.
- 3 to 10 take the plural: `ثلاثة جنيهات`.
- 11 to 99 take the accusative singular: `أحد عشر جنيهًا`.
- 100 and above take the genitive singular: `مائة جنيه`, `ألف جنيه`.
- A thousand-scale word follows the same agreement: `ثلاثة آلاف`, `أحد عشر
  ألفًا`, `مائة ألف`, `ثلاثة ملايين`.
- When a scale word is followed by the noun, it is in the construct state:
  `ألفا جنيه`, `مائتا جنيه`, `أحد عشر ألف جنيه`.
- The sentence is wrapped in `فقط ... لا غير`, the form used in Egyptian
  contracts and bank documents.

Amounts are rounded half up to two decimals, so `1.005` becomes one pound and
one piastre. Negative amounts raise `ValueError` rather than being written out.

## Range

0 to 999,999,999,999.99. Anything larger raises `ValueError`.

## Tests

```bash
pip install -e ".[dev]"
pytest
```

The tests are the specification: every form above is asserted with its exact
sentence. If you change wording, the test has to change with it and the pull
request should say why.

## Contributing

Issues and pull requests are welcome. A wrong amount matters more than a missing
feature, so please include the number and the sentence you expected. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT. Use it in commercial work, in closed products, in contracts. See
[LICENSE](LICENSE).

---

## بالعربية

مكتبة لتفقيط الأرقام والمبالغ بالعربية، للعقود والفواتير والإيصالات.

```python
from tafqeet import amount_in_words

amount_in_words("1234.56")
# فقط ألف ومائتان وأربعة وثلاثون جنيهًا وستة وخمسون قرشًا لا غير
```

- المبلغ يُكتب كاملًا بالحروف، مع مطابقة اسم العملة للعدد: `جنيه واحد`،
  `جنيهان`، `ثلاثة جنيهات`، `أحد عشر جنيهًا`، `مائة جنيه`.
- الألف والمليون والمليار تتبع نفس القواعد: `ثلاثة آلاف`، `أحد عشر ألفًا`،
  `مائة ألف`، `ثلاثة ملايين`.
- الجملة تُغلق بـ `فقط ... لا غير` كما في العقود والمستندات البنكية المصرية.
- التقريب لأقرب قرش (منزلتين عشريتين)، والمبالغ السالبة ترفع خطأ بدلًا من
  كتابتها.
- عملات جاهزة: الجنيه المصري والقرش، الريال السعودي، الدرهم الإماراتي،
  الدولار. ولأي عملة أخرى تُعرَّف بصيغها الخمس.
- تحويل الأرقام العربية الهندية (٠١٢٣٤٥٦٧٨٩) إلى الأرقام اللاتينية والعكس.

المدى: من صفر إلى ٩٩٩٬٩٩٩٬٩٩٩٬٩٩٩٫٩٩.

الترخيص: MIT، أي استخدام تجاري أو داخل منتج مغلق مقابل بلا شروط تقريبًا.
