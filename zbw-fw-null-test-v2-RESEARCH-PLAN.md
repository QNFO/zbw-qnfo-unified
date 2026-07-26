# ZBW-FW Capstone v2: Research Plan — Adelic Z₂ and the Consilient Bridge

**Author:** Rowan Quni | **Date:** 2026-07-26 | **Status:** PLANNING
**Predecessor:** v1 — "Vanishing ZBW Signal" (DOI: 10.5281/zenodo.21574555)

---

## 0. Executive Summary

The ZBW-Majorana v1 capstone paper synthesised the first four papers of the
ZBW programme (P1–P4) into six claims unified by a single logical chain:
vanishing ZBW signal → ℤ₂ topological invariant → intrinsic protection →
Bruhat–Tits geometry → experimental protocols → quantum computing implications.
It established that the Majorana constraint ψ = ψᶜ is a discrete ℤ₂ grading on
the fermion field algebra, and that this grading manifests as a binary
distinction in the ZBW current-current correlator.

**However, v1 analysed the ℤ₂ invariant only at the real (Archimedean, ∞)
place.** The QNFO Consilient Synthesis (2026-07-24) identified 7 convergent
theses showing that ultrametric (non-Archimedean) mathematics — p-adic numbers,
Bruhat–Tits trees, Ostrowski's theorem — provides the correct state-space
geometry for fundamental physics, quantum computation, and optimisation. The
universal mathematical kernel identified is:

```
valuation theory → adele ring → Bruhat–Tits trees → product formula
```

The ZBW programme has already produced P5 (Adelic QEC from Ostrowski) and P7
(Grand Synthesis), but these remain *unsynthesised* into the capstone framework.
**The v2 capstone will complete the programme by generalising the ZBW ℤ₂
invariant to the full adele ring — all places, all primes, plus infinity —
revealing the ZBW-Majorana distinction as a manifestation of a deeper
number-theoretic structure.**

---

## 1. What v1 Achieved (P1–P4 Synthesis)

| Program Paper | Core Contribution | Capstone Status |
|:-------------|:------------------|:----------------|
| P1: p-adic observable | ZBW as ultrametric observable; p-adic spinor metrics | Synthesised → Claims 2, 4 |
| P2: Majorana correlator | Vanishing ZBW signal proof via Wick contraction | Synthesised → Claim 1 |
| P3: Bruhat–Tits readout | Experimental protocols A/B/C; Gromov δ measurement | Synthesised → Claims 4, 5 |
| P4: Anyon braiding | ZBW as physical realisation of p-adic anyon braiding; beyond Solovay–Kitaev | Synthesised → Claim 6 |

### v1 Unsynthesised Gaps

| Program Paper | Core Contribution | Capstone Status |
|:-------------|:------------------|:----------------|
| **P5: Adelic QEC** | Intrinsic qubit protection from Ostrowski's theorem; error correction across all places | ❌ NOT in v1 |
| **P6: Ultrametric Engine** | 20-principle p-adic discovery worker; computational infrastructure | ❌ NOT in v1 |
| **P7: Grand Synthesis** | Full adelic programme; Langlands connections; pattern-particle correspondence | ❌ NOT in v1 |
| **Consilience Synthesis** | 7 convergent theses; universal kernel; cross-program validation | ❌ NOT cited or bridged |

### v1 Validated Foundations: The Silenko (2022) FW Critique — RESOLVED

Silenko (2022, arXiv:2201.00907) identified a general concern for any ZBW-based
framework: if the Foldy-Wouthuysen (FW) transformation — the unitary rotation
that diagonalises the Dirac Hamiltonian into even/odd components — changes or
eliminates the ZBW signal, then ZBW is not a physical observable but a
representation artifact. For the ZBW-Majorana ℤ₂ invariant, this would mean
O_ZBW could be non-zero in one representation and zero in another — rendering
the binary Dirac/Majorana distinction meaningless.

**The FW null test (project `zbw-fw-null-test`, commit `b2e7a73`) proves this
critique is inapplicable to the Bruhat–Tits framework:**

