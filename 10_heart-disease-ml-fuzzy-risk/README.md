# Heart Disease Classification, Bayesian Uncertainty & Fuzzy Risk Assessment

End-to-end clinical classification pipeline comparing Logistic Regression, MLP, RBF-SVM, and Decision Tree classifiers, paired with Chi-Square feature ranking, Bayesian Beta credible intervals, and a Mamdani fuzzy risk stratification layer.

## Overview

Medical risk scoring benefits from both statistical uncertainty quantification and interpretable decision tiers. This project evaluates standard supervised models under a unified, leakage-free scaling pipeline, quantifies diagnostic sensitivity and specificity uncertainty via conjugate Beta posteriors, and translates model probabilities into linguistic risk categories.

## Pipeline Highlights

- **Exploratory & Feature Analysis**: Inspects class balance, inter-feature correlations, and Chi-Square feature importance across 13 clinical attributes.
- **Bayesian Sensitivity & Specificity Intervals**: Computes conjugate $\text{Beta}(\text{TP}+1, \text{FN}+1)$ and $\text{Beta}(\text{TN}+1, \text{FP}+1)$ posterior distributions ($20{,}000$ draws) to report 95% credible intervals alongside point estimates.
- **Multi-Model Benchmark**: Evaluates Logistic Regression, MLP, RBF-SVM, and depth-limited Decision Tree using Accuracy, ROC-AUC, Brier RMSE, and overlaid ROC curves.
- **Fuzzy Risk Stratification**: Feeds calibrated probability outputs from the top-performing classifier into a `scikit-fuzzy` Mamdani inference system to output a continuous risk score and tier (`Low`, `Moderate`, or `High Risk`).

## Repository Structure

```text
.
├── heart_disease_ml_fuzzy.ipynb   # EDA, Bayesian intervals, ML benchmark, and fuzzy risk layer
└── requirements.txt               # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook heart_disease_ml_fuzzy.ipynb
```

> **Note**: This project is intended strictly for academic and methodological demonstration, not clinical diagnosis.
