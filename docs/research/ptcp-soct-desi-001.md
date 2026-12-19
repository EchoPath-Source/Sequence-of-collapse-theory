# SOCT-PTCP-DESI-001 — DESI/Pantheon+ observational infrastructure

Revision 0.1 | 2026-12-18 ET | Workstream: soct-research | Historical intake, pending owner review.
Authority: [canonical checkpoint](../continuity/soct-research.md), established in [PR #61](https://github.com/EchoPath-Source/Sequence-of-collapse-theory/pull/61); [Deck PTCP v0.3](https://github.com/EchoPath-Source/EchoLabs-Command-Deck/blob/main/docs/THREAD_CONTINUITY_PROTOCOL.md).
Recovery base: main 7d511d5f35c42b9179f6c419f14d4d38c9e1c1ba; checkpoint blob f3ed2c41b4c13237eaf63cdd147365bc53c81c96. This is not a competing checkpoint, new experiment, independent reproduction or scientific acceptance.

## Scope and source map

Historical DESI query planning, schema and reproducibility staging, bounded smoke attempt, and interface to Pantheon+. Successor work is cited for reconciliation, not claimed as this thread's production. Historical conversation is partially recovered; repository records were inspected in the recovery sessions, not independently executed. Original attached preregistration PDFs and full historical transcripts were not revalidated; retain their authority. No raw transcripts included.

- [Query plan](../../papers/p5-hubble-tension-memory-gradient/DESI_ENVIRONMENT_QUERY_PLAN.md), [data contract](../../data/desi/README.md) (inspected blob bce018acae6355756649aae4b355a3b561e3a74a), [notebook plan](../../notebooks/desi/DESI_ENVIRONMENT_NOTEBOOK_PLAN.md).
- [Schema verification](../../data/desi/DESI_DR1_SCHEMA_VERIFICATION.md), [column semantics](../../data/desi/DESI_DR1_COLUMN_SEMANTICS.md) (blob 42d9c5ddc9465d2c4e173132eebe0d4b0663a048), [SQL](../../data/desi/DESI_DR1_SMOKE_QUERY_v0_1.sql), [execution record](../../data/desi/DESI_DR1_SMOKE_EXECUTION_STATUS.md) (inspected blob bb2dd40fb5fbde2707b3184ebb940d7b9a3360c7).
- [Pantheon status](../../data/PANTHEON_IMPORT_STATUS.md) (inspected blob 636a2b8363e4fbe53dc78d83c8d758152581475e), [locked test scaffold](../../experiments/cosmology/pantheon-environment-h0-test.md), [historical blocked run](../../observations/pantheon-environment-h0/results/pantheon_environment_h0_run_summary.md).
- Successors: [coordinate contract](../../data/desi/DESI_DR1_COORDINATE_NEIGHBORHOOD_CONTRACT.md), [estimator workspace](../../notebooks/desi/README.md), [DESIVAST report](../../data/desi/DESIVAST_GEOMETRY_SMOKE_REPORT.md), [RSD control](../../data/desi/P6_PROBABILISTIC_ENVIRONMENT_RSD_CONTROL.md), [CTI](cross-track-memory-field-identifiability.md), [EG-001](ptcp-soct-eg-001.md).
- External documentation cited by domain records: [NOIRLab DESI](https://datalab.noirlab.edu/data/desi), [DESIVAST DR1](https://data.desi.lbl.gov/doc/releases/dr1/vac/desivast/). No new external query in this intake.

## Development and rationale

1. Proposed using DESI galaxy density/environment as an observational scaffold for the inherited P6 prediction (P5 publication track), H0_void > H0_filament. Galaxy density is observable; collapse-history density is a proposed construct, not measured by DESI. The link requires an independent physical observable map.
2. Developed starter queries and staged release-pinned provenance, raw/derived separation, SHA-256 policy, output schema and ordered gates. Required targetid, coordinates, redshift, HEALPix, shell, density, percentile, environment bin, method/version, release and quality flags. Reserved output paths are not evidence of existence.
3. Initial target_ra/target_dec assumption was corrected to documented mean_fiber_ra/mean_fiber_dec for zpix smoke v0.1. Preserve original semantics and provenance when normalizing names. Documented zcat_primary=true, objtype=TGT, zwarn=0, spectype=GALAXY, survey=main, program<>other; optional stellar_mass_emline and emfit require schema, reliability, array and join-cardinality checks. HEALPix is partitioning, not topology. Documented July 2026 desiname formatting patch as provenance issue, not a measured effect.
4. Staged 25-row query, RA 55.5–56.5, Dec -9.5–-8.5, z 0.01–0.5. Bounded query tests plumbing, not density or cosmology. On 2026-08-13 the recorded curl error 6 (could not resolve datalab.noirlab.edu) occurred before service contact. No rows, server schema response, null checks or scientific result. Do not call this empty data or falsification.
5. Chose outcome-blind environment construction before crossmatch, then row-order and covariance validation before inference. No threshold optimization against H0. Optional VACs are not prerequisites to basic smoke retrieval.

## Claim and evidence ledger

| ID | Classification | State and evidence |
|---|---|---|
| D01 | Metaphysical proposition | Proposed interpretive collapse-history ontology; no proof or new metaphysical derivation here. |
| D02 | Physical hypothesis | Proposed environment-dependent expansion and possible density/history proxy; unresolved, not tested by original thread. |
| D03 | Engineering implementation | Query, staging and schema contracts present and inspected; smoke execution reported failed before service contact. |
| D04 | Conditional mathematical result | Conventional geometry, density and covariance equations below; successor documentation inspected, no novel physical derivation. |
| D05 | Simulation evidence | No original thread simulation; successor synthetic estimator and geometry tests reported, not rerun. |
| D06 | Empirical evidence | No original DESI rows or H0 measurement. Successor real-catalog geometry diagnostic reported executed, not independently reproduced; feasibility only. |

## Conditional mathematics and assumptions (successor context)

Flat LCDM fiducial comoving distance chi(z)=(c/H0) integral_0^z dz'/sqrt(Omega_m(1+z')^3+Omega_Lambda); Cartesian coordinates chi*(cos(dec)cos(ra), cos(dec)sin(ra), sin(dec)). Angles radians, z_cart distinct from redshift. Coordinate contract uses H0=67.4, Omega_m=.315, comoving Mpc, radiation neglected over stated interval. Geometry is a convention, not a fitted H0 or physical validation.