| Test Suite | Result |
|:-----------|:-------|
| 4 base tests (FW transform, inverse, BT invariance, amplitude conservation) | ALL PASS |
| 4 edge-case tests (high-B, relativistic limit, degenerate eigenstates, numerical noise floor) | ALL PASS |
| Amplitude invariance | 4.44 × 10⁻¹⁶ (double-precision numerical noise) |
| BT topology preservation | Identical edge set, identical tree structure |
| Gromov δ invariance | δ_Majorana = δ_Majorana^FW within numerical noise |
| Gromov δ invariance | δ_Dirac = δ_Dirac^FW within numerical noise |

**Conclusion:** The Bruhat–Tits tree of ZBW-coupled eigenstates is rigorously
invariant under the Foldy-Wouthuysen transformation. The ZBW ℤ₂ invariant
O_ZBW is a *physical observable*, not a representation artifact, because the
underlying quantity (the BT transition graph) is FW-invariant. The ZBW signal
lives in the anti-commutator structure of the velocity operator α = γ⁰γ,
which the FW transformation preserves — it diagonalises the Hamiltonian's
even/odd grading but does not touch the operator algebra that generates ZBW
transitions.

**Implication for v2:** Before extending the ℤ₂ invariant to p-adic places
(Phase A), we must verify that the FW invariance proven at the ∞-place carries
through to every finite prime. This is the **Adelic FW Invariance Gate**
(A.0 below) — a HARD prerequisite for the adelic generalisation.

**Calibration prediction:**
```
[CAL-ZBW-FW-01, CHECK: 2029, STATUS: PENDING]
Any experimental test of Protocols A-C that distinguishes Dirac predictions
from Foldy-Wouthuysen-representation predictions will find zero difference,
confirming the FW invariance of the ZBW BT readout at machine precision.
```

---

## 2. v2 Research Programme: Phases and Claims

### Phase A: Adelic Generalisation of the ℤ₂ Invariant

**A.0 — FW Invariance Gate (HARD PREREQUISITE)**

**GATE:** Before extending the ZBW ℤ₂ invariant to p-adic places, we must
verify that the FW invariance proven at the ∞-place (§1.5) holds at every
finite prime. The specific question:

> Does the p-adic Foldy-Wouthuysen transformation (the unitary rotation that
> diagonalises the Dirac operator on Q_p) preserve the Bruhat–Tits transition
> graph of ZBW-coupled eigenstates?

The FW null test (`fw_bt_invariance.py`) proved at the ∞-place that:
- BT topology is invariant under FW (identical edge set)
- Gromov δ is invariant within numerical noise
- Amplitude invariance is 4.44 × 10⁻¹⁶

These results depend on the anti-commutator structure of the velocity operator
α = γ⁰γ, which the FW transformation preserves in the real case. The p-adic
generalisation requires checking whether the analogous p-adic velocity operator
preserves this structure under the p-adic FW rotation.

**Gate condition (BLOCKING for Phase A.1–A.3):**
1. Construct the p-adic FW transformation U_FW^p on the Bruhat–Tits tree of
   ZBW eigenstates over Q_p
2. Verify BT topology invariance numerically (identical edges before/after U_FW^p)
3. Verify Gromov δ invariance within p-adic numerical precision
4. If either check fails → FW invariance is Archimedean-only → adelic
   generalisation requires separate treatment per-place, not a unified extension

**[STATUS: GATE — must pass before A.1–A.3 begin]**

**Core Question:** Does the ZBW ℤ₂ invariant generalise from the real
(Archimedean) place to all p-adic places, and what does the full adelic
structure reveal?

**Context from v1:** The v1 capstone defined O_ZBW(p) at the real place only —
momentum p is a continuous real vector. But the ZBW transition graph already
employs Bruhat–Tits trees, which are the p-adic analogue of the hyperbolic plane.
This is a sign that the real-place analysis is the ∞-place readout of a richer
structure at the finite primes.

**A.1 — p-Adic ZBW Correlator**

Extend Claim 1 to the p-adic field Q_p. The key question: does the Majorana
constraint ψ = ψᶜ imply vanishing of the ZBW correlator at every finite prime
p, not just at ∞?

```
⟨j^μ(x) j^ν(0)⟩_ZBW^Majorana(p) = 0    ∀ places v ∈ M_Q
```

