# Capex Appraisal: NPV, IRR & Payback

**Side-by-side NPV, IRR and payback appraisal with an explicit decision rule.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: FP&A & Forecasting · Tools: Python, pandas

![Capex Appraisal: NPV, IRR & Payback — dashboard summary from sample data](outputs/dashboard.png)
*Dashboard computed from this project's synthetic sample data by running the code — KPI cards, chart and detail view. Not real company results.*

![Capex Appraisal: NPV, IRR & Payback — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Results at a glance (synthetic sample)

| Metric | Sample value |
|---|---:|
| Options appraised | 4 |
| Discount rate % | 10.00% |
| Recommended option (highest NPV) | Option D - ERP upgrade |
| Highest NPV (AED) | 746,890 |
| Recommended option IRR % | 24.84% |
| Recommended option payback (years) | 2.67 |

> **Insight:** Decision rule: accept positive-NPV options; Option D - ERP upgrade creates the most value at a 10% discount rate.

## Why this matters
Capital requests often argue payback only, ignoring the time value of money and option ranking.

## Method
1. Lay out each option's yearly cash flows.
2. Discount at the stated hurdle rate for NPV; solve IRR by bisection.
3. Rank options and state the decision rule.

## What this proves — work with me on
This project demonstrates budgeting and sensitivity analysis — and capex appraisals with a clear decision rule. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

I build tools like this for finance teams and founders — start here: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python capex_appraisal_npv_irr.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (24 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `capex_appraisal_npv_irr.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
FP&A, Forecasting, Scenario analysis, Management reporting · Python, pandas

## Limitations
This is a method demonstration on invented data. Production use needs your chart of accounts, policies and controls wired in — that adaptation is exactly the consulting work.

---
Related projects: [rolling-forecast-13-week-cashflow](https://github.com/kabilanramachandran/rolling-forecast-13-week-cashflow) · [scenario-planning-revenue-sensitivity](https://github.com/kabilanramachandran/scenario-planning-revenue-sensitivity)
