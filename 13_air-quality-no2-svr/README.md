# Air Quality NO2 Concentration Prediction via Hyperparameter-Tuned RBF-SVR

Nonlinear regression pipeline predicting ground-truth nitrogen dioxide ($\text{NO}_2$) concentrations from multi-sensor chemical and meteorological readings in the UCI Air Quality dataset using RBF-kernel Support Vector Regression.

## Overview

Low-cost metal-oxide air quality sensors exhibit nonlinear cross-sensitivities and frequent sensor dropouts (encoded as `-200` in the UCI dataset). This project implements careful sensor-dropout cleaning, leakage-free imputation and scaling, and cross-validated RBF-SVR hyperparameter tuning.

## Methodology

- **Sensor Cleaning**: Replaces UCI `-200` sentinel values with `NaN`, drops records missing ground-truth `NO2(GT)`, and imputes remaining missing sensor readings using training-set medians only.
- **Leakage-Free Scaling**: Applies a 60/20/20 train/validation/test split and fits `MinMaxScaler` strictly on the training split.
- **Hyperparameter Search**: Runs 3-fold `RandomizedSearchCV` over $C \in \{1, 10, 50, 100\}$, $\varepsilon \in \{0.01, 0.05, 0.1, 0.2\}$, and $\gamma \in \{\text{scale}, 0.05, 0.1, 0.5, 1.0\}$, then refits the best RBF-SVR on the full training set.
- **Evaluation**: Reports Validation and Test RMSE, MAE, and $R^2$, accompanied by time-index tracking and actual-vs-predicted parity plots.

## Repository Structure

```text
.
├── air_quality_no2_svr.ipynb   # Cleaning, RandomizedSearchCV SVR tuning, and diagnostics
└── requirements.txt            # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook air_quality_no2_svr.ipynb
```

> **Dataset**: Automatically downloads `AirQualityUCI.xlsx` on first run if not present locally.
