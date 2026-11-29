# G1 spatial coherence: synthetic geometry and memory-response audit

PR47 merged 6694fb4809779126faedceba4f63115f6e4409dd. Independent of the planned Quijote pilot (PR44 implemented/merged; actual data acquisition and real-history execution pending). No astronomical observations, simulations of structure formation, or distance outcomes accessed. This is the first bounded G1 descriptor test, not a physical validation.

## Method

64^3 periodic lattice, unit cell spacing, 10,486 occupied voxels (4.00009%). Construct binary torus, spherical shell, compact sphere and capped filament by ranking analytic distance scores, same occupied count. Stable deterministic index tie break at construction boundary; no shape optimization. Permute torus voxels without replacement to produce matched-histogram random control. Independent seed 20261129 and 20261130; deterministic geometric shapes unchanged, both random controls regenerated. Centered normalized periodic autocorrelation via inverse FFT of squared Fourier modulus; spherical displacement shells centered at 2,8,16 cells, width one cell. Topology evaluated at fixed occupied fraction (highest ranked cells), not a physical density threshold. Components use 26-neighbor closed-cube connectivity with periodic seams; Euler characteristic V-E+F-C on cubical complex on 3-torus. Euler is alternating sum, not individual Betti numbers or persistent homology. Gaussian spectral smoothing sigma=1,2 cells. Grid and rank-cut sensitivity beyond this scan remains open.

Phase control: take full torus Fourier amplitudes with random phases from FFT of real Gaussian noise, preserve DC and Hermitian symmetry. Identical mean, variance and entire two-point function, but NOT identical histogram, nonnegative density or a physical cosmological field. This is a diagnostic surrogate only; cannot infer cosmological rarity or isolate phase-only topology differences independently of changed one-point distribution. Future joint histogram/power surrogate should quantify matching tolerance.

## Executed geometry results (seed 20261129)

All binary inputs have mean .040001 and std .195961; phase control shares both. Raw results:

| Field | corr(2) | corr(8) | corr(16) | Components | Euler |
|---|---:|---:|---:|---:|---:|
| Ring | .803479 | .336792 | .044716 | 1 | 0 |
| Shell | .666100 | .185470 | .072120 | 1 | 2 |
| Blob | .871497 | .551715 | .185857 | 1 | 1 |
| Filament | .846903 | .468242 | .090273 | 1 | 1 |
| Shuffled | .000103 | -.000085 | -.000020 | 5770 | 5740 |
| Phase surrogate | .803479 | .336792 | .044716 | 188 | 50 |

Max absolute correlation-array difference ring vs phase surrogate 3.33e-16 in both seeds; equality preserved under same isotropic smoothing. At sigma=1 phase components/Euler 32/29, sigma=2 11/11; ring remains 1/0, shell 1/2, blob and filament 1/1 at both scales. Shuffled components/Euler 1022/1015 and 131/131. Seed 20261130 raw shuffled 5829/5803; phase 194/56, sigma=1 16/11, sigma=2 10/8. Ring does not maximize correlation; blob and filament share Euler and component count. Neither statistic uniquely identifies a ring. Fixed-fraction threshold selects voxels even for weak fluctuations, so always report variance too. No persistent homology, curvature or filament skeleton computed.

## Existing scalar memory evolution

Use exact Fourier solution of dM/dt=alpha C-beta M+D laplacian M for piecewise constant source, alpha=1, beta=.2, D=0,.5,2 in uncalibrated toy units. M initially zero. Ring and shuffled sources each active for 4 time units, then identical spatially uniform source equal to their mean for 2 units. Spatial integral of source matches at all times. Mean memory obeys d(mean M)/dt=alpha mean C-beta mean M independently of D under periodic boundaries. At D=0, both M fields have identical one-point distribution; at nonzero D variance differs due to spectral smoothing.

| D | Mean M (both) | Ring std | Shuffle std | Ring corr8 | Shuffle corr8 | Ring components/Euler | Shuffle components/Euler |
|---:|---:|---:|---:|---:|---:|---|---|
| 0 | .13976436 | .361672 | .361672 | .336792 | -.000085 | 1/0 | 5770/5740 |
| .5 | .13976436 | .286673 | .021287 | .472555 | .014314 | 1/0 | 176/175 |
| 2 | .13976436 | .211098 | .007557 | .623813 | .315993 | 1/0 | 21/21 |

Second seed gives same means and ring metrics; shuffled std .020679 and .007018 at D=.5,2. Normalized coherence may rise as amplitude falls, not necessarily enhanced physical memory. Diffusion preferentially damps high-k power. No feedback; source geometry prescribed, no new rings generated or favored. Further reverse ring/shuffle order in two 2-unit blocks then common 2-unit probe with D=.5. Pointwise time-integrated source identical, mean M difference zero, field RMS difference .06838476 (second seed .06832672). This is spatial-temporal ordering in a standard linear response, not a unique new-physics prediction.

## Validation and decision

Local commands: python -m unittest -v test_collapse_coherence ; python collapse_coherence.py ; python -c "from collapse_coherence import run; run(64,20261130)". Six tests passed (matched fields, periodic seam and full torus Euler, known geometries, exact spectrum/correlation matching, analytic evolution and semigroup, translation invariance). Both runs completed on the exact new files. CI not verified. No physical units chosen, no cosmology or gravitational coupling, no real-data geometry, no full persistent homology. G1 initial descriptor smoke passed; next G1 gate: multi-resolution and threshold-filtration robustness, joint histogram/spectrum surrogate, higher-order topology descriptors and matched present density/tidal/assembly controls on genuine spatial histories when available. No need to launch Quijote or obtain new data for these synthetic tests. No modification to original P6 or prediction tracker. Do not promote to a claim that memory produces rings.
