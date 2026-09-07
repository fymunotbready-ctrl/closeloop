

![Tests](https://github.com/fymunotbready-ctrl/closeloop/actions/workflows/test.yml/badge.svg)




![Python](https://img.shields.io/badge/python-3.10%2B-blue)




![License](https://img.shields.io/badge/license-MIT-green)
















# CloseLoop

Quote → PDF-ready numbers → follow-up list.

**Buyer:** electrical / solar / field-service shops who still quote in chat.
**Market:** B2B workflow automation and vertical quoting (growing through 2030).
**Potential:** if a few thousand shops paid tens of dollars a month, revenue could get large. That is market math, not a forecast.

## v1
- Device list in
- Daily watt-hours out
- Simple panel / battery suggestion
- Lead saved with status `new | quoted | won | lost`

## Not v1
Voice agent, 50 integrations, $100k/month.

## Stack
Python 3. Tests first.

## Run
```
python3 quote.py
python3 -m unittest test_quote.py
```

## Portfolio one-liner
CloseLoop — energy quote engine; 10 W × 5 h × 10 fixtures = 500 Wh verified.

## Project Structure

.
├── src/            # source code
├── tests/          # unit tests
├── .github/workflows/test.yml   # CI: runs tests on every push
├── LICENSE
└── README.md

## Running

python3 -m unittest discover -s tests -t .
