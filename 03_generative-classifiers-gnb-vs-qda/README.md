# Generative Classifiers from Scratch: Gaussian Naive Bayes vs. Regularized QDA

A from-scratch NumPy implementation comparing diagonal-covariance Gaussian Naive Bayes (GNB) against full-covariance Regularized Quadratic Discriminant Analysis (QDA) on the UCI *E. coli* protein localization dataset.

## Overview

In small-sample, multi-class regimes, generative classifiers expose a classic bias–variance trade-off. GNB assumes conditional feature independence (fewer parameters, higher bias), while QDA estimates class-specific full covariance matrices (more flexible decision boundaries, higher variance and singularity risk). This project implements both models without `scikit-learn` estimators and analyzes their numerical stability and multi-class evaluation metrics.

## Methodology

- **Data Filtering & Stratified Split**: Retains the 5 major localization classes (`cp`, `im`, `pp`, `imU`, `om`; $N = 327$, $d = 7$) using a stratified 70/30 train–test split.
- **Gaussian Naive Bayes**: Implements log-posterior inference with log-sum-exp normalization, identifies zero-variance class/feature degeneracies, and evaluates variance flooring across $\{10^{-6}, 10^{-4}, 10^{-2}\}$.
- **Manual Multi-Class Metrics**: Builds the $5 \times 5$ confusion matrix and computes per-class Precision, Recall, F1, Macro-F1, Weighted-F1, and Micro-F1 directly from counts (verifying Micro-F1 = Accuracy in single-label classification).
- **Regularized QDA**: Adds isotropic covariance shrinkage $\boldsymbol{\Sigma}_k + \varepsilon \mathbf{I}$ for $\varepsilon \in \{10^{-6}, 10^{-4}, 10^{-2}\}$, computing log-determinants via `slogdet` and Mahalanobis distances per class.
- **Complexity Comparison**: Contrasts parameter counts ($74$ parameters for GNB vs. $179$ for QDA at $d = 7, K = 5$) and test accuracy across regularization strengths.

## Repository Structure

```text
.
├── gnb_vs_qda_ecoli.ipynb   # From-scratch GNB, QDA, metrics, and comparison plots
└── requirements.txt         # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook gnb_vs_qda_ecoli.ipynb
```

> **Dataset**: Automatically fetches `ecoli.csv` if not found locally.
