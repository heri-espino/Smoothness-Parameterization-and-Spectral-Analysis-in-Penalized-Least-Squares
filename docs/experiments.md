# Numerical studies and results

All observations are synthetic. The two main manuscript figures are the noisy-sine CV illustration and the degree-matched continuation dashboard. The earlier variants are retained for reproducibility, not presented as independent evidence.

## 1. Four-observation counterexample

For $y=(0,-3,0,2)^\top$, $d=1$, $\mu=0$, the exact rational CV function has right-hand curvature $-5/16$ in normalized smoothness at zero. The stationary polynomial has exactly one positive root (Descartes and Sturm certificates). Its minimum is at $\lambda\approx1.234203$, $S\approx0.646499$, CV RMSE $\approx2.320496$. Nonconvexity does not imply multimodality.

See [source and certificate](../figures/cv_nonconvex/) and [expanded proof](../verification/sections/appendix_cv_witness.tex).

## 2. Figure 1 — noisy sine wave

The design is $x_i=2\pi(i-1)/63$, $y_i=\sin(x_i)+0.4\varepsilon_i$, with 64 observations and independent standard-normal noise (NumPy default_rng seed 32). Use third differences and fixed reference zero. Scan 6001 log-penalties on [-25,35], refine derivative sign-change brackets with Brent's method, and independently verify by deleting one fidelity observation at a time.

| Stationary point | Smoothness | Penalty | CV RMSE |
|---|---:|---:|---:|
| Minimum | 0.321446 | 0.044147 | 0.453777 |
| Maximum | 0.650092 | 1.001903 | 0.478109 |
| Minimum | 0.960228 | 25852.96 | 0.424042 |

The lower detected minimum reduces CV RMSE by about 6.6%. A finite scan can miss roots; this is not an exact global certificate. The seed was selected to illustrate multimodality, not estimate its prevalence. See [frozen observations, profiles and code](../figures/cv_noisy_sine/).

## 3. Selection criteria

Let $e=y-\widehat\tau$, $h_i=H_{ii}$, $\nu=\operatorname{tr}H$, and RSS denote squared residual norm.

| Criterion | Definition | Interpretation |
|---|---|---|
| CV | $\frac1n\sum_i(e_i/(1-h_i))^2$ | Conditional leave-one-out error on the original grid |
| GCV | $n\,RSS/(n-\nu)^2$ | Uses mean leverage |
| Residual AICc | $\log(RSS/n)+(2\nu+1)/(n-\nu-2)$ | Requires admissible denominator |
| Residual BIC | $\log(RSS/n)+\nu\log(n)/n$ | Unattained interpolation infimum; report local finite minima |
| SURE | $RSS/n+2\sigma^2\nu/n-\sigma^2$ | Known noise variance |
| Oracle | $\|\widehat\tau-\tau_{\rm true}\|^2/n$ | Known training signal |

CV and GCV use analytic one-sided interpolation limits, not literal 0/0. The third-order comparison is preserved in [provenance/selector-comparison](../provenance/selector-comparison/) and [figures/selector_comparison](../figures/selector_comparison/). SURE and oracle have extra information.

## 4. Numbered forecast studies

| Study | Candidate orders | Horizon | Continuation |
|---|---|---:|---|
| [Experiment001](../experiments/experiment001/) | d=0–4 | 8 | Local linear, window 8 |
| [Experiment002](../experiments/experiment002/) | d=0–5 | 17 | Local linear, window 8 |
| [Experiment003](../experiments/experiment003/) | q=1–6, p=q−1 | 7 | Degree-matched polynomial, window 8 |

The training realization is shared. Experiment002 retains the first eight holdout observations and adds nine. Experiment003 uses the first seven. For the earlier identity penalty d=0, CV/GCV are flat and use the interpolation-limit convention.

For Experiment003, the continuation is anchored at the final fitted value:
$$
\widehat\tau_{n+k}=\widehat\tau_n+\sum_{j=1}^p c_{p,j}(k/7)^j,\quad k=1,\ldots,7.
$$
Coefficients are estimated by ordinary least squares on the final eight fitted values. The finite-penalty trend is generally not itself polynomial; only its maximum-smoothness limit lies in the corresponding polynomial nullspace.

### Final CV-selected models (Figure 2)

| Degree p | Order q | Trend RMSE | Seven-step signal RMSE |
|---:|---:|---:|---:|
| 0 | 1 | 0.125070 | 0.654344 |
| 1 | 2 | 0.092287 | 0.254424 |
| 2 | 3 | 0.068498 | 0.273545 |
| 3 | 4 | 0.073157 | 0.059619 |
| 4 | 5 | 0.077167 | 0.241675 |
| 5 | 6 | 0.090110 | 0.713720 |

Joint CV selects p=5 at S=1 (CV RMSE 0.418865); degree three has the lowest held-out signal RMSE. Future observations and errors are excluded from tuning. This single realization and forecast origin do not establish expected forecast risk or a universal ranking.

## 5. Data dictionary

Each numbered directory includes its original runner, README, outputs and manifest.

| File | Content |
|---|---|
| series.csv | Coordinates, generating signal, observations, partition |
| profiles.csv | Candidate penalties, smoothness, six criterion profiles (CV/GCV are MSE) |
| all_order_selections.csv | Conditional and joint selections, diagnostics and errors |
| refined_candidates.csv | Refined candidate minima |
| fits_forecasts.csv | Fitted values and predictions |
| forecast_curve.csv | Dense plotting coordinates and continuation paths (002/003) |
| forecast_coefficients.csv | Anchors and continuation coefficients (002/003) |
| max_smoothness_fits.csv | Constrained fits (003) |
| selection_table.tex, findings.tex | Generated manuscript table and findings |
| manifest.json | Historical configuration, environment and checksums |

The final three-panel PDF/SVG/PNG in [figures/order_forecast](../figures/order_forecast/) uses frozen Experiment003 inputs; the historical four-panel figure is retained unchanged.
