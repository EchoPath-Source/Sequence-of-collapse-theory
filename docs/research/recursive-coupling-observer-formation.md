# Recursive Coupling & Observer Formation (RCOF)

**Status:** research extension to the operational observation foundations program  
**Claim level:** exploratory operational hypothesis; not an established theory of consciousness  
**Primary parent files:** `papers/math/soc-operational-observation-model.md`, `docs/operational-observation-current-formulation.md`

---

## 1. Motivation

The current observation program already separates:

```text
interaction
-> correlation
-> distinguishable information
-> retained physical record
-> downstream-accessible record
-> integrated/recurrent processing
-> conscious access (if separately operationalized)
```

A new question follows from that hierarchy:

> **Can observer-like behavior be characterized not only by record formation, but by recursive access to the relation between a system's internal state and its environment, such that prior coupling history modifies future coupling?**

This proposal does not define consciousness as coupling and does not assume that recursive coupling produces phenomenal experience.

The aim is narrower:

> **Test whether recursive access to internal-external coupling histories defines a useful operational transition from passive record-bearing systems toward dynamically self-conditioned observers.**

---

## 2. Internal and external state

Let

```math
E_t = external/environmental state
```

and

```math
I_t = internal state of the candidate observer
```

The instantaneous relation between them is represented by

```math
C_t = F(E_t,I_t),
```

where `C_t` is a coupling descriptor, not necessarily a scalar.

Possible realizations include:

- transfer entropy,
- mutual information,
- directed information flow,
- state-transition sensitivity,
- intervention response,
- prediction error,
- cross-system Jacobians,
- channel-state descriptors.

The proposal is intentionally agnostic about the final mathematical form of `C_t`.

---

## 3. Observation as coupling that leaves a usable relational trace

Ordinary interaction alone is insufficient for the stronger operational observation definition.

A candidate observation event should satisfy:

```text
coupling
-> state-dependent internal change
-> retained information about the prior relation
-> downstream accessibility
```

Schematically,

```math
(E_t,I_t)
ightarrow
(E_{t+1},I_{t+1}),
```

with some recoverable variable

```math
R_t = G(C_t)
```

that remains causally available after the immediate interaction.

A conservative operational statement is therefore:

> **Observation is coupling that produces an accessible relational record.**

This extends, rather than replaces, the existing `Omega` / `Gamma_rec` framework.

---

## 4. Recursive coupling

The key extension begins when a retained record of prior coupling influences later coupling.

Let

```math
R_t = G(C_t,H_t),
```

where `H_t` is the accumulated history relevant to the current model.

The next internal state depends on that retained relation:

```math
I_{t+1}=U(I_t,E_t,R_t),
```

and therefore the next coupling becomes

```math
C_{t+1}=F(E_{t+1},I_{t+1}).
```

The simplest recursive loop is

```text
C_t
-> relational record R_t
-> internal-state update I_{t+1}
-> modified future coupling C_{t+1}
```

or

```math
C_t ightarrow R_t ightarrow C_{t+1}.
```

This is the core object of study.

---

## 5. Provisional observer-formation criterion

A system should not be called an observer merely because it interacts with or stores information about another system.

A stronger candidate criterion is:

> **A system exhibits operational observer formation when records of prior internal-external coupling remain accessible and causally modify the structure of subsequent coupling.**

This yields a progression:

```text
interaction
-> detection
-> retained relational record
-> recursive accessibility
-> history-conditioned future coupling
-> operational observer formation
```

This is a proposed operational distinction, not a claim about subjective experience.

---

## 6. Relation to memory

The new path suggests that memory is not only a consequence of observation.

It may also participate in the construction of subsequent observations.

If the current internal state contains traces of prior coupling,

```math
I_t = G(C_{t-1},C_{t-2},...,C_{t-n}),
```

then current coupling becomes

```math
C_t =
Fleft(
E_t,
G(C_{t-1},C_{t-2},...,C_{t-n})
ight).
```

Therefore the present observation is history conditioned:

```math
O_t = mathcal{O}(E_t,H_{<t}).
```

This does not imply that memory creates external reality.

