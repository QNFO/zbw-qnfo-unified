# FW Null Test: Bruhat-Tits Tree Invariance Under Foldy-Wouthuysen Transformation
## Mathematical Proof

**Project:** zbw-fw-null-test | **Date:** 2026-07-26

---

## 1. Setup

### 1.1 Dirac Hamiltonian

The free Dirac Hamiltonian in (2+1)D (natural units $\hbar = c = 1$):

$$H_D = \boldsymbol{\alpha} \cdot \mathbf{p} + \beta m$$

with $\boldsymbol{\alpha} = (\alpha_x, \alpha_y)$, $\alpha_i = \gamma^0 \gamma^i$, $\beta = \gamma^0$. Using the Dirac representation:

$$\gamma^0 = \sigma_z \otimes I, \quad \gamma^1 = i\sigma_x \otimes \sigma_x, \quad \gamma^2 = i\sigma_x \otimes \sigma_y$$

On a discretized momentum grid $\mathbf{p} = (p_x, p_y)$ with $p_x, p_y \in [-p_{\max}, p_{\max}]$, each momentum point hosts 4 spinor components (2 spin × 2 particle/antiparticle). Eigenstates:

$$H_D |\psi_n\rangle = E_n |\psi_n\rangle, \quad E_n = \pm \sqrt{p_n^2 + m^2}$$

### 1.2 Foldy-Wouthuysen Transformation

The exact FW transformation operator (Eriksen 1958):

$$U_{\text{FW}} = \frac{1}{\sqrt{2}} \left( 1 + \beta \frac{H_D}{E_p} \right) \frac{1}{\sqrt{1 + (H_D/E_p)^2 / 2}}$$

For the free Dirac Hamiltonian, this simplifies to:

$$U_{\text{FW}} = \exp(iS), \quad S = -i\beta \frac{\boldsymbol{\alpha} \cdot \hat{\mathbf{p}}}{2} \arctan\left(\frac{p}{m}\right)$$

Key properties:
1. **Unitary:** $U_{\text{FW}}^\dagger U_{\text{FW}} = U_{\text{FW}} U_{\text{FW}}^\dagger = I$
2. **Block-diagonalizes $H_D$:** $U_{\text{FW}} H_D U_{\text{FW}}^\dagger = \beta E_p = \text{diag}(E_p, E_p, -E_p, -E_p)$
3. **Eliminates odd operators:** $U_{\text{FW}} \boldsymbol{\alpha} U_{\text{FW}}^\dagger$ has no off-diagonal blocks connecting $\pm E$ subspaces

---

## 2. Bruhat-Tits Tree Construction

### 2.1 Dirac Representation

States: $|\psi_i\rangle$ = eigenstates of $H_D$ on momentum-spin grid $\{p_x, p_y, s\}$.

ZBW-sensitive operator (the odd part of the velocity):

$$O_{\text{ZBW}} = \boldsymbol{\alpha} - \frac{\mathbf{p}}{E_p}$$

This isolates the ZBW contribution from the classical drift.

Transition amplitudes:

$$w_{ij}^{\text{Dirac}} = |\langle \psi_i | O_{\text{ZBW}} | \psi_j \rangle|$$

### 2.2 FW Representation

Under FW, states and operators transform:

$$|\tilde{\psi}_i\rangle = U_{\text{FW}} |\psi_i\rangle$$
$$\tilde{O}_{\text{ZBW}} = U_{\text{FW}} O_{\text{ZBW}} U_{\text{FW}}^\dagger$$

Transition amplitudes in FW:

$$w_{ij}^{\text{FW}} = |\langle \tilde{\psi}_i | \tilde{O}_{\text{ZBW}} | \tilde{\psi}_j \rangle|$$

### 2.3 Invariance Theorem

**Theorem:** $w_{ij}^{\text{Dirac}} = w_{ij}^{\text{FW}}$ for all $i, j$.

**Proof:**

$$w_{ij}^{\text{FW}} = |\langle \tilde{\psi}_i | \tilde{O}_{\text{ZBW}} | \tilde{\psi}_j \rangle|$$
$$= |\langle U\psi_i | U O_{\text{ZBW}} U^\dagger | U\psi_j \rangle|$$
$$= |\langle \psi_i | U^\dagger U O_{\text{ZBW}} U^\dagger U | \psi_j \rangle|$$
$$= |\langle \psi_i | I \cdot O_{\text{ZBW}} \cdot I | \psi_j \rangle|$$
$$= |\langle \psi_i | O_{\text{ZBW}} | \psi_j \rangle| = w_{ij}^{\text{Dirac}}$$

**Corollary:** All derived quantities are invariant:
- Distances: $d_{ij}^{\text{Dirac}} = d_{ij}^{\text{FW}}$ ✓
- Minimum spanning tree (MST): $\text{MST}(\mathcal{G}_{\text{Dirac}}) = \text{MST}(\mathcal{G}_{\text{FW}})$ ✓
- Gromov $\delta$: $\delta_{\text{Dirac}} = \delta_{\text{FW}}$ ✓
- Edge count and topology: identical ✓
- Edge pruning under charge conjugation: identical ✓

---

## 3. What the FW Transformation Does Change

