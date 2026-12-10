# Reproduction guide

## Quick verification

Use Python 3.11 and install requirements.txt from the repository root.

~~~bash
python -m pip install -r requirements.txt
python scripts/verify_archive.py
python -m pytest experiments/experiment002/test_outputs.py experiments/experiment003/test_outputs.py --import-mode=importlib -q
python scripts/check_notebook.py
python -m jupyter lab notebooks/reproduce.ipynb
~~~

The notebook reads the archived observations and outputs and independently verifies spectral identities, forecast coefficients and RMSE. No network access is needed after installing dependencies. Its explanatory plots are not replacements for the exact publication vector figures.

## Historical runners

Use a disposable copy: original runners write to their own output folders. Install the general-purpose library at the exact source snapshot:

~~~bash
python -m pip install "git+https://github.com/heri-espino/trendestimation.git@486675f8caa8ecf097a5c410d9e1e641a432f727"
python -m pip install awesomefigures==0.1.0
~~~

The earlier CV-method validation used library commit f170eb48f80822609ef1ec946e85dfc6e3ae6d42. The snapshot above is a convenience pin; each original run's exact source revision is recorded in its manifest. For exact historical replication, use that corresponding software revision. The final study records Python 3.11.17, NumPy 2.4.6, SciPy 1.17.1, Matplotlib 3.11.2 and AwesomeFigures 0.1.0. Install these versions when available for your platform; broader dependencies are used for the walkthrough. Cross-platform numerical and rendering differences may occur.

From the disposable repository root (in order, since later studies read earlier results):

~~~bash
python figures/cv_nonconvex/render.py
python figures/cv_noisy_sine/render.py
python figures/cv_noisy_sine/verify_library_example.py
python figures/selector_comparison/render.py
python experiments/experiment001/run.py
python experiments/experiment002/run.py
python experiments/experiment003/run.py
~~~

To reproduce the final publication figure, run `python figures/order_forecast/render.py` against a separate copy of the **original frozen archive**. It checks its archived inputs, including line-ending normalization. Fresh numerical reruns may not produce the same byte hashes. The original output tests include historical runner-name and font assertions; use them against the original archive. Original per-study READMEs refer to the monorepo paths; the commands here adapt those paths to the standalone repository.

## Provenance and scope

The exact source is [upstream commit 486675f8caa8ecf097a5c410d9e1e641a432f727](https://github.com/heri-espino/trendestimation/tree/486675f8caa8ecf097a5c410d9e1e641a432f727/paper/csda-numerical-methods-for-cv-I), including the approved title and final three-panel Figure 2. The archive inventory records original paths, Git blob identities, sizes and SHA-256. Imported files are copied without modification. Only paper-specific numerical materials and selected supplemental mathematical sources are imported; unrelated manuscripts and third-party literature are excluded.

The paper presents finite-sample identities and theoretical costs, not measured runtime superiority. The current library computes both SVD sides; right-only preparation is an algebraic option rather than a measured software speedup. Finite scans do not certify global minima. Forecast evidence concerns one selected realization and one origin.