It means the internal state produced by prior interactions participates in determining how the next interaction is encoded, predicted, interpreted, or acted upon.

---

## 7. Relationship to the existing observation functional

The current framework uses

```math
Omega_{S->O}=F(I_c,D,R,A_d)
```

and record production

```math
Gamma_{rec}=G(partial_t I_{SO},R,A_d,Xi_{irr}).
```

RCOF adds a history-sensitive term rather than replacing these quantities.

One exploratory extension is

```math
Omega^{(R)}_t
=
F(I_c,D,R,A_d,mathcal{K}_t),
```

where `mathcal{K}_t` measures the causal contribution of prior record state to present coupling.

A candidate recursion measure is

```math
mathcal{K}_t
=
Delta C_t
ig|
do(R_{t-1}=r_1)
-
Delta C_t
ig|
do(R_{t-1}=r_0),
```

or a normalized intervention-based analogue.

The essential requirement is not the exact formula, but that `mathcal{K}` distinguish mere stored history from history that actually reshapes future interaction.

---

## 8. Recursive Coupling Accessibility levels

Define the following simulation hierarchy.

### L0 — Memoryless interaction

```text
E_t -> I_t
```

The system reacts to present input only.

### L1 — Previous-state retention

The system retains a recent internal state, but the retained state need not encode the internal-external relation.

### L2 — Coupling-history retention

The system stores information about prior `C_t` values.

### L3 — Coupling-model access

The system builds or uses an internal model of its coupling history.

### L4 — Recursive causal use

The coupling model changes future sensing, prediction, control, attention, action, or channel weighting.

The research question is whether transitions across these levels produce qualitative changes that are not explained solely by larger memory capacity.

---

## 9. Candidate observables

Across L0-L4, measure at minimum:

```text
mutual information I(E:I)
directed / transfer information
predictive accuracy
prediction error
record persistence
downstream accessibility
perturbation recovery time
coherence / synchronization where applicable
entropy rate
state-space dimensionality
adaptation efficiency
hysteresis
intervention sensitivity
generalization to changed environments
```

A particularly important quantity is the marginal contribution of recursive access:

```math
Delta_{rec}
=
Performance(L4)
-
Performance(memory-matched nonrecursive control).
```

Any novelty claim requires `Delta_rec` to survive controls for model size, storage capacity, training exposure, and ordinary feedback.

---

## 10. Null and nested hypotheses

### H0 — Ordinary memory and feedback suffice

Any apparent observer-formation transition is fully explained by standard memory, control, estimation, and recurrent dynamics.

### H1 — Recursive coupling is a useful operational descriptor

A recursion-sensitive variable `mathcal{K}` compresses observer-like history dependence better than interaction / record variables alone, without implying new physics.

### H2 — Recursive accessibility creates a distinct dynamical regime

After memory capacity and controller complexity are matched, systems with explicit access to coupling history display reproducible qualitative transitions in adaptation, prediction, resilience, or causal organization.

### H3 — Recursive coupling is relevant to conscious-access models

Only after H1-H2 are established should the framework test whether recursion-sensitive quantities correlate with independent operational measures of conscious access.

H3 is not required for the value of H1-H2.

---

## 11. Minimal simulation program

### SIM-RC01 — Two coupled classical dynamical systems

Construct an environment `E` and candidate observer `I`.

Compare L0-L4 under matched noise and parameter count.

Measure information flow, prediction, perturbation recovery, and history dependence.

### SIM-RC02 — Memory-capacity matched adversary

Compare:

```text
A. larger passive memory
B. recurrent state estimator
C. explicit coupling-history model
D. recursive coupling model affecting future channel weights
```

Purpose: determine whether apparent gains come from recursion specifically or simply from additional state.

### SIM-RC03 — Perturbation / regime-shift test

Change the environment's dynamics after training.

Test whether recursive coupling access improves:

```text
recovery
re-identification of environment dynamics
adaptive channel reweighting
out-of-distribution prediction
```

### SIM-RC04 — Kuramoto observer-formation extension

Extend the existing coupled-oscillator / coherence work.

Introduce a candidate observer node or subsystem with L0-L4 access to:

