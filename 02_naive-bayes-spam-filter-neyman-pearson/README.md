# From-Scratch Multinomial Naive Bayes Spam Filter

A pure-NumPy implementation of a Multinomial Naive Bayes SMS spam classifier featuring Laplace smoothing, custom ROC/AUC verification, and Neyman–Pearson operating-point selection.

## Overview

Rather than relying on high-level ML wrappers, this repository builds the full text classification and statistical evaluation pipeline from first principles. It emphasizes proper train/validation/test isolation—constructing the vocabulary strictly on the training split and selecting the decision threshold on a held-out validation split before final test evaluation.

## Methodology

- **Robust Parsing & Tokenization**: Handles mixed comma/tab delimiters and constructs a bag-of-words count matrix from tokens appearing in at least 5 training messages.
- **Multinomial Naive Bayes**: Estimates class log-priors and Laplace-smoothed word log-likelihoods ($+1$ pseudo-count), scoring messages via log-posterior odds:
  $$s(\mathbf{x}) = \log P(\text{spam} \mid \mathbf{x}) - \log P(\text{ham} \mid \mathbf{x})$$
- **Feature Interpretability**: Ranks the top spam-indicative tokens by log-likelihood ratio $\log P(w \mid \text{spam}) - \log P(w \mid \text{ham})$.
- **Custom ROC & Dual AUC Verification**: Computes exact ROC step curves with tie-grouping and cross-checks trapezoidal AUC against the Mann–Whitney pairwise ranking formula.
- **Neyman–Pearson Thresholding**: Searches candidate thresholds on the validation set to maximize recall (True Positive Rate) subject to a strict false-alarm constraint ($\text{FPR} \le 1\%$), then compares test-set performance against the default MAP threshold ($t = 0$).

## Repository Structure

```text
.
├── naive_bayes_spam_filter.ipynb   # Full from-scratch implementation and ROC analysis
└── requirements.txt                # Python dependencies
```

## Quick Start

```bash
pip install -r requirements.txt
jupyter notebook naive_bayes_spam_filter.ipynb
```

> **Dataset**: The notebook automatically downloads `sms.csv` on first run if it is not present in the working directory.