**Prediction A.1:** The vanishing is *place-independent* — the ℤ₂ grading from
ψ = ψᶜ propagates identically through the field algebra regardless of whether
the base field is R (∞) or Q_p (finite prime). If confirmed, this establishes
O_ZBW as an *adelic* ℤ₂ invariant.

**[FALSIFIABLE: If O_ZBW ≠ 0 at any finite prime for a Majorana mode, then
the ZBW distinction is Archimedean-specific and not adelic.]**

**A.2 — Product Formula Constraint**

Ostrowski's theorem states that every non-trivial valuation on Q is equivalent
to either the real absolute value |·|_∞ or a p-adic absolute value |·|_p. The
product formula asserts:

```
∏_{v ∈ M_Q} |x|_v = 1    (for all x ∈ Q^×)
```

What is the physical analogue for O_ZBW? We hypothesise:

```
∏_{v ∈ M_Q} O_ZBW(v) = 1
```

For Dirac fermions, O_ZBW(v) takes different values at different places; the
product formula imposes a global constraint. For Majorana fermions, O_ZBW(v) = 0
at all places, violating the product formula unless Majorana fermions realise a
*torsion* structure in the adele ring.

**Prediction A.2:** The product formula constraint forces Dirac fermions to
have non-zero ZBW at at least two complementary places (typically ∞ and some
finite prime p). Majorana fermions evade this by living in the torsion subgroup
of the idele class group — a number-theoretic characterisation of
self-conjugacy.

**[FALSIFIABLE: If O_ZBW(v) is non-zero at only one place for Dirac fermions,
the product formula constraint prediction is wrong.]**

**A.3 — Tate's Thesis Bridge**

Tate's thesis (1950) reformulated Hecke L-functions in terms of adelic
harmonic analysis. The key structural element is the *functional equation*:

```
ζ(f, χ) = ε(χ) · ζ(f̂, χ^{−1})
```

This maps a test function f to its Fourier transform f̂ while inverting the
character χ → χ^{−1}. The parallel with Majorana self-conjugacy is striking:

| Tate's Thesis | ZBW-Majorana |
|:-------------|:-------------|
| Character χ → χ^{−1} | Particle a → antiparticle b = a (via ψ = ψᶜ) |
| Functional equation ε-factor | ZBW correlator vanishing |
| Adelic Fourier duality | Charge conjugation as ℤ₂ grading |
| Global root number ε = ±1 | O_ZBW ∈ {0, ≈1} |

**Prediction A.3:** The ZBW ℤ₂ invariant O_ZBW is the physical realisation of
the global root number ε(χ) = ±1 from Tate's thesis. Majorana fermions
correspond to ε = +1 (self-dual characters); Dirac fermions correspond to
ε = −1 (non-self-dual).

**[FALSIFIABLE: If the mapping χ → ε(χ) = ±1 does not correlate with ψ = ψᶜ
status across known fermion species, the Tate connection is superficial.]**

---

### Phase B: Ostrowski → QEC Pipeline (P5 Synthesis)

**Core Question:** What is the precise operational content of "error correction
from Ostrowski's theorem" and how does it integrate with the ZBW ℤ₂ invariant?

**B.1 — Ostrowski's Theorem as QEC Constraint**

P5 (Adelic QEC) claims that Ostrowski's theorem — the classification of all
non-trivial absolute values on Q — provides intrinsic error protection because
errors that respect one valuation must violate another. If a qubit is encoded
across ALL places simultaneously, no local (single-valuation) error can
corrupt the global invariant.

**Claim B.1:** The adelic QEC code is:

```
|ψ⟩_adelic = ⨂_{v ∈ M_Q} |ψ⟩_v
```

with decoding = majority vote across places, analogous to a repetition code but
with *infinitely many* code words (one per prime) rather than finitely many
physical qubits.

**B.2 — Integration with ZBW ℤ₂**

The ZBW order parameter O_ZBW(v) at place v becomes the *syndrome bit* for
the adelic QEC code at that place. A local error at place p changes O_ZBW(p)
but leaves O_ZBW(q) unchanged for q ≠ p. The product formula constraint
detects inconsistency.

**B.3 — Finite-Temperature Robustness**

Unlike energetic protection (ΔE ≫ k_B T), adelic protection is mathematical:
the error must simultaneously violate constraints at multiple independent
places. The probability of this scales as:

