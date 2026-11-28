# Fuzzy Logic Controller for Autonomous Truck Backer-Upper Parking

A Mamdani fuzzy inference steering controller implemented with `scikit-fuzzy` to autonomously reverse a vehicle to a loading dock ($x_{\text{goal}} = 0$, $\phi_{\text{goal}} = 90^\circ$) from arbitrary initial positions and orientations.

## Overview

The classic truck backer-upper benchmark is a nonlinear, unstable backward-kinematic control task where small heading errors amplify during reverse motion. This project designs a 9-rule interpretable fuzzy steering controller and validates closed-loop convergence across multiple starting poses.

## Control Design

- **Inputs (Antecedents)**:
  - Lateral position error $e_x \in [-20, 20]$ (`negative`, `zero`, `positive`)
  - Heading angle error $e_\phi \in [-90^\circ, 90^\circ]$ (`negative`, `zero`, `positive`)
- **Output (Consequent)**:
  - Steering wheel angle $\theta \in [-30^\circ, 30^\circ]$ (`negative`, `zero`, `positive`)
- **Membership Functions**: Trapezoidal outer sets and triangular center sets for smooth zero-error regulation.
- **Backward Kinematic Plant**: Updates lateral position $x$ and vehicle orientation $\phi$ iteratively with numerical clamping on `arcsin` and state bounds until reaching the dock tolerance.

## Visualizations

- Membership function plots for $e_x$, $e_\phi$, and $\theta$.
- Time-domain convergence of position $x$ and heading $\phi$.
- 2D backing trajectory and steering angle profile $\theta(x)$.
- Multi-start phase-plane trajectories ($\phi$ vs. $x$) from four distinct initial poses: $(10, 90^\circ)$, $(15, 60^\circ)$, $(6, 120^\circ)$, and $(-12, 70^\circ)$.

## Repository Structure

```text
.
├── fuzzy_truck_backer_upper.ipynb   # Fuzzy controller, kinematic simulator, and trajectory plots
└── requirements.txt                 # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook fuzzy_truck_backer_upper.ipynb
```