kNN density rho_k=k/[(4/3) pi r_k^3], same redshift shell; exploratory k=5, shell width .02, minimum shell size 20, midrank percentiles. Candidate 10/30/70/90 percentile bins are not topological void/sheet/filament/cluster measurements. Sensitivity grid and footprint/random controls belong to the domain contract. At fixed Omega_m a uniform H0 rescaling rescales distances inversely and density cubically, preserving ideal neighbor ordering and percentile ranks; not an empirical result.

Inherited directional statistic Delta_H0=H0_void-H0_filament. Locked scaffold uses mu_model=5 log10(D_L/10 pc), fixed flat LCDM Omega_m=.315, subset covariance chi-square r^T C^-1 r. Joint contrast uncertainty must account for cross-group covariance where applicable; this is a methodological concern, not a protocol amendment. Calibration, peculiar velocities, selection and conventional flow alternatives remain necessary. No derivation of the predicted sign from microscopic PNT was established here.

## Successor results and contradictions

- Original status documents say estimator not implemented; successor workspace documents deterministic converter and synthetic kNN prototype, not live DESI validation. Do not restart implementation or silently promote prototype.
- Original Pantheon run was blocked on missing SN table; full covariance candidate had 1701^2 entries after dimension header, two excerpts only 99 entries each. Repository tree subsequently contains candidate SN table and environment-label artifacts. Presence is not verified canonical staging or row alignment. Existing historical SDSS labels are not DESI kNN labels.
- DESIVAST report records 3,765 maximals, 101,863 holes, 1,489 EDGE=0 maximals; seven synthetic geometry tests passed as reported. Catalog geometry uses Mpc/h, HP=1 unit convention, not a physical H0. Union of holes qualified by hemisphere and void ID; edge and ambiguous hits excluded, unmatched not filament.
- Outcome-blind diagnostic: 715 Pantheon rows in exploratory zHD [.01,.15] window; candidate interior matches 1 (zHEL), 3 (zCMB), 3 (zHD). All 1701 host coordinate pairs failed validity (sentinels); SN positions diagnostic only. No distance moduli read or H0 fit in that report. Insufficient overlap for credible 1–3 km/s/Mpc target; feasibility constraint, not physical falsification. Do not choose redshift frame to increase overlap.
- Repository tree contains later P6 coverage, density, Cosmicflows, power, history and synthetic identifiability audits; their full results were not audited here. Owner must reconcile latest authoritative state before any execution. P6 prediction is environment expansion; P5 paper is Hubble tension; P6 paper is black holes. OSF map has historical numbering; do not relabel registered records.