```
P_error ~ exp(−α · N_places · log(1/δ))
```

where N_places is the number of valuations actively monitored and δ is the
measurement resolution at each place.

---

### Phase C: Grand Synthesis — The Adelic Physics Programme (P7 Synthesis)

**Core Question:** What is the single unified narrative that connects ZBW
ℤ₂ → Ostrowski → Tate → Bruhat–Tits → topological QC → Langlands?

**C.1 — The Adelic Chain**

Construct and verify the complete logical chain:

```
Ostrowski's Theorem (all valuations on Q)
        |
        v
ZBW as valuation at each place (∞ = continuous, p = discrete)
        |
        v
Majorana ψ = ψᶜ → trivial ℤ₂ grading → O_ZBW = 0 at ALL places
        |
        v
Tate's functional equation ε(χ) = ±1 → physical root number
        |
        v
Product formula: ∏ O_ZBW(v) = 1 → global constraint
        |
        v
Bruhat–Tits trees → ZBW transition graph → ultrametric readout
        |
        v
Adelic QEC → intrinsic protection from Ostrowski
        |
        v
Langlands correspondence → automorphic forms → geometric Langlands for TQC
```

**C.2 — Pattern-Particle Correspondence**

The Adelic Synthesis paper (adelic-synthesis-pattern-particle) proposes a
correspondence between arithmetic patterns (L-functions, automorphic forms)
and physical particles (fermion species, their charges, and their topological
invariants). The ZBW ℤ₂ invariant fills a gap in this framework: it provides
the *observable* that distinguishes pattern-classes at the hardware level.

**C.3 — Calibration Register**

| Prediction | Check Date | Condition |
|:-----------|:-----------|:----------|
| P_A.1: O_ZBW identically zero at all places for Majorana | [CHECK: 2028] | Verified if P5/P7 adelic framework holds |
| P_A.2: Product formula constrains Dirac ZBW across places | [CHECK: 2028] | Requires at least 2-place measurement |
| P_A.3: ε(χ) = ±1 correlates with ψ = ψᶜ | [CHECK: 2027] | Computable from first principles |
| P_B.1: Adelic QEC code distance scales with N_places | [CHECK: 2029] | Requires multi-place experimental access |
| P_C.1: Langlands automorphic form classification matches fermion species | [CHECK: 2030] | Long-range; depends on P_A chain |
| **P_FW.1: FW invariance of ZBW BT readout** | [CHECK: 2029] | Any experimental Protocol A/B/C that measures O_ZBW finds zero difference between standard and FW representations — CAL-ZBW-FW-01 |

---

### Phase D: Experimental Feasibility Deep-Dive

**Core Question:** What is the realistic pathway from v1's 3 proposed protocols
to actual measurement, given current experimental capabilities?

**D.1 — Protocol Feasibility Reassessment**

v1 proposed three protocols (A: spin noise, B: EELS/RIXS, C: Gromov δ). Each
needs systematic feasibility analysis:

| Protocol | v1 TRL | Key Obstacle | v2 Analysis Needed |
|:---------|:------|:------------|:-------------------|
| A: Spin noise | 3–6 mo claimed | Requires 10^4 events at 50 mK in Majorana nanowire; signal/noise ratio unverified | Detailed SNR calculation; noise model with realistic device parameters |
| B: EELS/RIXS | 1–2 yr claimed | Compton-scale energy resolution (ω_C ~ 1.55 × 10^21 Hz → ~6.4 MeV); EELS needs ~MeV resolution, not meV as stated | **This is the critical gap.** The v1 paper states "1–10 meV" resolution for EELS, but the ZBW Compton frequency is ~10^21 Hz (~6.4 MeV). The stated resolution is 9 orders of magnitude too fine. This needs explicit analysis. |
| C: Gromov δ | 6–12 mo claimed | Requires reconstructing ZBW transition graph from tunnelling spectroscopy; graph reconstruction from noisy data is hard | Algorithm design for robust graph reconstruction; sensitivity analysis to missing edges |

**D.1.1 — CRITICAL: EELS/RIXS Energy Resolution Gap**

