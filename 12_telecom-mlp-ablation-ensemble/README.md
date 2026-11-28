# Telecom Customer Classification: Systematic MLP Ablation & Softmax Ensemble

A controlled deep learning ablation study on the 4-class `teleCust1000t.csv` telecom customer segmentation dataset, isolating the impact of network depth, width, Batch Normalization, Dropout, L2 weight decay, optimizers, and probability-averaging ensembling.

## Overview

Tabular neural networks are sensitive to architectural and regularization choices—especially on moderate-sized datasets ($N = 1{,}000$). This project runs 10 systematically controlled Keras MLP configurations under a fixed stratified 70/20/10 split and leakage-free `MinMaxScaler` preprocessing.

## Ablation Matrix

- **Capacity (Depth & Width)**: 1-layer (16, 32 units) vs. 2-layer (16→8, 30→15 units) ELU networks.
- **Normalization & Regularization**: Batch Normalization, Dropout ($p = 0.2, 0.3$), and L2 kernel weight decay ($\lambda = 10^{-4}$).
- **Optimizers**: Direct validation-curve comparison across SGD, Adam, RMSprop, and Adagrad.
- **Top-$K$ Softmax Ensemble**: Ranks all 10 configurations by validation accuracy and averages predicted softmax probabilities across the top 4 models on the held-out test set.

## Repository Structure

```text
.
├── telecom_mlp_ablation.ipynb   # EDA, 10-model ablation study, optimizer curves, and ensemble
└── requirements.txt             # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook telecom_mlp_ablation.ipynb
```

> **Dataset**: Automatically downloads `teleCust1000t.csv` if not present locally.