```text
local phase
global order parameter R
coupling history
perturbation history
its own influence on collective dynamics
```

Test whether recursion changes synchronization recovery, anomaly detection, or causal participation.

### SIM-RC05 — Quantum / record-level analogue

Only after the classical and information-theoretic behavior is understood, ask whether an analogous recursion descriptor can be meaningfully defined over the existing detector-record simulations.

Do not introduce consciousness or SoCT-specific new physics at this stage.

---

## 12. Falsification criteria

The recursive-coupling path should be weakened or abandoned if:

1. L4 behavior is fully reproduced by memory-matched standard recurrent controllers.
2. `mathcal{K}` is reducible to an existing sufficient statistic with no compression or predictive benefit.
3. apparent phase transitions disappear after matching model capacity and feedback bandwidth.
4. results depend on arbitrary coordinate choices or state labeling.
5. the framework cannot define recursion independently of the performance variable it is supposed to predict.
6. no measurable distinction remains between stored coupling history and causal use of coupling history.

A negative result would still clarify the operational observation program by showing that ordinary record accessibility is sufficient.

---

## 13. Potential novelty boundary

The following are **not** novel by themselves:

```text
internal/external coupling
feedback
memory
recurrent processing
active inference
prediction
self-models
sensorimotor loops
dynamical systems
```

The potentially novel contribution, if supported, would be the specific operational synthesis:

> **Define observation through accessible relational record formation, then define observer formation through the causal reuse of those records to alter future internal-external coupling, with an explicit recursion measure and capacity-matched falsification program.**

Novelty must ultimately be judged against prior work in enactivism, cybernetics, active inference, dynamical systems, recurrent processing, causal emergence, predictive processing, and observer/self-model theory.

---

## 14. Consciousness claim boundary

Use:

> Recursive coupling may provide an operational variable relevant to systems that model and modify their own relation to an environment.

Do not use:

> Recursive coupling has been shown to create consciousness.

Use:

> Conscious access can later be tested as an independently operationalized extension.

Do not use:

> Any sufficiently coupled or recurrent system is conscious.

---

## 15. Integration with the current observation hierarchy

The existing hierarchy can be extended without changing Levels 0-4:

```text
Level 0 — interaction
Level 1 — correlation
Level 2 — distinguishable information
Level 3 — retained physical record
Level 4 — downstream-accessible record
Level 5a — recurrent/integrated processing
Level 5b — recursive coupling accessibility
Level 5c — history-conditioned modification of future coupling
Level 6 — conscious access, if separately operationalized
```

This preserves the current separation between operational observation and consciousness while creating a precise new target between accessible records and conscious access.

---

## 16. Immediate next work

1. Define one or more candidate recursion measures `mathcal{K}`.
2. Build SIM-RC01 with strictly capacity-matched controls.
3. Establish whether `mathcal{K}` adds predictive/compressive value beyond `Omega` and `Gamma_rec`.
4. Extend to the existing Kuramoto anomaly/coherence model.
5. Run literature crosswalk before making novelty claims.
6. If the effect survives, formalize an Observer Formation Functional.
7. Only then evaluate links to conscious-access variables or SoCT-specific memory physics.

---

## Metaphysical relationship (non-operational)

The separate [Recursive Scale Recognition and Selection](../metaphysics/recursive-scale-recognition-and-selection.md) note explores how RCOF might be interpreted alongside the M2 Nested Memory Consciousness Principle and Source/Echo/Origin. It proposes collective integration and higher-order recognition as a philosophical extension.

**This cross-reference changes none of RCOF's empirical definitions, SIM-RC controls, falsification criteria, or consciousness claim boundary.** Selection in a cognitive system and physical quantum state reduction remain distinct. A successful RCOF result would show useful recursively conditioned behavior, not demonstrate a primordial consciousness field or a cosmic inward memory sweep.

## 17. Working summary

The proposed path is:

```text
Interaction
-> Coupling
-> Distinguishable state change
-> Accessible relational record
-> Coupling-history memory
-> Recursive access
-> Modification of future coupling
-> Operational observer formation
```

The central testable proposition is:

