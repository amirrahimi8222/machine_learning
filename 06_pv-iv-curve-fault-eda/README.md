# Exploratory Data Analysis of Photovoltaic Module I–V & P–V Fault Curves

Structured engineering EDA, schema validation, electrical parameter extraction, and publication-quality visualization for photovoltaic (PV) fault diagnosis across **Clean**, **Dirty**, and **Shadow** operating conditions.

## Overview

Accurate fault classification in solar PV arrays requires understanding both physical curve signatures and dataset-level confounders such as cross-module scale shifts and panel-level data leakage. This notebook audits experimental $I\text{–}V$ and $P\text{–}V$ curves across two module types (`SP090P` and `M5_30112`) before downstream machine learning modeling.

## Key Analyses

- **Automated Data Integrity Checks**: Verifies column schemas, zero missing values, curve-ID alignment across raw and summary tables, and exact physical consistency ($P = V \cdot I$ within $10^{-12}$).
- **Derived Electrical Features**: Computes $V_{\text{mpp}}$, $I_{\text{mpp}}$, Fill Factor $\text{FF} = P_{\text{mpp}} / (V_{oc} \cdot I_{sc})$, and low-voltage sweep coverage ($V_{\min} / V_{oc}$).
- **Group-Split Leakage Audit**: Generates a Module $\times$ Panel $\times$ Fault crosstab to identify missing panel/class combinations (e.g., `SP090P / Panel1 / Shadow`) prior to group-aware cross-validation.
- **High-Resolution Diagnostic Figures (300 DPI)**:
  - `fig1_class_distribution.png`: Fault class distribution by PV module with missing-cell annotation.
  - `fig2_iv_pv_curves.png`: Experimental $I\text{–}V$ and $P\text{–}V$ overlays highlighting the $<30\%\,V_{oc}$ low-voltage truncation zone.
  - `fig3_scale_shift_voc_isc.png`: Cross-module scale shift ($V_{oc}$ vs. $I_{sc}$) and Fill Factor vs. $P_{\text{mpp}}$ anomaly callouts.

## Repository Structure

```text
.
├── pv_iv_curve_eda.ipynb   # Validation, statistical tables, and 300-DPI figure generation
├── requirements.txt        # Python dependencies
└── data/                   # Place curves_data.csv and curves_summary.csv here
```

## Quick Start

1. Place `curves_data.csv` and `curves_summary.csv` inside a local `data/` folder (or mount Google Drive when running in Colab).
2. Install dependencies and run the notebook:

```bash
pip install -r requirements.txt
jupyter notebook pv_iv_curve_eda.ipynb
```
