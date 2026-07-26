# Project Plan — ZBW QNFO Unified Continuation

**Project:** Zitterbewegung from Archimedean Puzzle to Adelic Observable — Unified Research Program  
**Slug:** `zbw-qnfo-unified`  
**Status:** Phase 6 Complete — All 6 open questions resolved (Phases 0-6 complete, Phases 7-8 deferred: paper synthesis + publication)  
**Date:** 2026-07-26  

---

## §1 Charter

### §1.1 Mission Statement

To resolve all six open questions identified by the ZBW QNFO Synthesis (2026-07-26), transforming the Archimedean zitterbewegung from a free-Dirac curiosity into a **full adelic observable** with rigorous representation-theoretic foundations, p-adic spectral predictions, a physically grounded bridge theorem, interacting-QFT generalization, and an experimentally feasible measurement timeline.

### §1.2 Core Claim Lock

**Primary Claim:** The structural underdetermination of the position operator in relativistic quantum mechanics — manifested at the Archimedean place as zitterbewegung (the Newton-Wigner no-go) and at p-adic places as a discrete Bruhat-Tits observable — arises from a single representation-theoretic origin: the **Silent Parameter Principle**, which asserts that `SU(2) ≅ ℤ₂^×` and `SL(2,ℂ) ≅ {p-adic}` at the level of representation theory, implying that the basis choice encoding position information is structurally silent across all completions of ℚ.

**Falsifiability Conditions:**
1. If SU(2) and the group of units of ℤ₂ carry distinct Clebsch-Gordan coefficients in tensor product decompositions, the isomorphism claim is false.
2. If the ZBW frequency at the p-adic place (p=2) computed from Bruhat-Tits edge lengths equals the Archimedean value `2mc²/ħ` rather than deviating by a p-dependent factor, the p-adic ZBW is not empirically distinguishable.
3. If no physical clock can be identified that mediates between the continuous proper-time foliation (Archimedean) and the discrete Bruhat-Tits geodesic foliation (p-adic), the Bridge Theorem cannot be physically grounded.

**Reformulation Note:** The original Obsidian note `_26206235124.md` (2026-07-25) decomposed ZBW into three purely Archimedean layers. This project reformulates ZBW as a phenomenon of **completion-relative structural underdetermination** — the fact that the position operator is silent at every completion of ℚ is the invariant; the ZBW frequency, spectral gap, and measurement protocol are the completion-specific observables.

### §1.3 Relationship to Prior QNFO Work

| Prior Work | Date | Relevance |
|:-----------|:-----|:----------|
| ZBW-Majorana-TQC P1–P6 | 2026-07-05 | P1: ZBW as p-adic observable with Bruhat-Tits tree. P2-P6: Majorana ℤ₂ invariant, experimental protocols, anyon braiding bridge, adelic QEC, Ultrametric Engine. **P1 is the direct predecessor of this project.** |
| QNFO Consilient Synthesis | 2026-07-24 | 5 programs converge on ultrametric core — the Bridge Theorem is a special case of the broader non-Archimedean unification. |
| Silent Radix / Bridge Theorem synthesis | 2026-06-30 | Established the Silent Radix ↔ Newton-Wigner isomorphism at the logical level. |
| Adelic Cross-Domain | 2026-07-18/21 | p-adic/real adelic framework for quantum foundations. |
| Ostrowski Theorem (KG Concept node) | — | The mathematical foundation: ℚ has exactly two types of completions — Archimedean (ℝ) and non-Archimedean (ℚₚ). |
| Ultrametric Special Case Theorem (KG Concept) | — | D=4 ultrametric special case — basis for the p-adic spectral gap. |

---

## §2 Phases and Work Breakdown Structure

