# Citation and Zenodo archival plan

Two distinct, versioned research objects should be cited:

| Record | Purpose | DOI |
|---|---|---|
| Research compendium (this repository) | Paper-specific observations, code, figures and results | Pending |
| [trendestimation](https://github.com/trendestimation/trendestimation) | Reusable Python software | Pending |

CITATION.cff and .zenodo.json are draft metadata for the research compendium. The library has independent software authorship and citation metadata; do not transfer the manuscript author list to the library without confirmation.

Before release, confirm author metadata, licensing and that the archive matches the final manuscript. Verify the notebook and archive on a clean machine. Enable the intended public repository in the [Zenodo GitHub integration](https://zenodo.org/account/settings/github/), and create a versioned release (e.g. v1.0.0) when approved. Alternatively deposit the verified release archive manually. Repeat for the canonical library repository. Prefer version-specific DOIs for reproducing numerical results, rather than only the concept DOI. Update both citation files and the manuscript's Data availability statement with actual resolved DOI links.

No Zenodo deposit, DOI or journal submission is implied by this initialization. Until a DOI is available, cite the Git commit and repository URL.

Suggested citation: Espino-Montelongo, H., and Cortés-Toto, D. *Smoothness Parameterization and Spectral Analysis in Penalized Least Squares — Research Compendium*. GitHub. Cite the software separately using its own citation metadata.
