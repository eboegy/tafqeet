# Contributing

Thanks for wanting to help. This library writes amounts that end up in contracts
and invoices, so correctness comes before features.

## Getting set up

```bash
git clone https://github.com/eboegy/tafqeet.git
cd tafqeet
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## What a good change looks like

- One change per pull request.
- A test with the exact expected sentence for any change to wording. If the
  wording changes, say why in the pull request.
- If you are fixing a wrong word, quote the grammar rule you are applying. It is
  fine to link a reference; it is not fine to change a form because it "sounds
  better".
- Update `CHANGELOG.md` under "Unreleased".

## Reporting a wrong amount

Open an issue with the number you passed, what you expected and what you got.
Please do not fix a single amount with a special case; the rules should produce
it.

## Code style

`ruff check .` must pass. Line length is 100. Type hints are welcome.