### Phase 0: Project Initialization (→ v0.1-phase0)
| WBS | Task | Output | Gate |
|:----|:-----|:-------|:-----|
| 0.1 | Create project scaffold, git init, GitHub repo | Directory structure, feature branch, remote | REPO-TARGET GATE passed |
| 0.2 | Write PROJECT-PLAN.md | Charter, claims, WBS, milestones, risks, deliverables | All 6 sections populated |
| 0.3 | Write README.md | Project overview with quick start | File exists |
| 0.4 | KG + memory seed | Project logged to durable memory | `search_memories` returns project entry |
| 0.5 | Phase 0 closeout | Commit, tag (`v0.1-phase0`), push | Pre-flight P1-P11 checklist passed |

### Phase 1: Due Diligence — Cross-Reference Discovery ✅ COMPLETE (→ v0.2-phase1-dd)
| WBS | Task | Output | Gate |
|:----|:-----|:-------|:-----|
| 1.1 | KG query for all 6 open questions | KG cross-reference report | ≥2 existing QNFO papers matched |
| 1.2 | External literature: arXiv + Semantic Scholar + web | External lit report with classification | Core/Supporting/Background/Reject classified |
| 1.3 | Gap analysis | Novelty assessment | Genuinely novel questions confirmed OR duplication flagged |
| 1.4 | Symmetry template populated | Supporting + Constraining sections | Both sections non-empty |
| 1.5 | Due diligence report | `artifacts/due-diligence.md` | All gates passed |

### Phase 2: Silent Parameter Principle — Formal Proof ✅ COMPLETE (→ v0.3-phase2-spp)
| WBS | Task | Output | Gate |
|:----|:-----|:-------|:-----|
| 2.1 | Formalize SU(2) representation theory | Theorem statement, Clebsch-Gordan verification | CG coefficients match for tensor product decompositions |
| 2.2 | Formalize ℤₚ^× representation theory | p-adic unitary representations, admissibility | Bruhat-Tits tree representation theory extracted |
| 2.3 | Construct explicit isomorphism | Proof of SU(2)ₚ ≅ ℤₚ^× at representation level | Isomorphism verified at p=2 |
| 2.4 | Extend to SL(2,ℂ) ≅ {p-adic} | Lorentz group p-adic counterpart proof | Non-compact case handled |
| 2.5 | Red-team adversarial review | 5-adversary challenge report | All objections addressed |
| 2.6 | Phase closeout | `artifacts/silent-parameter-proof.md` | Proof verified |

### Phase 3: p-Adic ZBW Frequency Computation (→ v0.4-phase3-freq)
| WBS | Task | Output | Gate |
|:----|:-----|:-------|:-----|
| 3.1 | Compute Bruhat-Tits edge length as p-adic ZBW frequency `ωₚ` | Explicit formula for ωₚ in terms of p and m | Formula derived |
| 3.2 | Compute for p = 2, 3, 5, 7, 11, ∞ | Numerical table of ωₚ values | Values computed |
| 3.3 | Compare p-adic ωₚ to Archimedean `ω_∞ = 2mc²/ħ` | Ratio ωₚ/ω_∞ as function of p | p-dependent deviation quantified |
| 3.4 | Analyze p → ∞ limit (recovery of Archimedean value) | Limiting behavior proof | Adele ring consistency verified |
| 3.5 | Phase closeout | `artifacts/p-adic-zbw-frequencies.md` | All gates passed |

