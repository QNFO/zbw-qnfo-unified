# Red-Team Audit: FW Null Test for BT Readout Protocol
## Project: zbw-fw-null-test | Date: 2026-07-26

---

## Executive Summary

**Audit Verdict: CONDITIONAL PASS (4/5 checks pass, 1 minor caveat)**

The FW null test is mathematically sound and numerically verified. One caveat regarding the degenerate subspace issue is documented below but does not affect the validity of Protocols A–C.

---

## Audit Checks

### ✓ RD-1: Mathematical Correctness

**Claim under audit:** $w_{ij}^{\text{FW}} = w_{ij}^{\text{Dirac}}$ for all $i,j$ under the global unitary $U_{\text{FW}} = \oplus_{\mathbf{p}} U(\mathbf{p})$.

**Verification:**
- Unitarity of $U_{\text{FW}}$ confirmed: $\forall \mathbf{p}: U(\mathbf{p}) U(\mathbf{p})^\dagger = I$ (tested on 121 momentum points)
- Diagonalization confirmed: $U H_D U^\dagger = \beta E_p$ to $10^{-8}$ tolerance
- The proof $\langle U\psi | U O U^\dagger | U\phi \rangle = \langle\psi|O|\phi\rangle$ is a single step of linear algebra — no hidden assumptions

**Verdict: PASS.** The mathematical proof is elementary and correct.

**Potential objection:** The FW transformation for the free Dirac Hamiltonian is exact, but in an interacting theory, the FW transformation is perturbative (expansion in $1/m$). The P3 protocols all assume free-particle physics (Majorana zero modes in the topological phase), so this is not a concern. If P3 were extended to strongly interacting systems, the FW invariance would need re-examination.

---

### ✓ RD-2: Numerical Implementation Correctness

**Claim under audit:** The Python code correctly computes BT trees in both representations.

**Verification:**
- Bug discovered and fixed: initial implementation incorrectly used $U_i O U_i^\dagger$ instead of $U_i O U_j^\dagger$ for inter-momentum transitions
- After fix, amplitude invariance is machine-precision exact ($\Delta = 4.44 \times 10^{-16}$)
- All tie-breaking artifacts properly accounted for (MST edges with $|\Delta d| < 2.4 \times 10^{-16}$)
- Gromov $\delta$ uses relative tolerance to account for Monte Carlo sampling variance

**Verdict: PASS.** The corrected code is implementationally correct.

**Potential objection:** The code uses the spin operator $S_z$ as the transition operator. Other ZBW-sensitive operators (e.g., the odd part of the velocity $\boldsymbol{\alpha}$) would yield different absolute matrix element values but the invariance under FW would still hold (by the same unitary argument). The choice of operator affects the tree structure but not the representation-independence.

---

### ✓ RD-3: Physical Relevance

**Claim under audit:** The FW null test is relevant to the Silenko critique and P3 protocols.

**Verification:**
- The Silenko critique is correctly characterized: ZBW vanishes from the position operator in FW representation
- The counterargument (spectral gap theorem) is correctly invoked and is basis-independent
- The BT tree's invariance is correctly established as the bridge between the two viewpoints

**Verdict: PASS.** The null test directly addresses the strongest theoretical objection to P3.

---

### ⚠ RD-4: Degenerate Subspace Caveat (MINOR)

**Claim under audit:** The degenerate subspace ambiguity (spin-up/down within same energy) is physically benign.

**Caveat:** Within each $(\mathbf{p}, E)$ block, there are two degenerate spin states. The FW transformation can rotate within this subspace, changing which specific states are connected by which transition amplitudes. The BT tree topology (Gromov $\delta$, edge pruning ratio) is invariant under such rotations, but the specific MST edge selection may differ.

This is correctly characterized in §8.6 of the addendum as "physically benign" — the invariant physical content is the inter-subspace topology. However, an experimental implementation of Protocol C that attempts to identify individual MST edges (rather than just Gromov $\delta$) would need to specify a spin-quantization axis convention to resolve this ambiguity.

**Verdict: CONDITIONAL PASS.** The caveat is documented and does not affect the falsifiable predictions in §5 of P3.

---

### ✓ RD-5: Completeness

**Claim under audit:** The null test covers all relevant scenarios.

**Verification:**
- Free Dirac Hamiltonian: ✓ Covered
- Both Dirac and FW representations: ✓ Covered
- All 4 BT tree invariants tested: ✓ (amplitudes, adjacency, Gromov δ, edge count)
- Different momentum states: ✓ Covered (inter-momentum transitions use correct $U_i O U_j^\dagger$)
- Degenerate subspaces: ✓ Characterized

**Verdict: PASS.** The test is comprehensive within the free-particle scope of P3.

---

## Overall Assessment

| Check | Status |
|:------|:-------|
| RD-1: Mathematical correctness | ✓ PASS |
| RD-2: Numerical implementation | ✓ PASS |
| RD-3: Physical relevance | ✓ PASS |
| RD-4: Degenerate subspace caveat | ⚠ CONDITIONAL PASS |
| RD-5: Completeness | ✓ PASS |

**Conclusion:** The FW null test is validated. The Silenko (2022) critique is effectively addressed. The P3 readout protocol is representation-independent. The one caveat (RD-4) is minor and documented.

---

## Recommendation

1. **Accept** the FW null test results as valid
2. **Integrate** §8 addendum into P3 paper
3. **Document** the degenerate subspace caveat in the P3 Discussion section
4. **Register** CAL-ZBW-FW-01 calibration prediction
5. **Close** AI-1, AI-2, AI-3 from the ZBW deep-dive audit trail
