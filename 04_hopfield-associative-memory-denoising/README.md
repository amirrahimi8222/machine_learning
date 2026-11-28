# Hopfield Associative Memory for Binary Image Denoising & Inpainting

From-scratch NumPy implementation of a Hebbian Hopfield recurrent neural network evaluated on binary image restoration under random bit-flip noise and pixel erasure (missing data).

## Overview

Hopfield networks store binary patterns as local energy minima of a symmetric recurrent weight matrix. This project investigates associative memory recall across three regimes: single-pattern denoising, multi-pattern storage capacity degradation, and missing-pixel inpainting.

## Methodology

- **Hebbian Learning**: Encodes binary images into bipolar vectors $\mathbf{s} \in \{-1, +1\}^N$ and constructs a zero-diagonal symmetric weight matrix:
  $$\mathbf{W} = \frac{1}{P} \sum_{p=1}^{P} \mathbf{s}^{(p)} (\mathbf{s}^{(p)})^\top, \quad W_{ii} = 0$$
- **Asynchronous Recall**: Iteratively updates neuron states until convergence to a fixed-point attractor.
- **Bit-Flip Noise Sweep**: Evaluates single-pattern and 5-pattern recovery accuracy across noise levels from $0\%$ to $90\%$ (demonstrating sharp phase transitions near $50\%$ bit-flip inversion).
- **Missing-Pixel Inpainting**: Represents erased pixels as neutral $0$ states in bipolar space and benchmarks reconstruction accuracy across $10\%$–$70\%$ erasure rates.
- **Offline Reproducibility**: Supports external binary image sets and automatically falls back to five generated $32 \times 32$ geometric patterns if offline.

## Repository Structure

```text
.
├── hopfield_associative_memory.ipynb   # Hopfield network, noise sweeps, and inpainting experiments
└── requirements.txt                    # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook hopfield_associative_memory.ipynb
```
