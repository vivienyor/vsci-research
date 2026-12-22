---
title: "Bounded Regime Calibration of VSCI v4.0"
date: 2026-12-22
tags:
  - vsci
  - methodology
  - regime-calibration
  - reproducibility
---

Vivien Yor

ORCID: 0009-0009-07030-8151

**Version:** 4.0 · **License:** CC BY 4.0 · **ORCID:** `0009-0009-7030-8151`  
**DOI (v4.0):** `10.5281/zenodo.25518446`  
**Reference baseline (v1.0):** `10.5281/zenodo.24552085`

## Abstract

This paper updates the four-circuit resilience model to version 4.0 so that every output stays strictly inside `(0, 1]`, removes ad hoc manual adjustments, and replaces singular damping with a bounded exponential penalty. Evaluating a 20-state sample across three macro-regimes (*Globalization*, *Fragmentation*, and *Acute Crisis*) shows how shifting circuit weights and penalty severity reverses rankings between networked importers and resource-backed states.

## Changelog from v1.0

* **Bounded synergy factor:** `1 + 0.15 * sqrt(S_T * S_I)` is divided by `1 + 0.15 = 1.15` to prevent overshoot above `1.000`, standardizing the square-root specification across all tables and case studies.
* **Non-singular damping:** below `tau = 0.35`, the penalty is updated to `exp(-beta * (max(0, 0.35 - S_min) / 0.35)^2)` with a fixed denominator.
* **Harmonized inputs and weights:** Russia's vector removes the manual `+0.043` bonus in `S_M` (`(0.425, 0.770, 0.510, 0.722)`, with compute normalization rounded to `0.335`), and internal `S_M` weights are fixed at `0.35 / 0.35 / 0.30`.
* **Three fixed regimes:** *Globalization* (`0.28 / 0.22 / 0.26 / 0.24`, `beta = 0.20`), *Fragmentation* (`0.32 / 0.24 / 0.16 / 0.28`, `beta = 0.80`), and *Acute Crisis* (`0.30 / 0.28 / 0.12 / 0.30`, `beta = 1.20`).

## 1. Model Specification (v4.0)

Each state is represented by four normalized circuit scores in `(0, 1]`: technology ($S_T$), resources ($S_M$), networks ($S_N$), and institutions ($S_I$). To eliminate upper-bound overshoot above `1.000` and avoid division by zero as $S_{\min} = \min(S_T, S_M, S_N, S_I)$ approaches zero, version 4.0 defines:

$$\text{VSCI}_{4.0} = \exp\!\left(-\beta \left(\frac{\max(0, \tau - S_{\min})}{\tau}\right)^2\right) \cdot \left(\prod_{k \in \{T, M, N, I\}} S_k^{\alpha_k}\right) \cdot \frac{1 + \gamma \sqrt{S_T S_I}}{1 + \gamma}$$

Here $\tau = 0.35$ sets the vulnerability threshold and $\gamma = 0.15$ scales the technology-institution synergy term, normalized by $1 + \gamma = 1.15$. Nine audit fixes from v1.0 carry forward unchanged, including a unified square-root synergy factor, fixed `0.35 / 0.35 / 0.30` weights inside $S_M$, exact rounding on compute normalization (`0.335`), and removal of the manual `+0.043` adjustment in Russia's resource score (`0.770` instead of `0.813`).

## 2. Regime Parameterization

Three fixed parameter sets capture macro-systemic stress without per-country tuning:

1. **Globalization regime:** weights $(0.28, 0.22, 0.26, 0.24)$ for $(S_T, S_M, S_N, S_I)$ with mild damping $\beta = 0.20$.
2. **Fragmentation regime (baseline):** weights $(0.32, 0.24, 0.16, 0.28)$ with moderate damping $\beta = 0.80$.
3. **Acute Crisis regime:** weights $(0.30, 0.28, 0.12, 0.30)$ with severe damping $\beta = 1.20$.

## 3. Cross-Regime Results (20-State Sample)

States are ordered below by their baseline *Fragmentation* score, alongside their four input circuit values, scores under *Globalization* and *Acute Crisis*, and the net shift $\Delta = \text{Acute Crisis} - \text{Globalization}$.