> **Observer formation may be usefully characterized by the point at which accessible records of prior internal-external coupling become causal inputs to the generation of future coupling.**

This proposition is intended to be tested, not assumed.

## External literature crosswalk — relational computation and historical organization (2026-12-06)

**Status:** literature-grounded research hypothesis; no modification to the operational RCOF criterion, registered controls, or claim level.

External source reviewed: [Bill Giannakopoulos, *Are the Problem and the Computation Machine One and the Same? The Implication for P vs NP* (2026-12-05)](https://medium.com/@bill.giannakopoulos/are-the-problem-and-the-computation-machine-one-and-the-same-the-implication-for-p-vs-np-a1e29a8ef558). Treat the essay as a conceptual synthesis, not a proof, implementation, licensed training corpus or validation of our architecture. Its distinction between discovering relationships and subsequently using established relationships motivates a functional question for RCOF: can a retained, causally accessible organization reduce the work of subsequent coupling transformations, rather than merely record the past?

Independent antecedents:
- [Tero, Kobayashi & Nakagaki (2007), *A mathematical model for adaptive transport network in path finding by true slime mold*, J. Theor. Biol. 244:553–564](https://doi.org/10.1016/j.jtbi.2006.07.015) models feedback between flux and tube thickness in an adaptive biological transport network; it offers a bounded mechanism example, not evidence of a universal collapse law.
- [Rinaldo et al. (2014), *Evolution and selection of river networks: Statics, dynamics, and complexity*, PNAS 111:2417–2424](https://doi.org/10.1073/pnas.1322700111) studies the selection and evolution of drainage networks; previous morphology constrains later flow. Do not equate hydraulic descent, biological adaptation and quantum state reduction.
- [Cadoli, Donini, Liberatore & Schaerf (2002), *Preprocessing of Intractable Problems*, Information and Computation 176:89–120](https://doi.org/10.1006/inco.2001.3043) distinguishes offline preprocessing of a stable input component from online queries and establishes limitations for compilability of hard problems.
- [Bennett (1988), *Logical Depth and Physical Complexity*](https://www.cs.ucdavis.edu/~doty/papers/LogicalDepthAndPhysicalComplexity.pdf) formalizes a notion of computational depth: a concise description can have a costly generative history. Depth is not the same as a compression ratio, consciousness or a demonstrated computational advantage.
- [Di Ventra & Traversa (2018), *Memcomputing: Leveraging memory and physics to compute efficiently*](https://doi.org/10.1063/1.5026506) explores nonlinear memory-bearing dynamical systems for constraint computation; this is precedent for testing functional memory, not independent confirmation of SoCT.

**Candidate prediction:** on a defined repeated or structurally related task distribution, a history-conditioned representation may reduce total prospective work at matched outcome fidelity relative to a capacity-matched history-free representation and strong conventional memory controls. Distinguish retained records, causal access to records, integration, and actual improvement. Test chronological held-out tasks, changed or unrelated conditions, equal information/resource budgets, retrieval-only and shuffled/ablated-history controls. Record initialization, updates, validation and recovery costs; report negative transfer and failure, not just successful trajectories. A break-even comparison is workload-specific, not a universal integration threshold.

This is a possible operational consequence of recursively conditioned organization, not an additional observer criterion. Neither empirical amortization nor a physical analogy establishes P = NP or P ≠ NP, objective quantum collapse, subjective experience, or a common mathematical law across scales. Any added formal prediction requires separate protocol and independent validation; no change to SIM-RC01.

## External literature crosswalk — state space, coupling operator and observability (2026-12-06)

Don Gunter (WodansEye Research Series, collaborators credited in originals): [S1 — Spirals and Their Discrete Shadows](https://medium.com/@rantnrave31/s1-spirals-and-their-discrete-shadows-4f3733a2286c), [S2 — Three Spirals, One Radius](https://medium.com/@rantnrave31/three-spirals-one-radius-2e02086ad848), [S3 — The Spiral’s Spectrum](https://medium.com/@rantnrave31/s3-the-spirals-spectrum-ee9920ba4f93), [S4 — Two Becomes Three](https://medium.com/@rantnrave31/s4-two-becomes-three-143984d75018), [The Round Room](https://medium.com/@rantnrave31/the-round-room-40cd3ca960e2), [Catch · Fuse · Predict](https://medium.com/@rantnrave31/the-three-stages-catch-fuse-predict-7432fb83b715), [TDIL](https://medium.com/@rantnrave31/temporal-dendritic-inference-layer-tdil-296b94655aea). These essays supply useful mathematical distinctions and methodological candidates, not empirical support for RCOF.

**State vs law.** Identical admissible radii can generate different paths under different angular update laws. A shared geometry, recurrence or visual motif is not sufficient to establish a shared mechanism. The S2 companion reports no detected prime separation beyond an elementary mod-6-conditioned null; count the shared S1/S2 result once, not as independent studies and not as a proof of no effect. For any proposed cross-domain bridge, specify measurable state, actual coupling operator, invariant (if any), observation map and falsifier, including controls preserving state space while changing dynamics. Historical dependence must be demonstrated rather than read off a picture. S4's Peircean framing motivates hypothesis generation, deduction and empirical comparison as different activities, not a law about the number of states.

**Observation vs inferred history.** A deterministic recoding cannot add conditional information given its original record. A second separately acquired observation may improve identification, but correlated errors, time offsets and shared hidden variables can defeat this. In bounded phase measurements an exact recurrence or tolerance-window return is compatible with distinct intervening trajectories; neither a projected state nor simple winding determines a whole history. In an oscillatory fixture measure phase using calibrated samples and include aliasing, noise, amplitude loss and near-zero/pi ambiguity. Distinguish acquisition, causal memory access and future coupling modification. Test matched admissible state spaces with altered operators, duplicate/correlated observations and chronology-preserving or stripped-history controls; measure prediction error against later observations with uncertainty, not agreement of recoded views. 

**Spectral and balance-law antecedents.** S3 discusses correlation decay via Pollicott–Ruelle resonances in specified dynamical systems (see e.g. [Dyatlov & Zworski, *Dynamical zeta functions for Anosov flows via microlocal analysis*](https://arxiv.org/abs/1306.4203)); decay of an observable's correlation is not deletion of an accessible record or an observer criterion. A Selberg-zeta spectral correspondence is not a result for the Riemann zeta. Earlier [Universal Architecture of Bounded Systems](https://medium.com/@rantnrave31/the-universal-architecture-of-bounded-systems-773eb64d570d), [Prime Partition Theorem](https://medium.com/@rantnrave31/the-prime-partition-theorem-f3c387ef9583) and [Ratios Are Addresses](https://medium.com/@rantnrave31/ratios-are-addresses-2e077d6bfdc9) frame balance, boundaries and addressed rational relations; conservation alone does not establish closed partition surfaces (uniform periodic domains are a counterexample to the general necessity claim), and rational tree addressing is not proof of shared physical dynamics. Require explicit domain equations/boundary conditions and measure conservation, retention and causal influence separately. Neither nonclosure nor a favored ratio establishes robustness, integration, observer formation or a universal threshold.

These are additional literature-informed controls for future independently reviewed protocols. No change to the RCOF criterion, SIM-RC01, claim levels, physical collapse hypotheses or existing experiments; no claim of universal organization, Riemann hypothesis, P vs NP, consciousness or measured thermodynamic erasure.

## Research extension — Recursive Observational Boundary Expansion (ROBE), v0.1 (2026-12-06)

**Status:** founder-proposed exploratory hypothesis, subordinate to RCOF and existing operational observation foundations; not a new law, universal threshold, experiment registration or claim level. Recovered from the Source–returning Echo thought experiment: each emission encounters a boundary; a modified return may carry evidence of the relation between emitter, environment and boundary; its integration may alter both the next emission and which earlier records can be accessed. See [Acoustic Threshold Unfolding](../theory-notes/acoustic-threshold-unfolding.md) for the physical analogue. A fixed reflection or ordinary phase lock is not by itself memory integration.

**Distinctions:** interaction produces correlation; a distinguishable persistent and downstream-accessible trace supports operational record-bearing observation; an accurate model can be learned from inherited or simulated evidence without firsthand observation. Stronger recursive observer formation requires causal use of the acquired coupling record to modify later coupling (the existing RCOF criterion). ROBE asks an additional question: does this causal use reorganize accessibility of *previously retained* records and improve reach on novel related tasks? This is neither a requirement for minimal observation nor a sufficient condition for consciousness.

### Candidate formal scaffold

Let H_t be the retained evidence, R_t an actual new relational record, G_t a versioned model of relations, A_t(r,q) an independently measurable, context-specific accessibility for earlier record r under query/intervention q, and C_t the existing coupling descriptor. A candidate update is:

- H_(t+1) = append(H_t,R_t), retaining chronological identity.
- G_(t+1) = U(G_t,R_t,H_t).
- A_(t+1) = a(G_(t+1),H_(t+1),q); later C_(t+1) = F(E_(t+1),I_(t+1),A_(t+1)).
- For a frozen target set Q of feasible held-out relations/tasks, define B_t(Q,b,epsilon) = {q in Q : verified answer/action meets prospectively specified accuracy, calibration, evidence and cost limits epsilon under total budget b}. This is a functional accessibility boundary, not literal physical volume, geometric radius, phase or entropy.

Use paired pre/post probes with no evaluation feedback and the same eligible old archive H_old, q, resource and quality criteria. Distinguish access that became newly correct (B_after minus B_before), lost access (B_before minus B_after), and net change |B_after|-|B_before|. Report coverage and provenance fidelity separately; count unique tasks/evidence, not repeated recodings. A new cue may unlock an old record without adding independent evidence about that record conditional on the old archive plus the cue; a representation can improve computational access without increasing total information. Integration can also appropriately narrow unreliable accessibility. No monotonic expansion is assumed.

### Prospective discriminating experiment (unexecuted)

Begin with a controlled relational archive with known old-record identities, held-out bridge cues and independently scored tasks whose answers require old evidence rather than the new cue alone. Give all arms identical initial archive, new observations, capacity, permissions, and matched feasible compute/query budgets. Compare (a) passive retention, (b) strong ordinary indexed/graph retrieval, (c) fixed history-conditioned retrieval, (d) versioned relationship updates fed by actual new records. Include ordinary incremental indexing/graph-link updates as a strong dynamic control; probe new evidence alone, old evidence alone, union without relational update, own/donor/shuffled/contradictory records, irrelevant cues, equal information and withheld/ablated accessibility changes. Randomize matched histories and use chronology-preserving held-out queries. Measure old-record retrieval precision/recall, correct novel task coverage, provenance, uncertainty, new/lost accessible sets, latency and full update/rebuild cost; distinguish increased access from actual causal participation by independently intervening on the proposed new links/gates while retaining evidence. Reject extra-mechanism interpretation if ordinary lookup, incremental graph, additional information, capacity, cue leakage or generic recurrent feedback explains the effect. Preserve no-gain, false association and contraction results.

A physical analogue needs a declared waveform, boundary and energy budget; compare fixed resonance, active feedback and retained-state controls rather than equating a wave's travel with expansion of space. No inference of an extra memory field, objective collapse, physical expansion, observer consciousness or general cross-scale law. ROBE is a potential functional consequence of recursive coupling, not a change to the frozen O-1/RCOF observation criteria, SIM-RC01 or any existing preregistration.


## Research extension — Nested Experiential Integration (NEI), v0.1 (2026-12-18)

**Status:** Founder-authorized documentation of a deferred computational research hypothesis, subordinate to RCOF. Not a new observer criterion, physical law, consciousness measure, registered experiment or engineering lifecycle. Recovered during PTCP historical consolidation: juxtaposing M2, RCOF, ROBE, collective recognition and NSO exposed a previously implicit operational question. The founder emphasized that the relationship emerged from compression/consolidation of existing research, not discovery of a new underlying relationship. This discovery process illustrates the motivating idea but is not experimental evidence.

### Existing lineage and non-redundancy

- [Recursive Scale Recognition](../metaphysics/recursive-scale-recognition-and-selection.md) already proposes collective integration J_n and a putative threshold Theta_n for higher-order recognition; NEI investigates its possible computational analogue, without assuming a threshold or metaphysical ontology.
- [O-1](../../papers/math/soc-observer-emergence-first-tuning-fork.md) and RCOF define local history-conditioned observer-like organization. ROBE above asks whether new relational records reorganize access to earlier records. NEI asks whether such organization composes across explicitly defined nested boundaries.
- [Dimensional Bridge Principle](../theory-notes/dimensional-bridge-principle.md) motivates scale-relative organization; no additional spatial dimension or common microscopic mechanism follows.
- [NSO](node-source-origin-recursive-graduation-v0-1.md) owns proposed consolidation and inheritance mechanics. Vertical abstraction, temporal generations and collective composition are distinct axes. NEI does not redefine graduation, authorize promotion or require NSO implementation.

### Candidate operational question

Can locally history-conditioned systems participate in a higher-order system whose collective relational history causally modifies its own future coupling, while constituent identities and provenance remain distinguishable? Shared storage, synchronized behavior, membership, aggregation and centralized coordination alone do not establish this. A collective boundary must have a declared environment, input/output channels, update law, time scale and intervention map. Inherited records are not firsthand observations. Overlapping evidence is counted once.

For organizational level n, use a provisional vector rather than a universal scalar:

    J_n(t) = (J_local, J_cross, J_recursive)

J_local denotes constituent integration; J_cross denotes causally effective cross-constituent integration; J_recursive denotes collective-history-conditioned changes in later collective coupling. These are measurement categories, not defined observables or assumed additive quantities. Define each independently of the held-out performance used to evaluate it; specify units, normalization, time window, partition and sensitivity to alternative partitions. Local and collective integration can vary independently. A higher-order RCOF candidate must meet the existing causal reuse criterion at its declared boundary; neither a high score nor a threshold establishes consciousness. No universal monotonicity, scale invariance or threshold is assumed.

### Deferred comparative design

Use a synthetic multi-agent environment with complementary observations, known record identities, independently scored collective tasks and prospective regime shifts. Compare independent adaptive agents, shared-memory agents, conventional distributed feedback, explicit hierarchical coupling-history integration and a capacity-matched centralized recurrent controller. Include strong ordinary hierarchical recurrent/graph controllers, retrieval-only and ensemble/routing controls; compare flat and nested layouts under matched eligible information, memory, parameter, communication, compute, training and task budgets. Count full coordination and update costs. Where exact matching is infeasible report tradeoffs rather than claiming superiority.

Hold constituent records and local controllers fixed while intervening on collective history access or cross-level coupling; use matched sham interventions preserving bandwidth, topology where feasible, timing and ordinary control capacity. Compare own/donor/shuffled/stale histories, duplicated evidence, contradictory messages, delayed access and partition changes. Separate loss of communication from loss of history-conditioned integration. Measure local and collective prediction, adaptation, calibration, perturbation recovery, causal influence, provenance fidelity, ROBE-style held-out accessibility and total cost. Test whether the collective descriptor predicts behavior beyond ordinary state estimation and coordination, not merely whether communication helps.

Null: ordinary distributed/hierarchical memory and feedback explain all effects. Retain descriptive utility only if a compact independently defined descriptor improves prediction or explanation; claim a distinct regime only if robust qualitative differences survive strong matched controls. Reject or narrow the proposal if gains vanish under controls, follow extra information/capacity, depend on arbitrary boundaries, double-count evidence, or sacrifice local fidelity without justified collective benefit. Preserve negative transfer and contraction. Threshold testing, if warranted, requires separate prospective specification and finite-size/partition robustness checks.

### Authority and claim boundary

Documentation only. No change to O-1, SIM-RC01, CNN-O1, NSO, SOC-HISTORY-01, preregistration, empirical predictions or existing research priorities. No experiment executed, no scientific novelty established against distributed control, hierarchical learning, collective intelligence or multiscale causal-emergence literature. Earliest eligible next step is owner review and literature/metric specification after existing prerequisites, with separate authorization for any new protocol. No inference of subjective experience, physical collapse, extra memory fields, cosmological observerhood or universal scale laws.
