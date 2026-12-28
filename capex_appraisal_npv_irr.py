#!/usr/bin/env python3
"""Capex Appraisal: NPV, IRR & Payback

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python capex_appraisal_npv_irr.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Capex Appraisal: NPV, IRR & Payback", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_capex_appraisal_npv_irr():
    df = load_data()

    rate = 0.1
    rows = []
    for option, g in df.groupby("option"):
        g = g.sort_values("year")
        npv = sum(cf / (1 + rate) ** yr for yr, cf in zip(g["year"], g["cash_flow_aed"]))
        cum, payback = 0.0, None
        for yr, cf in zip(g["year"], g["cash_flow_aed"]):
            prev, cum = cum, cum + cf
            if payback is None and yr > 0 and cum >= 0 and cf != 0:
                payback = (yr - 1) + abs(prev) / cf
        lo, hi, irr = -0.9, 5.0, None
        def npv_at(r):
            return sum(cf / (1 + r) ** yr for yr, cf in zip(g["year"], g["cash_flow_aed"]))
        if npv_at(lo) * npv_at(hi) < 0:
            for _ in range(100):
                mid = (lo + hi) / 2
                if npv_at(lo) * npv_at(mid) <= 0: hi = mid
                else: lo = mid
            irr = (lo + hi) / 2 * 100
        rows.append({"option": option, "initial_outlay_aed": float(-g.loc[g["year"] == 0, "cash_flow_aed"].sum()),
                     "total_inflows_aed": float(g.loc[g["year"] > 0, "cash_flow_aed"].sum()),
                     "npv_aed": round(float(npv), 2),
                     "irr_pct": round(float(irr), 2) if irr is not None else None,
                     "payback_years": round(float(payback), 2) if payback is not None else None})
    summary = pd.DataFrame(rows).sort_values("npv_aed", ascending=False)
    top = summary.iloc[0]
    metrics = {
        "Options appraised": int(len(summary)),
        "Discount rate %": round(rate * 100, 2),
        "Recommended option (highest NPV)": str(top["option"]),
        "Highest NPV (AED)": float(top["npv_aed"]),
        "Recommended option IRR %": float(top["irr_pct"]) if pd.notna(top["irr_pct"]) else "n/a",
        "Recommended option payback (years)": float(top["payback_years"]) if pd.notna(top["payback_years"]) else "not within horizon",
        "Options with positive NPV": int((summary["npv_aed"] > 0).sum()),
    }
    notes = [
        f"Decision rule: accept positive-NPV options; {top['option']} creates the most value at a {rate*100:.0f}% discount rate.",
        "IRR solved by bisection on NPV = 0; payback interpolates within the recovery year.",
        "Sensitivity to test before approval: +/-20% inflows, one-year delay, and residual value removal.",
    ]

    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_capex_appraisal_npv_irr()
    write_outputs(_metrics, _summary, _notes)