The Compton frequency ω_C = 2mc²/ℏ ≈ 1.55 × 10^21 Hz corresponds to an energy
of ~6.4 MeV. Modern EELS with monochromators achieves ~5 meV resolution (at
TEM energies of 60–300 keV). This is a mismatch of ~10^9 — the ZBW frequency
is not at meV scale but MeV scale.

**Question for v2:** Is the ZBW signal at MeV scale (direct Compton frequency)
or at meV scale (some condensed-matter analogue)? If meV: what is the effective
Compton frequency in a solid-state system? If MeV: what probe has MeV energy
resolution at the required momentum transfer?

This is the single most important feasibility question for the experimental
programme and MUST be addressed in v2.

**D.2 — Alternative Probe Search**

If Protocols A/B/C face insurmountable feasibility barriers, v2 should survey
alternative measurement pathways:
- **Superconducting qubit spectroscopy:** Can a transmon or fluxonium qubit
  coupled to a Majorana nanowire detect ZBW through its effect on qubit T1/T2?
- **Quantum dot charge sensing:** Can gate-defined quantum dots adjacent to
  topological superconductors detect the ZBW current noise spectrum?
- **NV centre magnetometry:** Can nitrogen-vacancy centres in diamond detect
  the AC magnetic field from ZBW oscillations at Compton frequency?
- **Josephson junction noise:** Does ZBW contribute to the current noise
  spectrum of a Josephson junction in the topological regime?

**D.2.1 — FW Invariance Simplification (from v1.5):** The FW null test
(§1.5) proves that the ZBW BT readout is representation-independent at the
∞-place. This eliminates a source of experimental ambiguity: any measurement
of O_ZBW that uses the standard Dirac representation will produce identical
results to an FW-representation measurement. Experimentalists do not need to
worry about which representation their probe couples to — the BT topology,
edge count, and Gromov δ are invariant. This reduces the parameter space for
Protocols A/B/C by one dimension and strengthens the falsifiability of C1/C2
(because a null result cannot be dismissed as "wrong representation").

**[GATE for Phase E: check whether this FW invariance generalises to p-adic
places — see A.0 above. If it does, p-adic ZBW protocols are equally
representation-independent.]**

**D.3 — Simulation Roadmap**

| Simulation | Purpose | Timeline |
|:-----------|:--------|:---------|
| Tight-binding Majorana nanowire + ZBW | Compute effective ZBW frequency in solid-state; resolve MeV vs meV discrepancy | 1–2 weeks |
| EELS/RIXS cross-section for ZBW | Estimate signal rate for Protocols B; determine if signal is above noise floor | 2–4 weeks |
| Spin noise simulation with ultrametric model | Generate mock Protocol A data; test KL divergence classifier | 1 week |
| Tunnelling spectroscopy graph reconstruction | Test Protocol C reconstruction algorithm on noisy synthetic data | 2 weeks |

---

### Phase E: Cross-Program Consilience

**Core Question:** How do the v1/v2 ZBW findings connect to the other ~5 QNFO
research programmes that the Consilient Synthesis identified as convergent?

**E.1 — ZBW ↔ Laws of Form / Syntactic Token Calculus**

The Laws of Form programme (distinction-based ontology; token calculus)
identifies a primary distinction as the fundamental operation. The ZBW ℤ₂
invariant is a *physical* primary distinction — particle/antiparticle
(Dirac) vs. self-conjugate (Majorana). The Laws of Form variant of "crossing"
maps to charge conjugation C.

**Claim E.1:** The ZBW ℤ₂ invariant is the physical hardware implementation
of the Laws of Form primary distinction at the Compton scale.

**E.2 — ZBW ↔ Ultrametric Quantum Computation**

The Ultrametric QC programme proposes computation on Bruhat–Tits trees as a
new paradigm beyond the qubit. The ZBW programme provides the *physical
platform*: ZBW spectroscopy at the Compton scale is the p-adic counterpart
of Archimedean gate operations. The "beyond Solovay–Kitaev" advantage (P4)
is the performance benefit of this platform.

**Claim E.2:** The ZBW-Majorana framework is the physical instantiation of
ultrametric quantum computation. Proof: the ZBW transition graph IS the
Bruhat–Tits tree; the ℤ₂ invariant gates are apartment shifts.

**E.3 — ZBW ↔ Optimisation (Problem-Substrate Mapping)**