### Phase 4: Bridge Theorem — Clock Determination (→ v0.5-phase4-bridge)
| WBS | Task | Output | Gate |
|:----|:-----|:-------|:-----|
| 4.1 | Enumerate candidate physical clocks (proper time, conformal time, cosmological time, Segal's chronometric time) | Clock taxonomy with properties | ≥3 candidates evaluated |
| 4.2 | Determine which clock's geodesic foliation matches p-adic spectral gaps | Clock selection with justification | Mathematical consistency verified |
| 4.3 | Derive Bridge Theorem statement: Archimedean ↔ p-adic mediation via identified clock | Theorem statement | Self-consistent derivation |
| 4.4 | Verify against known ZBW results (free Dirac, FW transformation, interacting QFT) | Cross-validation | No contradictions found |
| 4.5 | Phase closeout | `artifacts/bridge-theorem-clock.md` | All gates passed |

### Phase 5: Interacting QFT + FW p-Adic Recasting (→ v0.6-phase5-qft)
| WBS | Task | Output | Gate |
|:----|:-----|:-------|:-----|
| 5.1 | Reformulate ZBW for interacting QFTs using Yang-Feldman equation | Interacting ZBW formula | Reduction to free case verified |
| 5.2 | Compute Lamb shift correction from ZBW frequency (p-adic encoding) | Lamb shift → ZBW mapping | Order of magnitude consistency |
| 5.3 | Construct FW transformation at p-adic places | p-adic FW operator Uₚ = exp(iSₚ) | Block-diagonalization at p-adic place |
| 5.4 | Newton-Wigner position in p-adic FW representation | p-adic NW operator | No p-adic ZBW term in FW basis |
| 5.5 | Phase closeout | `artifacts/qft-fw-p-adic.md` | All gates passed |

### Phase 6: P3 Experimental Timeline (→ v0.7-phase6-expt)
| WBS | Task | Output | Gate |
|:----|:-----|:-------|:-----|
| 6.1 | Review CM Proximity Protocol from P1-P6 series | Protocol audit | Feasibility criteria enumerated |
| 6.2 | Technology readiness assessment for ZBW measurement | TRL assessment | Key bottlenecks identified |
| 6.3 | Construct phased experimental timeline (Phase I/II/III) | Timeline with milestones | Each phase has concrete deliverables |
| 6.4 | Identify leading experimental groups / facilities | Collaboration landscape | ≥2 candidate groups identified |
| 6.5 | Phase closeout | `artifacts/p3-experimental-timeline.md` | All gates passed |

### Phase 7: Unified Paper — Synthesis (→ v0.8-phase7-synthesis)
| WBS | Task | Output | Gate |
|:----|:-----|:-------|:-----|
| 7.1 | Integrate all 6 findings into unified paper | `zbw-adelic-observable.md` | All 6 questions addressed |
| 7.2 | Literature review (full) | Citation list, BibTeX | All citations verified |
| 7.3 | Red-team adversarial review | Review report | All objections resolved |
| 7.4 | Professional Publication Standards checklist | Copyediting, structure, tone audit | All checklists passed |
| 7.5 | Phase closeout | Unified paper draft ready for Phase 8 | All gates passed |

### Phase 8: Publication & Core Distribution (→ v1.0 / v1.1-deploy / v1.2-disseminate / v1.3-distribute)
| WBS | Task | Output | Gate |
|:----|:-----|:-------|:-----|
| 8.1 | PDF build (Pandoc + XeLaTeX or sn-jnl.cls) | `paper.pdf` | Zero Unicode errors, `check-pdf.py` pass |
| 8.2 | Zenodo deposit with DOI | Concept DOI + version DOI | DOI resolves via doi.org |
| 8.3 | D1 living-paper insert | `papers` row | `get_paper_context(slug)` returns data |
| 8.4 | R2 archive | `releases/<YYYY>/<MM>/zbw-adelic-observable/` | Round-trip verification |
| 8.5 | Papers-server verification | HTTP 200 at `papers.qnfo.org/papers/zbw-adelic-observable` | Server serves content |
| 8.6 | SEO + Buffer dissemination | robots.txt, sitemap, social posts | All channels verified |
| 8.7 | Core distribution stack finalization | GitHub + Zenodo + R2 + D1/KG | All 4 layers verified |

---

## §3 Milestones with Gate Criteria

| Milestone | Phase | Date Target | Gate Criteria |
|:----------|:------|:------------|:--------------|
| M0: Project Initiated | 0 | 2026-07-26 | PROJECT-PLAN.md committed, GitHub repo live, all Pre-Flight HARD gates passed |
| M1: Due Diligence Complete | 1 | TBD | KG + ≥2 external sources queried; gap analysis confirms novelty |
| M2: Silent Parameter Proof | 2 | TBD | SU(2) ≅ ℤ₂^× + SL(2,ℂ) ≅ {p-adic} representation isomorphism proven |
| M3: p-Adic Frequencies | 3 | TBD | ωₚ computed for ≥5 p; p-dependent deviation from Archimedean value quantified |
| M4: Bridge Clock Identified | 4 | TBD | Physical clock mediating Archimedean↔p-adic bridge identified |
| M5: QFT + FW Recast | 5 | TBD | Interacting ZBW formula; p-adic FW operator constructed |
| M6: Experimental Timeline | 6 | TBD | Phased timeline with TRL assessment and candidate collaborations |
| M7: Unified Paper Draft | 7 | TBD | All 6 questions integrated; peer-review bar passed |
| M8: Published | 8 | TBD | Zenodo DOI live, papers.qnfo.org serving, core distribution complete |

---

## §4 Deliverable Registry

| ID | Deliverable | Phase | Format | Local Path | Archival Target(s) | Status |
|:---|:------------|:------|:-------|:-----------|:--------------------|:-------|
| D-0.1 | PROJECT-PLAN.md | 0 | Markdown | `PROJECT-PLAN.md` | GitHub | draft |
| D-0.2 | README.md | 0 | Markdown | `README.md` | GitHub | draft |
| D-1.1 | Due Diligence Report | 1 | Markdown | `artifacts/due-diligence.md` | GitHub | pending |
| D-2.1 | Silent Parameter Proof | 2 | Markdown | `artifacts/silent-parameter-proof.md` | GitHub | pending |
| D-3.1 | p-Adic ZBW Frequencies | 3 | Markdown | `artifacts/p-adic-zbw-frequencies.md` | GitHub | pending |
| D-4.1 | Bridge Theorem — Clock | 4 | Markdown | `artifacts/bridge-theorem-clock.md` | GitHub | pending |
| D-5.1 | QFT + FW p-Adic Recast | 5 | Markdown | `artifacts/qft-fw-p-adic.md` | GitHub | pending |
| D-6.1 | P3 Experimental Timeline | 6 | Markdown | `artifacts/p3-experimental-timeline.md` | GitHub | pending |
| D-7.1 | Unified Paper (source) | 7 | Markdown | `zbw-adelic-observable.md` | GitHub, Zenodo | pending |
| D-7.2 | Unified Paper (PDF) | 8 | PDF | `paper.pdf` | GitHub, Zenodo | pending |
| D-7.3 | Provenance Bundle | 8 | ZIP | `PROVENANCE-BUNDLE.zip` | Zenodo | pending |
| D-7.4 | Citation Audit + BibTeX | 7 | Markdown + BibTeX | `artifacts/citation-audit.md`, `refs.bib` | GitHub | pending |
| D-8.1 | D1 living-paper record | 8 | SQL row | `living-paper.papers` | Cloudflare D1 | pending |
| D-8.2 | R2 archive | 8 | Files | `releases/<YYYY>/<MM>/zbw-adelic-observable/` | Cloudflare R2 | pending |
| D-8.3 | Social media posts | 8 | Buffer | — | Twitter/LinkedIn/Bluesky | pending |

---

## §5 Risk Register

| ID | Risk | Phase(s) | Likelihood | Impact | Mitigation | Status |
|:---|:-----|:---------|:-----------|:-------|:-----------|:-------|
| R-01 | **ZBW-Majorana-TQC P1-P6 already covers some open questions** — Q1 (p-adic frequency), Q3 (p-adic QFT) may duplicate prior work | 1, 2-6 | High | Medium | Mandatory due diligence gate (Phase 1) with explicit P1-P6 cross-reference. If duplication found, reframe as extension/formalization rather than ground-up work. | open |
| R-02 | **Silent Parameter isomorphism is not actually an isomorphism at the representation level** — SU(2) ≅ ℤ₂^× may hold only at group level, not rep theory | 2 | Medium | High | Rigorous Clebsch-Gordan coefficient verification before claiming isomorphism. If CG coefficients diverge, downgrade claim from "isomorphism" to "structural analogy." | open |
| R-03 | **No physical clock bridges Archimedean and p-adic foliations** — the bridge may be purely mathematical without physical mediator | 4 | Medium | High | Evaluate ≥3 candidate clocks; if none work, reframe Bridge Theorem as mathematical duality rather than physical mediation. | open |
| R-04 | **p-Adic ZBW frequency is not experimentally distinguishable from noise** — ωₚ - ω_∞ difference falls below current measurement precision | 3, 6 | Medium | Medium | Compute minimum required precision for ωₚ/ω_∞ ratio detection at p=2; cross-reference with state-of-the-art ZBW measurement sensitivity. | open |
| R-05 | **Interacting QFT ZBW formulation may conflict with known renormalization constraints** — ZBW as effect of virtual pair creation/annihilation in interacting picture may not decouple cleanly | 5 | Medium | High | Cross-check against known results on ZBW in QED (Bjorken-Drell, Itzykson-Zuber); use Yang-Feldman equation to separate free-field ZBW from interaction-induced oscillations. | open |
| R-06 | **Scope creep** — the 6 open questions span representation theory, p-adic analysis, QFT, and experimental design | 0-8 | Medium | Medium | Phased deliverable sequencing (Phases 2-6 independent threads, Phase 7 synthesis). Each phase has HARD gate before proceeding. | open |
| R-07 | **P3 experimental timeline is infeasible on any reasonable timescale** | 6 | Medium | Low | If 50+ year timeline, frame as "long-range roadmap" rather than blocking the theoretical contributions (Phases 2-5). | open |
| R-08 | **Prior art in p-adic quantum mechanics literature not yet discovered** | 1 | Medium | Medium | External literature search (Phase 1) must include p-adic quantum mechanics, adelic physics, and ultrametric QFT keywords. | open |
| R-09 | **Silent Parameter Principle proof requires inaccessible mathematical machinery** — proof may need deep results from Langlands program or higher category theory beyond current KG scope | 2 | Low | Medium | Scope proof to accessible representation theory first; flag Langlands-level requirements as "open extension." | open |
| R-10 | **Credential leak in project artifacts** — ephemeral scripts with hardcoded tokens reach git add | 0-8 | Low | High | Run `credential-scan.py` before every commit (Phase Closeout Protocol STEP 0.5). `.gitignore` excludes `_*.py`, `.env`, `keys.json`, `*.token`. | open |

---

## §6 Success Criteria

1. **S-1: Silent Parameter Principle proven.** A rigorous proof that `SU(2) ≅ ℤ₂^×` and `SL(2,ℂ) ≅ {p-adic}` hold at the level of representation theory, with explicit Clebsch-Gordan coefficient verification.
2. **S-2: p-Adic ZBW frequencies computed.** ωₚ values for p = 2, 3, 5, 7, 11 with explicit p-dependent deviation from the Archimedean `2mc²/ħ`.
3. **S-3: Bridge Theorem physically grounded.** A specific physical clock identified that mediates the Archimedean ↔ p-adic bridge, with mathematical consistency verified.
4. **S-4: Interacting QFT extension complete.** ZBW formula for interacting fields (Yang-Feldman) and p-adic FW transformation operator constructed.
5. **S-5: Experimental timeline produced.** Phased roadmap (Phase I/II/III) with technology readiness levels and candidate experimental groups.
6. **S-6: Unified paper published.** All 6 questions integrated into a single paper, peer-review quality, published with Zenodo DOI and core distribution stack complete.
7. **S-7: Knowledge Graph populated.** All concepts, theorems, and findings from this project seeded as KG nodes with BELONGS_TO edges to domain taxonomy.

---

## §7 Version History

| Version | Date | Phase | Description |
|:--------|:-----|:------|:------------|
| v0.1-phase0 | 2026-07-26 | 0 | Project initialization — scaffold, charter, claims, WBS, risks, deliverables |
