# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[semantic versioning](https://semver.org/).

## [Unreleased]

## [0.1.0] - 2026-12-11

### Added

- `number_in_words()` for whole numbers from 0 to 999,999,999,999.
- `amount_in_words()` for money amounts, with the currency noun agreeing with
  the number and the sentence wrapped in "فقط ... لا غير".
- Currency presets for the Egyptian pound and piastre, the Saudi riyal, the
  UAE dirham and the US dollar, plus a `Currency` type for any other currency.
- `to_arabic_indic()` and `to_western_digits()` for ٠١٢٣٤٥٦٧٨٩ and 0123456789.
- Tests for every number form the rules produce.
