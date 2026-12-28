# Results — Capex Appraisal: NPV, IRR & Payback

> SAMPLE / SYNTHETIC DATA — computed by running the code on the
> invented dataset in `data/sample_data.csv`. Not real company results.

## Headline metrics

- **Options appraised:** 4
- **Discount rate %:** 10.0
- **Recommended option (highest NPV):** Option D - ERP upgrade
- **Highest NPV (AED):** 746890.01
- **Recommended option IRR %:** 24.84
- **Recommended option payback (years):** 2.67
- **Options with positive NPV:** 4

## Interpretation

- Decision rule: accept positive-NPV options; Option D - ERP upgrade creates the most value at a 10% discount rate.
- IRR solved by bisection on NPV = 0; payback interpolates within the recovery year.
- Sensitivity to test before approval: +/-20% inflows, one-year delay, and residual value removal.

Full detail: `outputs/summary.csv`.