| Rank | Country | $S_T$ | $S_M$ | $S_N$ | $S_I$ | Globalization | Fragmentation | Acute Crisis | $\Delta$ (Crisis $-$ Glob.) |
| ---: | :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | China | 0.840 | 0.760 | 0.780 | 0.850 | 0.792 | 0.797 | 0.796 | +0.004 |
| 2 | United States | 0.920 | 0.720 | 0.910 | 0.710 | 0.796 | 0.785 | 0.774 | -0.023 |
| 3 | Iran | 0.480 | 0.820 | 0.410 | 0.720 | 0.541 | 0.564 | 0.585 | +0.044 |
| 4 | Russia | 0.425 | 0.770 | 0.510 | 0.722 | 0.543 | 0.551 | 0.566 | +0.023 |
| 5 | India | 0.520 | 0.640 | 0.580 | 0.610 | 0.549 | 0.548 | 0.552 | +0.004 |
| 6 | Saudi Arabia | 0.330 | 0.850 | 0.610 | 0.640 | 0.519 | 0.510 | 0.523 | +0.004 |
| 7 | France | 0.640 | 0.340 | 0.720 | 0.550 | 0.524 | 0.508 | 0.492 | -0.033 |
| 8 | UAE | 0.450 | 0.360 | 0.760 | 0.710 | 0.517 | 0.497 | 0.487 | -0.030 |
| 9 | Turkey | 0.440 | 0.460 | 0.650 | 0.580 | 0.492 | 0.478 | 0.474 | -0.017 |
| 10 | Israel | 0.780 | 0.240 | 0.590 | 0.660 | 0.508 | 0.477 | 0.441 | -0.067 |
| 11 | Brazil | 0.380 | 0.790 | 0.480 | 0.490 | 0.467 | 0.467 | 0.479 | +0.013 |
| 12 | Indonesia | 0.340 | 0.740 | 0.510 | 0.550 | 0.466 | 0.463 | 0.474 | +0.008 |
| 13 | Germany | 0.660 | 0.260 | 0.740 | 0.560 | 0.499 | 0.462 | 0.430 | -0.069 |
| 14 | United Kingdom | 0.670 | 0.250 | 0.770 | 0.540 | 0.495 | 0.452 | 0.417 | -0.079 |
| 15 | Japan | 0.710 | 0.210 | 0.690 | 0.620 | 0.483 | 0.427 | 0.381 | -0.102 |
| 16 | South Korea | 0.720 | 0.190 | 0.660 | 0.600 | 0.460 | 0.396 | 0.345 | -0.115 |
| 17 | South Africa | 0.310 | 0.680 | 0.460 | 0.360 | 0.385 | 0.376 | 0.381 | -0.005 |
| 18 | Venezuela | 0.190 | 0.810 | 0.280 | 0.290 | 0.276 | 0.245 | 0.238 | -0.039 |
| 19 | Nigeria | 0.180 | 0.760 | 0.320 | 0.240 | 0.263 | 0.224 | 0.213 | -0.050 |
| 20 | Haiti | 0.080 | 0.140 | 0.150 | 0.110 | 0.090 | 0.061 | 0.048 | -0.042 |

Under *Globalization*, open network centrality lifts the **United States** (`0.796`) slightly ahead of **China** (`0.792`), while **India** (`0.549`) edges ahead of **Russia** (`0.543`) and **Iran** (`0.541`). Shifting to *Fragmentation* and *Acute Crisis* elevates resource and institutional weights while steepening the penalty below $\tau = 0.35$: **China** moves into first place (`0.797` and `0.796`), **Iran** and **Russia** advance above **India**, and high-technology resource importers (**Germany**, **Israel**, **United Kingdom**, **Japan**, **South Korea**) record the largest declines (`-0.067` to `-0.115`).

## 4. Discussion and Limitations

Bounding both the synergy factor and the threshold exponent removes two mathematical artifacts present in v1.0 while keeping rank transitions interpretable. Remaining epistemic uncertainty concentrates in expert-coded sub-indicators and external dependency multipliers $\delta_{\text{ext}, k}$, which future releases should pair with open coding rubrics and Monte Carlo rank intervals.

## Deposit Files & Reproduction

Zenodo deposit `10.5281/zenodo.25518446` includes `vsci-v4-regime-calibration.pdf`, `vsci-v4-regime-calibration.md`, `reproduce_vsci_v4.py`, `vsci_v4_regimes.csv`, `README.md`, and `CITATION.cff` under CC BY 4.0.

```bash
python3 reproduce_vsci_v4.py
```

## Citation

Yor, V. (2026). *Bounded Regime Calibration of VSCI v4.0* (Working Paper v4.0). Zenodo. DOI: `10.5281/zenodo.25518446`. Reference baseline: `10.5281/zenodo.24552085`.

```bibtex
@techreport{yor2026vsci4,
  author      = {Yor, Vivien},
  title       = {Bounded Regime Calibration of VSCI v4.0},
  institution = {Zenodo},
  year        = {2026},
  month       = {dec},
  type        = {Working Paper},
  version     = {4.0},
  doi         = {10.5281/zenodo.25518446},
  url         = {https://doi.org/10.5281/zenodo.25518446},
  note        = {Reference baseline DOI: 10.5281/zenodo.24552085},
  keywords    = {state resilience, nonlinear aggregation, threshold damping, regime sensitivity, reproducibility}
}
```