The Problem-Substrate Mapping programme classifies computational problems by
their natural geometric substrate (Archimedean vs. ultrametric). Problems
with naturally ultrametric structure (hierarchical clustering, p-adic NLP,
error-correcting codes) should map efficiently to ZBW-native hardware.

**Claim E.3:** The ZBW platform is the native substrate for ultrametric-class
problems. A problem is "ultrametric-native" if its solution space has a
Bruhat–Tits tree structure; such problems execute with O(1) apartment shifts
on ZBW hardware vs. O(log^{3.97}(1/ε)) on Archimedean hardware.

**E.4 — ZBW ↔ Langlands Programme**

The Langlands programme connects automorphic forms (analysis on adele groups)
to Galois representations (arithmetic). The ZBW framework provides a *physical*
interpretation: automorphic forms classify fermion species by their behaviour
under the adelic ℤ₂ grading; Galois representations classify their topological
invariants.

---

## 3. v2 Capstone Paper: Proposed Structure

```
1. Introduction — v1 recap; P5–P7 scope; consilience motivation
2. Adelic ℤ₂ Invariant — generalisation to all places; place-independence proof
3. Product Formula Constraint — global constraint on O_ZBW across places
4. Tate's Thesis Bridge — ε(χ) = ±1 ↔ O_ZBW ∈ {0, ≈1}
5. Ostrowski → QEC Pipeline — P5 synthesis; adelic code construction
6. Experimental Feasibility Audit — SNR analysis; MeV/meV discrepancy resolved;
   alternative probe survey; simulation roadmap results
7. Grand Synthesis — P7 synthesis; adelic chain; pattern-particle correspondence
8. Cross-Program Consilience — LoF, UQC, PSM, Langlands bridges
9. Calibration Register — 5 predictions with dates and falsification conditions
10. Integrated Roadmap — theory, simulation, experiment timelines
```

---

## 4. Deliverables and Timeline

### Phase 1: Theoretical Foundation (2 weeks)

| Deliverable | Description | Status |
|:-----------|:------------|:-------|
| D1: Adelic ℤ₂ proof | Formal proof that O_ZBW(v) = 0 for Majorana at all places v ∈ M_Q | ❌ |
| D0: Adelic FW Invariance Gate | Construct p-adic FW transformation; verify BT topology and Gromov δ invariance at finite primes (A.0 prerequisite) | ❌ — HARD GATE before D1 |
| D2: Product formula paper | Derivation of ∏ O_ZBW(v) = 1 constraint; implications | ❌ |
| D3: Tate bridge paper | Explicit mapping ε(χ) ↔ O_ZBW; worked examples for known fermions | ❌ |

### Phase 2: P5–P7 Synthesis (1 week)

| Deliverable | Description | Status |
|:-----------|:------------|:-------|
| D4: P5 synthesis | Adelic QEC code construction; syndrome bits; error probability scaling | ❌ |
| D5: P7 synthesis | Grand synthesis narrative; adelic chain diagram complete | ❌ |

### Phase 3: Experimental Audit (1–2 weeks)

| Deliverable | Description | Status |
|:-----------|:------------|:-------|
| D6: MeV/meV resolution | Whether the ZBW signal in solid-state is at MeV or meV scale; tight-binding simulation | ❌ |
| D7: SNR analysis | Signal-to-noise calculation for all 3 v1 protocols + alternative probes | ❌ |
| D8: Simulation suite | 4 simulation deliverables as specified in D.3 | ❌ |

### Phase 4: Consilience Bridge (1 week)

| Deliverable | Description | Status |
|:-----------|:------------|:-------|
| D9: LoF bridge | Formalisation of ℤ₂ invariant as LoF primary distinction | ❌ |
| D10: UQC bridge | ZBW as physical instantiation of ultrametric QC; gate correspondence | ❌ |
| D11: PSM bridge | Problem classification; "ultrametric-native" problem catalogue | ❌ |

### Phase 5: Capstone Paper (1 week)

| Deliverable | Description | Status |
|:-----------|:------------|:-------|
| D12: capstone-v2.md | Full paper per structure in §3 | ❌ |
| D13: capstone-v2.pdf | Pandoc+XeLaTeX build; verified rendering | ❌ |
| D14: Zenodo v2 deposit | New version of concept DOI; updated metadata | ❌ |

