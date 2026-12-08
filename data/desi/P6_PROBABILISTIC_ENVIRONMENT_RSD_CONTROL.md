# P6 probabilistic environment and redshift-space robustness control

Date: 2026-12-08. Status: PROPOSED / OUTCOME-BLIND / NOT EXECUTED. P6 prediction (void–filament expansion contrast), P5 publication track; not the P6 black-hole paper.

## External observation and provenance

Tern's SoCT watch flagged Zapata-Zuluaga et al., *The Cosmic Web in the DESI Early Data Release: A Probabilistic Environment Catalog*, arXiv:2604.01456 ([v2](https://arxiv.org/abs/2604.01456v2), [record](https://arxiv.org/abs/2604.01456)); reported in [Living Observations](https://docs.google.com/document/d/1C4YuL_hY108KC983laKtwcGBkf6kV3z6LsyaPyiQ3Q0/edit). The accessible abstract describes ASTRA, a stochastic topological classifier using observed positions and matched random catalogs, with object-level probabilities and entropy for four web classes across DESI EDR tracers. The precise revised-version treatment of peculiar velocities was reported by Tern; v2 full text was not independently accessible in this pass and must be checked before reproducing its specific methods or attributing quantitative RSD results. This EDR catalog is not an interchangeable replacement for DR1/DESIVAST.

The methodological question is whether peculiar velocities, which displace inferred radial positions in redshift space, change environment assignments enough to bias the proposed expansion contrast. Classification uncertainty is not itself evidence of differential expansion. ASTRA probabilities from stochastic realizations are not automatically calibrated probabilities of real-space membership.

## Proposed paired conventional-null experiment

1. Select an independently documented standard Lambda-CDM mock with matched object IDs, real-space positions and peculiar velocities, preferably DESI-like tracers and selection. Verify units, cosmology, redshift, velocity conventions, sky coverage and availability. Density-only Quijote histories do not suffice for this test.
2. Construct paired real-space and redshift-space samples of the same objects. In the low-redshift/plane-parallel convention, comoving displacement is v_parallel/(a H(z)) along the line of sight (convert Mpc to h^-1 Mpc as needed); for survey light cones use observer-relative radial velocities and a consistent redshift-distance transformation. Preserve geometry, seeds, classifier thresholds, smoothing/scale, masks and matched random-catalog policy. Report selection-induced membership changes separately from matched-ID changes.
3. Run the same four-class classifier in both spaces, with fixed settings and common stochastic seeds where applicable. A positive filament classifier is required: non-void or density rank alone is not a filament label. If ASTRA is used, pin code/catalog version and verify EDR-to-mock applicability without fitting to H0 outcomes.
4. Report the 4x4 real-to-redshift-space transition matrix (counts and row-normalized rates), per-class completeness and purity relative to the real-space reference, aggregate flip fraction and direct void–filament confusion. Include unsupported/unclassified and boundary losses separately. Stratify by redshift, tracer, velocity magnitude, mask support and class confidence with predefined bins; quantify variation across independent realizations and spatial blocks.
5. Compare probability vectors, entropy and hard-label stability; assess calibration against the real-space reference using held-out mocks (e.g. reliability curves and Brier score). Probability-weighted analyses remain exploratory and must retain covariance and shared membership uncertainty. Freeze any confidence thresholds before outcome access.
6. Only in a separately reviewed mock protocol, propagate classification changes through the existing expansion estimator under a conventional flow/selection null. Compare paired apparent contrasts and uncertainty with velocities enabled/disabled; distinguish classification-only effects from velocity contamination of the distance/redshift estimator and their correlation. Use independent realizations, matched selection and spatial covariance; no real distance outcomes needed. This is not a claim that the conventional null has zero apparent contrast.

## Relationship to existing work

- [CF4 geometry audit](P6_COSMICFLOWS_OVERLAP_AUDIT.md): existing frame comparisons and +/-300 km/s perturbations are sensitivity diagnostics, not physical RSD corrections or calibrated probability models.
- [Mask/watershed audit](P6_MASK_WATERSHED_AUDIT.md): coverage and positive filament classification remain prerequisites.
- [FP prospective power audit](P6_FP_PROSPECTIVE_POWER_AUDIT.md): conventional flows, selection, correlated errors and predictor uncertainty already recognized; this control makes the classification component explicit.
- [Quijote history pilot](P6_QUIJOTE_HISTORY_PILOT_STATUS.md): separate history-discrimination experiment; do not alter its frozen extraction design.

## Gate and evidence boundary

First milestone: obtain and verify v2, classifier implementation and suitable paired mocks; freeze mock design before running. Deliver reproducible manifest, paired label diagnostics, uncertainty estimates and limitations. A subsequent mock-based estimator audit requires its own protocol review. No thresholds, effect direction, redshift windows, sample selection, estimator or falsification criteria of registered P6 are changed. No observational H0 outcomes accessed, no mock executed, no new labels generated, no unblinding authorized. Neither support nor falsification of P6 follows from this literature observation. Strict P6 remains subject to its existing classification, sample and protocol gates.
