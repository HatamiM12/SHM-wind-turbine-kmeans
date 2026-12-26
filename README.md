# Unsupervised crack detection on a floating wind turbine model (k-means from scratch)

Can vibration signals reveal damage **without any damage labels**, when the wind keeps changing?

This project implements k-means in plain Python (K-means++ and multiple restarts) and applies it to 540 vibration signals from a lab-scale floating offshore wind turbine model.

## Key result

After removing the effect of wind conditions, k-means with K = 2 split the signals into a group dominated by cracked states and a group with the rest.

| Measure | Result |
|---|---|
| Cracked signals found (recall) | 140 / 180 = **77.8%** |
| Non-cracked signals kept out (specificity) | 301 / 360 = **83.6%** |
| Precision of the crack group | 140 / 199 = **70.4%** |
| Accuracy | 441 / 540 = **81.7%** |
| Baseline: always predict "no crack" | 66.7% |

Labels were not used for clustering or for choosing K. They were used afterwards to name the crack group and to evaluate it.

## Data

- 540 signals: 6 health states x 9 wind conditions x 10 measurements
- States: healthy (H), loosened bolt (B), added masses (M1, M2), cracks (C1, C2)
- Each signal: 30,720 samples at 1,024 Hz
- 11 features per signal: RMS, peak, kurtosis, dominant frequency, spectral centroid and 6 band-energy shares

Source: UPATRAS floating wind turbine vibration dataset, Mendeley Data, [DOI 10.17632/zmbjjg9kbj.1](https://doi.org/10.17632/zmbjjg9kbj.1), CC BY 4.0. Related paper: Korolis, Bourdalos, Sakellariou (2025), *Sensors* 25(4), 1170.

The raw signals are not included in this repository (about 290 MB). `data/features.csv` holds the extracted features, and `extract_features.py` shows how they were computed.

## Method

1. Extract 11 features from each signal.
2. Standardise the features **within each wind condition**.
3. Cluster with k-means (K-means++ starts, 10 restarts).
4. Choose K with the elbow and silhouette methods.

## Experiments

ARI (adjusted Rand index) compares clusters with the 6 true states: 1 is a perfect match, about 0 is random.

| Data | K | ARI | Observation |
|---|---|---|---|
| One wind condition (60 signals) | 3 | 0.55 | Three groups: healthy + bolt, both cracks, both masses |
| One wind condition | 6 | 0.38 | Lower J, but a worse match with the true states |
| All 540, standardised globally | 3 | 0.09 | One cluster is almost entirely wind condition 3_3 |
| All 540, standardised per wind | 3 | 0.12 | Wind 3_3 no longer has its own cluster |
| All 540, standardised per wind | 2 | 0.11 | Crack vs non-crack split (result above) |

The ARI of the last row is low because 2 clusters are compared with 6 states.

### Choosing K

![Elbow and silhouette](images/choose_k.png)

The silhouette score is clearly highest at K = 2 (0.38, against about 0.23 or less for K = 3 to 8). The elbow curve has no sharp bend.

## PCA view of the features

PCA was implemented in `pca.py` (NumPy is used for the eigen-decomposition) to view the 11 features in two dimensions. On the within-wind standardised data, its first two components match scikit-learn up to the sign of each axis.

**Global standardisation** (PC1 + PC2 keep 71.2% of the variance): wind condition 3_3 stands apart.

![PCA coloured by wind condition](images/pca_wind.png)

**Within-wind standardisation** (69.5%): the cracked states (C1, C2) tend to shift along PC1, while healthy, bolt and added-mass states largely overlap. The separation is partial and is judged visually from the plot.

![PCA coloured by state](images/pca_state.png)

## Verification

k-means with K = 3 on the per-wind standardised data:

- Independent runs: J = 2856.47 (this code) and 2856.84 (scikit-learn `KMeans`).
- scikit-learn started from this code's final centres gives the same J and identical assignments (ARI 1.0).

## Limitations

- The bolt loosening and added masses are **not** detected with these features.
- The wind condition of each signal must be known, with enough signals per condition.
- Every wind condition here has the same mix of health states. A real turbine would more likely need a healthy reference per wind condition.
- Wind direction 3 still leans towards one cluster, so the wind effect is reduced, not fully removed.
- A silhouette of 0.38 means the two groups partly overlap.
- This is lab-scale data, and there is no separate test set.

## Repository

| File | Content |
|---|---|
| `kmeans.py` | k-means, K-means++ and restarts, standard library only |
| `01_toy_kmeans.ipynb` | Building the algorithm step by step on toy data |
| `02_shm_clustering.ipynb` | Experiments on the turbine data |
| `pca.py` | PCA: centering, covariance, sorting and projection |
| `03_pca_turbine.ipynb` | PCA plots of the turbine features |
| `extract_features.py` | Feature extraction from the raw signals |
| `data/features.csv` | 540 rows of features |

## Run it

```bash
pip install -r requirements.txt
jupyter notebook 02_shm_clustering.ipynb   # clustering
jupyter notebook 03_pca_turbine.ipynb      # PCA
```