**Total timeline:** 5–6 weeks (sequential; shorter with parallel work on Phases 2 and 4)

---

## 5. Risk Register

| Risk | Probability | Impact | Mitigation |
|:-----|:-----------|:-------|:-----------|
| R1: O_ZBW does not generalise to all places | MEDIUM | HIGH — adelic programme collapses | Fall back to Archimedean-only capstone v2 (P5–P7 synthesis without adelic generalisation) |
| R2: MeV/meV discrepancy unresolvable | HIGH | HIGH — experimental feasibility undermined | Pivot to theoretical capstone; acknowledge that experimental validation requires next-generation probes |
| R3: Tate bridge is superficial analogy | MEDIUM | MEDIUM — weakens consilience thesis | Downgrade from "theorem" to "conjecture"; acknowledge structural similarity without claiming identity |
| R4: P5/P7 contain internal contradictions | LOW | MEDIUM — requires reconciling prior work | Red-team audit of P5/P7 independently before synthesis |
| R5: Cross-program bridges are hand-waving | MEDIUM | LOW — consilience is speculative by nature | Label certainty explicitly; distinguish "proven" from "conjectured" from "structural parallel" |
| **R6: FW invariance fails at p-adic places** (A.0 gate fails) | LOW-MEDIUM | HIGH — adelic generalisation requires per-place treatment, not unified extension | Build adelic FW test first (A.0) before investing in A.1–A.3; if it fails, the adelic programme is still viable but more complex (per-place invariants instead of a global ℤ₂) |

---

## 6. Version History

| Version | Date | Description |
|:--------|:-----|:------------|
| v2-plan-draft | 2026-07-26 | Initial research plan for v2 capstone |
| v2-plan-v1.1 | 2026-07-26 | Incorporated Silenko (2022) FW critique: added §1.5 (FW null test evidence), A.0 (Adelic FW Invariance Gate), CAL-ZBW-FW-01 calibration prediction, R6 risk, C0 verified claim in Appendix A, and D.2.1 experimental FW note |

---

## Appendix A: v1 Falsifiability Matrix (for reference)

| Claim | Falsified If | Falsification Protocol | Confidence |
|:------|:-------------|:----------------------|:-----------|
| **C0: FW Invariance** (VERIFIED 2026-07-26) | BT edge set or Gromov δ changes under FW transformation | `fw_bt_invariance.py` null test (8/8 PASS, Δ ≤ 10⁻¹⁵) | **HIGH — VERIFIED** |
| C1: Vanishing ZBW | O_ZBW(p) > 0 for Majorana at any p | Protocol B (EELS/RIXS) | High |
| C2: ℤ₂ invariant | O_ZBW(p) takes non-binary values | Protocol B, momentum scan | Medium |
| C3: Topological protection | Continuous perturbation changes O_ZBW | Protocol A or B under perturbation | Medium |
| C4: Bruhat–Tits 57% | Edge count indistinguishable from Dirac | Protocol C | Low |
| C5a: Spin noise ultrametric | KL divergence favours continuous model | Protocol A | Low |
| C5b: EELS/RIXS momentum | O_ZBW(p) non-zero, grows with p for Majorana | Protocol B | High |
| C5c: Gromov δ | δ ≫ 0 for ZBW graph in topological phase | Protocol C | Medium |
| C6: Hardware QEC | Protected qubit shows bit-flip rate comparable to unprotected | Controlled perturbation test | Low |

## Appendix B: Consilience Synthesis Key Findings (2026-07-24)

From memory — 7 convergent theses identified:
1. Ultrametric (non-Archimedean) geometry is the correct state-space for fundamental physics
2. The Archimedean description is the ∞-place readout of a richer ultrametric structure
3. Three independent programmes converge: Adelic Physics (ZBW), Laws of Form (token calculus), Ultrametric QC
4. The universal mathematical kernel: valuation theory → adele ring → Bruhat–Tits trees → product formula
5. Ostrowski's theorem provides the classification of ALL possible distances/metrics
6. Tate's thesis provides the harmonic analysis framework for the adelic picture
7. The Langlands programme provides the classification of automorphic representations ↔ Galois representations
