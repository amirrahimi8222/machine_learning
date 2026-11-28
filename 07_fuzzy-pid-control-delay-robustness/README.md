# Classical PID vs. Mamdani Fuzzy-PID Control Under Time Delay & Disturbances

Control systems simulation comparing classical Ziegler–Nichols PID tuning, Padé time-delay robustness under measurement noise and sinusoidal disturbances, and Mamdani Fuzzy-PID gain scheduling in Python.

## Overview

Fixed-gain PID controllers perform well on nominal linear plants but degrade when transport delays, external disturbances, or unmodeled dynamics are introduced. This project uses `python-control` and `scikit-fuzzy` to analyze closed-loop stability, transient metrics, and rule-based fuzzy gain adaptation.

## Experiments

1. **Ziegler–Nichols PID Baseline**: Tunes a PID controller for the integrating plant $G(s) = \frac{1}{s(s+1)}$ from ultimate gain/period $(K_u, T_u)$ and reports rise time, settling time, and percent overshoot.
2. **Padé Delay, Noise & Disturbance Robustness**:
   - Evaluates a 3rd-order Padé approximation ($\tau = 1.0\,\text{s}$) on $G(s) = \frac{1}{s(s+1)}$ under Gaussian sensor noise and a $0.5\,\text{Hz}$ sinusoidal disturbance.
   - Evaluates a 1st-order Padé delay ($\tau = 0.5\,\text{s}$) on an overdamped 2nd-order plant $G_2(s) = \frac{1}{(s+1)^2}$ with additive measurement noise.
3. **Mamdani Fuzzy-PID Gain Scheduler**: Defines triangular membership functions over tracking error $e$ and error derivative $\Delta e$ to infer adaptive gains $(K_p, K_i, K_d)$, then simulates the resulting closed-loop step response on $H(s) = \frac{1}{s^2 + 3s + 2}$.

## Repository Structure

```text
.
├── fuzzy_pid_control.ipynb   # PID tuning, delay/disturbance simulations, and Fuzzy-PID design
└── requirements.txt          # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook fuzzy_pid_control.ipynb
```
