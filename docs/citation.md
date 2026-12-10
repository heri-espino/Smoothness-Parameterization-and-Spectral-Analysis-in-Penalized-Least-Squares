# Citation and Zenodo archive

Two distinct, versioned research objects should be cited:

| Record | Purpose | DOI |
|---|---|---|
| Research compendium (this repository) | Paper-specific observations, code, figures and results | [10.5281/zenodo.25031200](https://doi.org/10.5281/zenodo.25031200) |
| [trendestimation](https://github.com/trendestimation/trendestimation) | Reusable Python software | Pending |

CITATION.cff and .zenodo.json provide metadata for the research compendium. The library has independent software authorship and citation metadata; do not transfer the manuscript author list to the library without confirmation.

Before release, confirm author metadata, licensing and that the archive matches the final manuscript. Verify the notebook and archive on a clean machine. Enable the intended public repository in the [Zenodo GitHub integration](https://zenodo.org/account/settings/github/), and create a versioned release (e.g. v1.0.0) when approved. Alternatively deposit the verified release archive manually. Repeat for the canonical library repository. Prefer version-specific DOIs for reproducing numerical results, rather than only the concept DOI. Update both citation files and the manuscript's Data availability statement with actual resolved DOI links.

The DOI above is confirmed by the repository's Zenodo integration badge. Its version-specific versus concept scope has not been independently verified; consult the record before citing a particular version. Both original GitHub release tags v1.0.0 and v1.0.1 refer to the identical source commit `a52e1439c46c1ae25fbe6588b5827796b6cf2c09`. Preserve that archived commit and do not retag it to later documentation changes.

Suggested citation: Espino-Montelongo, H., and Cortés-Toto, D. *Smoothness Parameterization and Spectral Analysis in Penalized Least Squares — Research Compendium*. Zenodo. [10.5281/zenodo.25031200](https://doi.org/10.5281/zenodo.25031200). Cite the software separately using its own citation metadata.
