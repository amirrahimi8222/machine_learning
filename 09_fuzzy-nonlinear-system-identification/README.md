# Fuzzy Nonlinear System Identification via Nonlinear Least Squares

Identification of a nonlinear discrete-time dynamical system using Gaussian fuzzy basis functions with rule consequents optimized via `scipy.optimize.least_squares`.

## Overview

Nonlinear black-box system identification is essential when analytical plant models are unavailable or contain complex multi-harmonic nonlinearities. This project models the unknown static nonlinearity inside a 2nd-order difference equation and evaluates generalization on held-out test trajectories.

## System & Model

- **Target Discrete-Time Plant**:
  $$y(k) = 0.3\,y(k-1) + 0.6\,y(k-2) + g(u(k))$$
  where $g(u) = 0.6\sin(\pi u) + 0.3\sin(3\pi u) + 0.1\sin(5\pi u)$ for $u(k) \sim \mathcal{U}(-1, 1)$.
- **Fuzzy Basis Approximator**: Uses 12 uniformly spaced Gaussian membership functions ($\sigma = 0.25$) with normalized firing-strength weighting:
  $$\hat{g}(u) = \frac{\sum_{l=1}^{12} \theta_l \,\mu_l(u)}{\sum_{l=1}^{12} \mu_l(u)}$$
- **Optimization & Validation**: Optimizes consequent weights $\boldsymbol{\theta}$ on the first 80% of samples and tests generalization on the held-out 20%, achieving **Test MSE = 0.000143**, **Test MAE = 0.00989**, and **$R^2 = 0.9994$**, along with tight closed-plant output tracking $\hat{y}(k)$.

## Repository Structure

```text
.
├── fuzzy_system_identification.ipynb   # Plant simulation, fuzzy identification, and residual plots
└── requirements.txt                    # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook fuzzy_system_identification.ipynb
```
