# Smoothness Parameterization and Spectral Analysis in Penalized Least Squares 

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25031200.svg)](https://doi.org/10.5281/zenodo.25031200)

**Heriberto Espino-Montelongo and Daniela Cortés-Toto**  
Universidad de las Américas Puebla (UDLAP), Mexico

Research companion repository containing the synthetic observations, numerical illustrations, executable scripts, figures and verification materials for the manuscript of the same title.

The general-purpose Python implementation is maintained separately in [trendestimation](https://github.com/trendestimation/trendestimation) ([documentation](https://trendestimation.github.io/trendestimation/)). This repository is the paper-specific research compendium, not a second implementation of the library.

## Start here

- [Reproducibility notebook](notebooks/reproduce.ipynb) — guided walkthrough of the mathematics, numerical examples and published-figure inputs.
- [Numerical studies and results](docs/experiments.md) — what each study does, why it exists, and how to interpret it.
- [Reproduction instructions](docs/reproduction.md) — environment, exact source revisions, verification and full reruns.
- [Citation and archival plan](docs/citation.md) — separate records for the research compendium and the software.

## 1. The statistical problem

Given equally spaced observations $y\in\mathbb R^n$, a difference order $1\le d<n$, a fixed reference $\mu$, and $r=n-d$, penalized least squares estimates a trend by balancing fidelity to the observations against roughness:

$$
\widehat{\tau}_{\lambda,\mu}=\arg\min_\tau
\left\{\|y-\tau\|_2^2+\lambda\|D_d\tau-\mu\mathbf1_r\|_2^2\right\}.
$$

The finite-difference matrix $D_d$ has $r$ rows. The penalty $\lambda$ is nonnegative. With a reduced singular value decomposition $D_d=U\Sigma V^\top$, put $\rho_j=\sigma_j^2$, $w_j=\lambda\rho_j/(1+\lambda\rho_j)$ and $z=V^\top y-\mu\Sigma^{-1}U^\top\mathbf1_r$. Then

$$
\widehat{\tau}=y-V(w\odot z),\qquad
S_d(\lambda)=\frac{1}{r}\sum_{j=1}^{r}w_j.
$$

The normalized smoothness $S_d$ increases from zero (interpolation) to one (the constrained maximum-smoothness fit). Its inverse supplies a penalty for a desired smoothness. The effective degrees of freedom are $n-rS_d$. At $\mu=0$, the maximum-smoothness fit is a sampled polynomial of degree at most $d-1$.

The manuscript derives exact spectral expressions for residuals, leverage complements, classical leave-one-out cross-validation (CV), generalized cross-validation (GCV), residual-based information criteria and analytic CV derivatives. It separates criterion evaluation, numerical optimization and forecast evaluation. The spectral shrinkage identity and trace-based smoothness have established antecedents; the paper develops their combined finite-difference, fixed-reference formulation.

## 2. Numerical illustrations

| Study | What it establishes |
|---|---|
| Four-observation counterexample | Exact failure of convexity of CV and CV RMSE in normalized smoothness; a unique certified minimum for this particular witness. |
| Noisy-sine example (Figure 1) | Two detected local minima of third-order CV, separated by a local maximum. |
| Criterion comparison | Conditional choices using CV, GCV, residual AICc/BIC, known-variance SURE and a known-signal oracle. |
| Experiment001 | Orders 0–4, eight-step local-linear extrapolation. |
| Experiment002 | Orders 0–5, seventeen-step local-linear extrapolation, preserving the original observations. |
| Experiment003 (Figure 2 and selection table) | Polynomial degrees 0–5, difference orders 1–6, and seven-step degree-matched extrapolation. |

### Figure 1 — cross-validation can have multiple local minima

![Noisy-sine CV example](figures/cv_noisy_sine/cv_noisy_sine.png)

The lower detected minimum occurs at $S=0.960228$ and $\lambda\approx25852.96$, with CV RMSE 0.424042. The rougher minimum has CV RMSE 0.453777. This is a deliberately selected realization, not an estimate of the frequency of multimodality.

### Figure 2 — polynomial degree and forecasting

![Polynomial degree and smoothness](figures/order_forecast/order_forecast.png)

All models are selected using the same 64 training observations. The seven future observations are excluded from tuning. The polynomial degree $p$ corresponds to the PLS difference order $q=p+1$; the endpoint-anchored polynomial continuation is a separate rule, estimated from the final eight fitted values.

In this realization CV jointly selects $p=5$ at $S=1$ (CV RMSE 0.418865), while the $p=3$ continuation has the smallest seven-step signal RMSE (0.059619). This difference illustrates why retrospective smoothing selection need not optimize future extrapolation. It does not establish a universal degree ranking.

## 3. Quick start

Clone this repository, then run from its root:

~~~bash
python -m venv .venv
# Activate the environment: source .venv/bin/activate (Linux/macOS)
# or .venv\Scripts\Activate.ps1 (Windows PowerShell)
python -m pip install -r requirements.txt
python scripts/verify_archive.py
python -m jupyter lab notebooks/reproduce.ipynb
~~~

The notebook reads the archived results, independently verifies key identities and reconstructs the plots without modifying the archived data. Full historical reruns are optional and should be performed in a disposable copy; see the reproduction guide.

## 4. Repository organization

~~~text
notebooks/             Guided, executable reproduction notebook
docs/                  Study descriptions, methodology and archival instructions
experiments/           Original numbered scripts, outputs and manifests
figures/               Numerical examples and publication figure assets
provenance/            Selected criterion-comparison scripts and original records
verification/          Supplemental mathematical verification material
scripts/               Archive verification and import utilities
CITATION.cff           Citation metadata for this compendium
.zenodo.json           Zenodo deposit metadata
~~~

The original numerical results are retained; no new simulation or benchmark is implied by their transfer. File hashes and exact upstream Git revisions provide provenance. See the [byte-level archive inventory](archive_inventory.json) for every imported file.

## 5. Citation and availability

Please cite both the research compendium (for the paper-specific results) and the version of the trendestimation library used (for the software). The research compendium is archived through Zenodo ([DOI: 10.5281/zenodo.25031200](https://doi.org/10.5281/zenodo.25031200)). Use the version-specific DOI shown on the record for exact replication; the software has a separate citation. See [citation instructions](docs/citation.md).

The data are synthetic. No external observational dataset is required. Historical scripts and manifests are retained under their original names; the paper-facing figure captions do not depend on internal experiment identifiers.

## Verification record

The [initial archive import and validation workflow](https://github.com/heri-espino/Smoothness-Parameterization-and-Spectral-Analysis-in-Penalized-Least-Squares/actions/runs/48460485789) completed successfully: **104 exact archived files**, 19,243,366 bytes, **15 tests passed**, and all cells of the initial notebook executed. The inventory was independently compared with the committed Git tree; all 104 original blob IDs matched. The separate verification workflow initially ran before the archive was imported and failed because the inventory was not yet present; the import itself succeeded. See [Actions](https://github.com/heri-espino/Smoothness-Parameterization-and-Spectral-Analysis-in-Penalized-Least-Squares/actions) for current notebook verification. No numerical experiment was rerun.
