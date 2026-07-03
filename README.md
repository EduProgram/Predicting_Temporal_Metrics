# Predicting Temporal Metrics in Dynamic Systems Using Machine Learning

Official implementation of the paper:

> **Predicting Temporal Metrics in Dynamic Systems Using Machine Learning**  
> *Eduardo S. O. Marques, Saulo Moraes Villela, Heder Soares Bernardino, Alex Borges Vieira*  
> International Conference on Computational Science and Its Applications (ICCSA), 2026.

---

## Overview

Understanding the evolution of dynamic systems is fundamental in several domains, including epidemiology, communication networks, transportation systems, and social networks.

This repository investigates the prediction of **temporal centrality metrics** in **Time-Varying Graphs (TVGs)** using Machine Learning forecasting models.

Instead of reconstructing the future network topology, this work formulates the problem as a **time series forecasting task**, where historical observations of temporal metrics are used to predict future values.

The proposed approach provides:

- direct prediction of temporal centrality metrics;
- no need to estimate future graph topology;
- computationally efficient forecasting;
- interpretable machine learning models.

---

## Methodology

The experimental workflow is illustrated below.

```
Raw temporal interactions
            │
            ▼
     TVG construction
            │
            ▼
 Temporal Metrics Computation
      (CT and TCC)
            │
            ▼
 Time Series Construction
      (Lag Features)
            │
            ▼
 Machine Learning Models
            │
            ▼
 Performance Evaluation
```

---

## Implemented Models

The following forecasting models are available:

| Model | Description |
|--------|-------------|
| Linear Regression | Baseline linear model |
| ElasticNet | Linear model with L1/L2 regularization |
| Multilayer Perceptron (MLP) | Feedforward neural network |
| Temporal Convolutional Network (TCN) | Deep temporal learning model |

---

## Temporal Metrics

The repository currently supports:

| Metric | Description |
|--------|-------------|
| Cover Time (CT) | Average diffusion time required to reach a fraction of the network |
| Time-constrained Coverage (TCC) | Fraction of nodes reached within a fixed temporal budget |

---

## Datasets

### MOSAR Dataset

Real-world temporal contact network collected inside a hospital environment.

- 160 participants
- RFID contact sensors
- 40,320 temporal snapshots
- Face-to-face interactions

### Random TVG

Synthetic Time-Varying Graph generated using independent Erdős–Rényi graphs.

- 160 nodes
- 800 temporal snapshots
- Probability:

```
p = 0.01 * ln(n) / n
```

---

## Repository Structure

```text
Predicting_Temporal_Metrics/
│
├── codes/
│   ├── Lag_Metrics_Prediction.ipynb
│   └── Otimized_Dataset_Creation.ipynb
│
├── datasets/
│   ├── MAG_MOSAR/
│   └── OUTPUTS/
│
├── LICENSE
└── README.md
```

---

## Results

The experiments compare four forecasting models on two temporal network datasets.

The evaluated metrics include:

- MAE
- MSE
- RMSE
- MAPE
- R²
- Adjusted R²

The experimental results demonstrate that simple linear models outperform more complex neural architectures, achieving up to **30% lower prediction error** while maintaining high interpretability.

---

## Citation

If you use this repository, please cite our paper.

```bibtex
@inproceedings{marques2026predicting,
  title={Predicting Temporal Metrics in Dynamic Systems Using Machine Learning},
  author={Marques, Eduardo SO and Villela, Saulo Moraes and Bernardino, Heder Soares and Vieira, Alex Borges},
  booktitle={International Conference on Computational Science and Its Applications},
  pages={141--156},
  year={2026},
  organization={Springer}
}
```

---

## License

This project is licensed under the MIT License.

See the LICENSE file for details.

---

## Contact

**Eduardo S. O. Marques**

Graduate Program in Computational Modeling

Federal University of Juiz de Fora (UFJF)

📧 eduardo.santos@estudante.ufjf.br, eduardo.santos.oli.mar@gmail.com