## Experiential inheritance (advisory; pending review)

| Lesson | Evidence and scope |
|---|---|
| L01 Separate documented, implemented, executed, reproduced and accepted | D03, smoke record and successor workspace; DNS failure is operational only. |
| L02 Preserve semantic provenance | Column contract; fiber positions are not target positions, IDs do not guarantee VAC cardinality. |
| L03 Missing observations are not physical emptiness | Coordinate contract and DESIVAST report; require footprint/random coverage, distinguish unmatched and ambiguous. |
| L04 Density rank is not topology | Estimator workspace; validate against independent topology, do not promote proxy labels. |
| L05 Freeze method without outcome access | Locked scaffold and DESIVAST report; frame, thresholds, sample and cuts cannot be chosen to maximize sign or matches. |
| L06 Feasibility before inference | DESIVAST sparse overlap; prospective power and conventional nulls precede fit. |
| L07 Preserve correction lineage | Historical status vs successor artifacts; reconcile without deleting failure records. |
| L08 Cross-domain coherence is not identifiability | CTI and EG-001; transferable quantitative constraints and conventional alternatives needed. |

## Historical commit provenance

Reported historical commit prefixes from recovered conversation (not individually replayed): 9fc726ff query plan; 5635e58d Pantheon status; e5ac64fb papers index; cf60d169 taxonomy; 8d9b40dc README; 778f478d data contract; 61223e22 notebook plan; 6a6eea0c cross-links; fbfd1e3c staging; 7272c991 schema; 790d3c9e SQL; e5a501e3 schema refinement; 5245caf1 data contract; ff2e2389 semantics; 6b61778f indexing; c7f6dea9 notebook integration; f39aa5ae Pantheon semantics; 28bf8b23 failure record; eeeac6b3 execution status; c30e2d0b blocker integration. These are reported provenance, not new commits or verified replay. Principal artifacts inspected as linked above.

## Open questions and next eligible action

Physical identifiability of history vs present density; observable map from memory dynamics to expansion; topology stability; RSD and peculiar velocity controls; footprint/completeness; unique-object overlap and power; calibration and joint covariance; conventional outflow and selection nulls; transferable cross-scale constraints. SPARC tests galaxy-scale residuals independently; SOC-MZI tests observer-state channel independently. Neither substitutes for cosmological evidence. Engineering persistence analogues are not physical validation; no new engineering handoff.

Earliest eligible action: continuity owner review and index this note, reconcile later P6 audits and authoritative gates before any separately authorized research. Original smoke query remains a bounded network-enabled plumbing test if still needed, not an instruction to repeat or bypass newer work.

## Protected boundaries

No registered hypothesis, threshold, sample, estimator, falsification criterion, OSF record or central checkpoint changed. Preserve H0/H1/H2/H3 distinctions and conventional nulls. Positive sign alone is not proof; weak or underpowered result inconclusive; adequately powered null constrains the tested branch; robust opposite sign is tension subject to registered criteria. Infrastructure failure is not falsification. No evidence here that SoCT/PNT is correct, gravity/dark matter is memory, voids lack dark matter, or Hubble tension is solved. Product-claim status: no scientific product claim authorized. No new experiments, unblinding, spending or training ingestion.