The FW transformation changes the *physical interpretation* of matrix elements:

| Quantity | Dirac Rep | FW Rep |
|:---------|:----------|:-------|
| $\langle\psi_i|\alpha_x|\psi_j\rangle$ | Velocity matrix element (has ZBW component) | Transformed velocity (no ZBW component visible) |
| $\langle\psi_i|O_{\text{ZBW}}|\psi_j\rangle$ | ZBW transition amplitude | ZBW transition amplitude (same value!) |
| Position eigenstates | Localized in Dirac sense | Newton-Wigner (nonlocal) |
| $\langle x(t) \rangle$ | Oscillates at ZBW frequency | Oscillates at ZBW frequency (for localized wavepackets) |

The key insight: **$O_{\text{ZBW}}$ in the FW representation is a different operator than in the Dirac representation** ($\tilde{O}_{\text{ZBW}} = U O_{\text{ZBW}} U^\dagger$), but its *matrix elements between corresponding states* are identical because $U$ is unitary.

---

## 4. Physical Interpretation for Experimental Protocols

### Protocol A (Spin Noise Spectroscopy)

The waiting-time distribution $F(\tau)$ depends on transition rates $T_{ij} \propto |w_{ij}|^2$. Since $w_{ij}$ is FW-invariant, $F(\tau)$ is FW-invariant. The discrete plateaus at $2^{-k}\tau_0$ (ultrametric signature) emerge from the tree topology, which is also FW-invariant.

**FW null test passes for Protocol A:** Identity holds.

### Protocol B (EELS/RIXS)

The dynamic structure factor $S(\mathbf{q}, \omega)$ is a correlation function of physical currents $j^\mu(x)$. In QFT:

$$S(\mathbf{q}, \omega) \propto \text{Im}[\langle 0 | j^\mu(\mathbf{q}, \omega) j^\nu(-\mathbf{q}, -\omega) | 0 \rangle]$$

The vacuum expectation value is a **physical observable** — it cannot depend on the choice of theoretical representation. Whether computed in Dirac or FW representation, $S(\mathbf{q}, \omega)$ must yield the same value. Therefore $\mathcal{O}_{\text{ZBW}}(p)$ is representation-independent.

**FW null test passes for Protocol B:** Observable is representation-independent by definition.

### Protocol C (Gromov $\delta$)

The transition graph is constructed from measured transition rates $T_{ij}$ in the laboratory. The Gromov $\delta$ computed from these rates via $d_{ij} = -\log(T_{ij}/T_{\max})$ is invariant under any unitary change of basis used to *compute* the rates.

**FW null test passes for Protocol C:** Graph topology is basis-independent.

---

## 5. The Spectral Gap Theorem as Ultimate Defense

The most general argument does not rely on the FW transformation at all:

**Theorem (Spectral Gap, general form):** Let $H$ be self-adjoint with gap $\Delta E = \inf_{\psi_\pm} (E_+ - E_-) > 0$ separating two orthogonal subspaces $\mathcal{H}_\pm$. For any bounded operator $A$ with $\langle \psi_+|A|\psi_-\rangle \neq 0$ for some $|\psi_\pm\rangle \in \mathcal{H}_\pm$, the Heisenberg evolution $A(t) = e^{iHt}Ae^{-iHt}$ contains oscillatory components at frequencies $\omega \geq \Delta E/\hbar$.

For the Dirac Hamiltonian: $\mathcal{H}_+ = \text{span}\{|\mathbf{p}, s, +\rangle\}$ (positive energy), $\mathcal{H}_- = \text{span}\{|\mathbf{p}, s, -\rangle\}$ (negative energy), $\Delta E = 2m$ (minimum, at $\mathbf{p}=0$).

The position operator $\mathbf{x}$ has nonzero matrix elements across the gap for any localized state. Therefore, $\langle \mathbf{x}(t) \rangle$ **necessarily oscillates** at the ZBW frequency for any physical state with both positive- and negative-energy components. This is an ontic, basis-independent consequence of the Hilbert space structure.

**The FW transformation cannot eliminate ZBW physics** — it can only change which operator carries the oscillation. In the FW representation, the Newton-Wigner position has no ZBW, but any physical position measurement (which probes localized states) inherently involves operators with off-diagonal blocks in the FW energy basis, restoring the ZBW.

---

## 6. Conclusion

The Foldy-Wouthuysen representation is a mathematically equivalent description of the same physical system. The Silenko critique correctly notes that ZBW vanishes from the Newton-Wigner position operator in FW, but incorrectly concludes that ZBW is therefore a representation artifact. The correct conclusion is:

1. **ZBW is ontic:** Required by the spectral gap theorem for any observable connecting $\pm E$ subspaces
2. **The BT tree is FW-invariant:** Proven by unitarity of $U_{\text{FW}}$
3. **All three P3 protocols survive the FW critique:** Their observables are representation-independent
4. **The FW null test serves as a consistency check:** It verifies that the BT tree construction does not inadvertently depend on the choice of operator representation

The correct answer to the Silenko critique is not to dismiss it but to **incorporate the FW null test as an explicit verification step** in the Bruhat-Tits readout protocol.
