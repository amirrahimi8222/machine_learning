# Radial Basis Function (RBF) Networks: PyTorch Learnable Layer vs. NumPy K-Means/Ridge

Two complementary Radial Basis Function (RBF) regression implementations: an end-to-end differentiable PyTorch `RBFLayer` benchmarked against a Dense MLP, and a classical two-stage NumPy RBF network using K-Means centers and closed-form Ridge regression.

## Overview

RBF networks bridge kernel methods and neural architectures by mapping inputs through localized Gaussian basis functions before a linear readout. This repository contrasts gradient-based joint optimization of centers and widths in PyTorch against classical unsupervised-center + linear-least-squares training from scratch.

## Experiments

### Part 1: PyTorch Learnable RBF Layer vs. Dense MLP (California Housing)
- Implements a custom `nn.Module` (`RBFLayer`) with trainable centers $\mathbf{c}_j$ and unconstrained $\log \sigma_j$ parameters to guarantee strictly positive kernel widths.
- Trains both `PyTorchRBFNet` (64 centers) and a 2-hidden-layer `DenseMLP` (64 → 32 → 1) on standardized California Housing data using Adam and MSE loss.
- Compares training convergence curves and held-out test MSE / RMSE.

### Part 2: From-Scratch NumPy RBF Network (Industrial Evaporator)
- Selects $M = 15$ Gaussian centers via `KMeans`, sets isotropic bandwidth $\sigma = d_{\max} / \sqrt{2M}$, and solves for output weights analytically via regularized least squares:
  $$\mathbf{w} = (\boldsymbol{\Phi}^\top \boldsymbol{\Phi} + \lambda \mathbf{I})^{-1} \boldsymbol{\Phi}^\top \mathbf{y}$$
- Applies leakage-free min–max normalization fit strictly on the training split and evaluates test RMSE with tracking and parity plots.

## Repository Structure

```text
.
├── rbf_networks_comparison.ipynb   # PyTorch RBFLayer benchmark + NumPy K-Means/Ridge RBF
└── requirements.txt                # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook rbf_networks_comparison.ipynb
```
