# Capex Appraisal: NPV, IRR & Payback

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** FP&A & Forecasting · **Tools:** Python, pandas

## Problem
Capital requests often argue payback only, ignoring the time value of money and option ranking.

## What this project does
Side-by-side NPV, IRR and payback appraisal with an explicit decision rule.

## Method
1. Lay out each option's yearly cash flows.
2. Discount at the stated hurdle rate for NPV; solve IRR by bisection.
3. Rank options and state the decision rule.

## How to run
```bash
pip install -r requirements.txt
python capex_appraisal_npv_irr.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (24 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `capex_appraisal_npv_irr.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Options appraised: 4
- Discount rate %: 10.0
- Recommended option (highest NPV): Option D - ERP upgrade
- Highest NPV (AED): 746890.01
- Recommended option IRR %: 24.84
- Recommended option payback (years): 2.67

Full results: `outputs/results.md`.
