# Bayesian Decision Theory & Minimum-Risk Classification

Analytical and Monte Carlo study of a 3-class 2D Gaussian classification model with shared covariance under 0–1 loss, asymmetric cost matrices, and a Bayes reject option.

## Overview

In multi-class statistical pattern recognition, decision boundaries shift significantly depending on class priors, covariance geometry, and misclassification costs. This project derives closed-form discriminant thresholds in the projected 1D Fisher/LDA subspace and validates all analytical probabilities against large-scale Monte Carlo simulations ($N = 100{,}000$ samples per class).

## Methodology

1. **Shared-Covariance Linear Projection**: Projects 2D Gaussian observations $\mathbf{x} \sim \mathcal{N}(\boldsymbol{\mu}_k, \boldsymbol{\Sigma})$ along $\mathbf{w} = \boldsymbol{\Sigma}^{-1}[1, 0]^\top$, reducing pairwise log-likelihood ratios to scalar thresholds $\pm \tau(q)$.
2. **Vanishing Middle Class Analysis**: Computes the exact critical prior $q_{\text{crit}} \approx 0.0418$ below which Class 2 has no active MAP decision region under 0–1 loss, and visualizes decision partitions for $q \in \{0.02, 0.20, 0.60\}$.
3. **Analytical vs. Empirical Confusion Matrices**: Compares closed-form 1D Gaussian CDF integrals against Monte Carlo empirical estimates (maximum absolute discrepancy $\le 0.0015$).
4. **Asymmetric Bayes Risk Classification**: Solves the quadratic conditional-risk intersection analytically under a non-symmetric cost matrix that heavily penalizes outer-class confusion ($L_{13} = L_{31} = 8$), showing how Class 2 expands as a safety buffer.
5. **Optimal Reject Option**: Derives the posterior confidence threshold $1 - \lambda_r / \lambda_s = 0.80$ for a 1D two-class Gaussian task, reducing overall expected risk from $0.1587$ (standard Bayes classifier) to $0.1121$.

## Repository Structure

```text
.
├── bayesian_decision_theory.ipynb   # Analytical derivations, simulations, and visualizations
└── requirements.txt                 # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook bayesian_decision_theory.ipynb
```

## Key Outputs

- 2D MAP decision region contour maps across prior regimes ($q = 0.02, 0.20, 0.60$).
- Analytical vs. Monte Carlo $3 \times 3$ confusion matrices with maximum error audit.
- 2D minimum-risk decision boundaries overlaid with 0–1 loss boundaries.
- 1D Gaussian density plot highlighting the optimal reject interval $(0.31, 1.69)$.
