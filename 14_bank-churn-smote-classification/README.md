# Imbalanced Bank Customer Churn Classification: Baseline vs. SMOTE

End-to-end churn prediction pipeline on the `BankChurners.csv` dataset ($10{,}127$ accounts), examining class imbalance (~16% churn), leakage prevention, and the precision–recall impact of SMOTE oversampling.

## Overview

In customer retention tasks, standard accuracy masks poor recall on the minority churn class. This project contrasts an imbalanced baseline Logistic Regression model against a SMOTE-balanced counterpart—strictly isolating oversampling and feature standardization to the training partition.

## Methodology

- **Exploratory Analysis**: Visualizes churn class imbalance, continuous feature correlations, and churn-stratified KDE pairplots across key account metrics (`Credit_Limit`, `Total_Revolving_Bal`, `Avg_Open_To_Buy`, `Customer_Age`).
- **Leakage Prevention**: Explicitly drops identifier columns (`CLIENTNUM`) and Kaggle's precomputed `Naive_Bayes_Classifier_*` leakage columns before one-hot encoding.
- **Stratified Split & Standardization**: Uses a stratified 60/20/20 train/validation/test split with `StandardScaler` fit exclusively on the training set.
- **Baseline vs. SMOTE Evaluation**: Applies `SMOTE` only to the training fold and compares both models on the untouched test set via ROC-AUC, Precision/Recall/F1 reports, and side-by-side confusion matrices.

## Repository Structure

```text
.
├── bank_churn_smote.ipynb   # EDA, preprocessing, SMOTE comparison, and test diagnostics
└── requirements.txt         # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook bank_churn_smote.ipynb
```

> **Dataset**: Automatically downloads `BankChurners.csv` on first run if not present locally.
