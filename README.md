# Machine Learning, Probabilistic Modeling & Intelligent Control

A curated collection of 14 self-contained projects spanning statistical decision theory, from-scratch generative models, neural architectures, fuzzy control systems, and applied engineering data analysis. Each directory is structured as an independent module with its own notebook/script, dependency specification, and detailed documentation.

---

## Project Directory

### 1. Statistical Pattern Recognition & Probabilistic ML
| # | Project | Focus & Key Methods |
| :-: | :--- | :--- |
| 01 | [Bayesian Decision Theory & Risk Analysis](./01_bayesian-decision-theory-risk-analysis) | 3-class Gaussian LDA projection, vanishing-class prior analysis, Monte Carlo verification, asymmetric Bayes risk, and optimal reject option |
| 02 | [Naive Bayes Spam Filter (Neyman–Pearson)](./02_naive-bayes-spam-filter-neyman-pearson) | Pure-NumPy Multinomial Naive Bayes with Laplace smoothing, manual ROC/AUC verification, and Neyman–Pearson thresholding ($\text{FPR} \le 1\%$) |
| 03 | [Generative Classifiers: GNB vs. Regularized QDA](./03_generative-classifiers-gnb-vs-qda) | From-scratch Gaussian Naive Bayes (variance flooring) vs. covariance-regularized QDA on UCI *E. coli*, plus manual Macro/Micro/Weighted F1 |

### 2. Neural Architectures & Deep Learning
| # | Project | Focus & Key Methods |
| :-: | :--- | :--- |
| 04 | [Hopfield Associative Memory & Denoising](./04_hopfield-associative-memory-denoising) | Hebbian recurrent associative memory benchmarked under bit-flip noise sweeps, multi-pattern capacity limits, and missing-pixel inpainting |
| 05 | [RBF Networks: PyTorch vs. From-Scratch NumPy](./05_rbf-networks-pytorch-vs-scratch) | Custom learnable `RBFLayer` in PyTorch vs. Dense MLP (California Housing), alongside a NumPy K-Means + Ridge RBF model (industrial evaporator) |
| 12 | [Telecom MLP Ablation & Softmax Ensemble](./12_telecom-mlp-ablation-ensemble) | Controlled 10-model Keras ablation study across depth, width, BatchNorm, Dropout, L2 decay, optimizers, and top-$K$ softmax ensembling |

### 3. Fuzzy Control, Dynamical Systems & Hybrid AI
| # | Project | Focus & Key Methods |
| :-: | :--- | :--- |
| 07 | [Fuzzy-PID Control & Time-Delay Robustness](./07_fuzzy-pid-control-delay-robustness) | Ziegler–Nichols PID tuning, Padé delay robustness under noise and sinusoidal disturbances, and Mamdani Fuzzy-PID gain scheduling |
| 08 | [Fuzzy Truck Backer-Upper Controller](./08_fuzzy-truck-backer-upper-control) | 9-rule Mamdani fuzzy steering controller (`scikit-fuzzy`) for autonomous reverse parking with multi-start kinematic phase-plane evaluation |
| 09 | [Fuzzy Nonlinear System Identification](./09_fuzzy-nonlinear-system-identification) | Gaussian fuzzy basis identification of a multi-harmonic nonlinear discrete-time plant via nonlinear least squares ($R^2 = 0.9994$ on test) |
| 10 | [Heart Disease ML & Fuzzy Risk Assessment](./10_heart-disease-ml-fuzzy-risk) | Supervised classifier benchmark, Chi-Square feature ranking, Bayesian Beta credible intervals for sensitivity/specificity, and Mamdani risk scoring |

### 4. Applied Engineering, Telemetry & Tabular ML
| # | Project | Focus & Key Methods |
| :-: | :--- | :--- |
| 06 | [Photovoltaic I–V Curve Fault EDA](./06_pv-iv-curve-fault-eda) | Schema/physics validation ($P = V \cdot I$), electrical parameter extraction ($V_{oc}, I_{sc}, P_{\text{mpp}}, \text{FF}$), leakage audit, and 300-DPI fault plots |
| 11 | [IODA Regional Internet Outage Collector](./11_ioda-internet-outage-collector) | Resilient Python telemetry pipeline harvesting BGP, ping reachability, and latency from Georgia Tech's IODA v2 API across 31 provinces |
| 13 | [Air Quality $\text{NO}_2$ Prediction with RBF-SVR](./13_air-quality-no2-svr) | Sensor dropout cleaning (`-200` handling), leakage-free imputation/scaling, and cross-validated `RandomizedSearchCV` RBF-SVR regression |
| 14 | [Imbalanced Bank Churn Classification (SMOTE)](./14_bank-churn-smote-classification) | Leakage-safe preprocessing and direct test-set precision/recall/ROC-AUC comparison before and after training-fold SMOTE oversampling |

---

## Core Tech Stack

- **Scientific Computing & Visualization:** `NumPy`, `SciPy`, `Pandas`, `Matplotlib`, `Seaborn`
- **Machine Learning & Deep Learning:** `PyTorch`, `TensorFlow / Keras`, `scikit-learn`, `imbalanced-learn`
- **Control & Intelligent Systems:** `python-control`, `scikit-fuzzy`
- **Data Engineering & Utilities:** `Requests`, `Pillow`, `gdown`

---

## Getting Started

Each project is self-contained and includes its own `requirements.txt` and `README.md`. To run any project locally:

```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME/08_fuzzy-truck-backer-upper-control
pip install -r requirements.txt
jupyter notebook
```

> **Reproducibility Notes**
> - Random seeds are fixed across experiments, and all feature scalers, imputers, vocabularies, and oversamplers (`SMOTE`) are fit strictly on training splits to prevent data leakage.
> - Projects relying on public benchmark datasets automatically fetch them on first execution (except Project 06, which expects `curves_data.csv` and `curves_summary.csv` inside a local `data/` folder).

---

## Author

**Amirhossein Rahimi**  
B.Sc. in Electrical Engineering, K. N. Toosi University of Technology (KNTU)  
*Interests: Machine Learning, Signal Processing, Probabilistic Modeling, and Intelligent Control*

- GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)
- Email: `your.email@example.com`
