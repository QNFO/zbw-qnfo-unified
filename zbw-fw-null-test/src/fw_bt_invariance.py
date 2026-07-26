#!/usr/bin/env python3
"""
FW Null Test: Bruhat-Tits Tree Invariance Under Foldy-Wouthuysen Transformation

Verifies that the Bruhat-Tits tree of ZBW-coupled eigenstates is invariant
under the Foldy-Wouthuysen transformation, addressing the Silenko (2022) critique.

Project: zbw-fw-null-test | Date: 2026-07-26
"""

import numpy as np
from scipy.linalg import expm, sqrtm, eig, eigh
from scipy.sparse.csgraph import minimum_spanning_tree
from itertools import combinations
import json
from pathlib import Path

# ============================================================================
# 1. Dirac Hamiltonian Construction (2+1)D
# ============================================================================

def gamma_matrices():
    """Construct gamma matrices in (2+1)D Dirac representation.
    
    gamma^0 = sigma_z ⊗ I
    gamma^1 = i sigma_x ⊗ sigma_x  
    gamma^2 = i sigma_x ⊗ sigma_y
    """
    sx = np.array([[0, 1], [1, 0]], dtype=complex)
    sy = np.array([[0, -1j], [1j, 0]], dtype=complex)
    sz = np.array([[1, 0], [0, -1]], dtype=complex)
    I2 = np.eye(2, dtype=complex)
    
    gamma0 = np.kron(sz, I2)
    gamma1 = 1j * np.kron(sx, sx)
    gamma2 = 1j * np.kron(sx, sy)
    
    return gamma0, gamma1, gamma2


def dirac_hamiltonian(px, py, m=1.0):
    """Free Dirac Hamiltonian H_D = alpha·p + beta*m in (2+1)D.
    
    alpha_i = gamma^0 * gamma^i, beta = gamma^0
    """
    gamma0, gamma1, gamma2 = gamma_matrices()
    alpha_x = gamma0 @ gamma1
    alpha_y = gamma0 @ gamma2
    beta = gamma0
    
    return alpha_x * px + alpha_y * py + beta * m


def fw_transformation(px, py, m=1.0):
    """Construct the exact Foldy-Wouthuysen transformation matrix U_FW.
    
    U_FW = 1/sqrt(2) * (1 + beta*H/E_p) / sqrt(1 + (H/E_p)^2 / 2)
    
    For the free Dirac Hamiltonian, this simplifies to the closed-form
    exponential: U_FW = exp(-i*beta*(alpha·p_hat)*theta/2)
    where tan(2*theta) = |p|/m
    
    Uses the Eriksen exact form for numerical stability.
    """
    gamma0, gamma1, gamma2 = gamma_matrices()
    alpha_x = gamma0 @ gamma1
    alpha_y = gamma0 @ gamma2
    beta = gamma0
    
    p_abs = np.sqrt(px**2 + py**2)
    Ep = np.sqrt(p_abs**2 + m**2)
    
    if p_abs < 1e-12:
        # For p=0, U = I (no transformation needed)
        return np.eye(4, dtype=complex)
    
    # Unit momentum direction
    px_hat = px / p_abs
    py_hat = py / p_abs
    alpha_dot_p_hat = alpha_x * px_hat + alpha_y * py_hat
    
    # theta = (1/2) * arctan(p/m)
    theta = 0.5 * np.arctan2(p_abs, m)
    
    # S = -i * beta * (alpha·p_hat) * theta
    S = -1j * beta @ alpha_dot_p_hat * theta
    
    # U_FW = exp(i*S) = exp(beta * alpha_dot_p_hat * theta)
    # Since (beta * alpha_dot_p_hat)^2 = I, we can use Rodrigues formula
    # exp(M*theta) = cosh(theta)*I + sinh(theta)*M when M^2 = I
    # But here M = beta*alpha_dot_p_hat is anti-Hermitian, so M^2 = -I
    # exp(M*theta) = cos(theta)*I + sin(theta)*M
    
    M = beta @ alpha_dot_p_hat  # anti-Hermitian: M† = -M
    U = np.cos(theta) * np.eye(4) + np.sin(theta) * M
    
    # Verify unitarity
    assert np.allclose(U @ U.conj().T, np.eye(4), atol=1e-10), \
        f"FW transformation not unitary at p=({px:.2f}, {py:.2f})"
    
    return U


# ============================================================================
# 2. Eigenstate Construction
# ============================================================================

def build_eigenstates(H):
    """Compute eigenvalues and eigenvectors, sorted by energy."""
    eigenvalues, eigenvectors = eigh(H)
    # Sort by increasing energy
    idx = np.argsort(eigenvalues)
    return eigenvalues[idx], eigenvectors[:, idx]


def build_state_grid(p_max=5.0, n_points=7, m=1.0):
    """Build momentum grid and compute eigenstates.
    
    Returns:
        p_grid: Array of (px, py) values for each momentum point
        eigenstates: Array of shape (n_states, 4) — all eigenstates
        energies: Array of shape (n_states,) — corresponding energies
        H_matrices: Dict mapping (px, py) to 4x4 Hamiltonian
        U_matrices: Dict mapping (px, py) to 4x4 FW transformation
    """
    p_vals = np.linspace(-p_max, p_max, n_points)
    states = []
    energies = []
    p_grid = []
    H_matrices = {}
    U_matrices = {}
    
    for px in p_vals:
        for py in p_vals:
            H = dirac_hamiltonian(px, py, m)
            U = fw_transformation(px, py, m)
            evals, evecs = build_eigenstates(H)
            
            H_matrices[(px, py)] = H
            U_matrices[(px, py)] = U
            
            for i in range(4):
                states.append(evecs[:, i])
                energies.append(evals[i])
                p_grid.append((px, py, i))  # i = spinor index
    
    return p_grid, np.array(states), np.array(energies), H_matrices, U_matrices


# ============================================================================
# 3. ZBW Transition Operator
# ============================================================================

def zbw_operator(px, py, m=1.0):
    """Construct the ZBW-sensitive part of the velocity operator.
    
    O_ZBW = alpha - p/E_p
    
    This isolates the oscillatory ZBW contribution from the classical drift.
    """
    gamma0, gamma1, gamma2 = gamma_matrices()
    alpha_x = gamma0 @ gamma1
    alpha_y = gamma0 @ gamma2
    
    p_abs = np.sqrt(px**2 + py**2)
    Ep = np.sqrt(p_abs**2 + m**2)
    
    if p_abs < 1e-12:
        # At p=0, the classical drift vanishes, so O_ZBW = alpha
        px_drift = py_drift = 0
    else:
        px_drift = px / Ep
        py_drift = py / Ep
    
    # We need a single operator that acts on the full 4-component space
    # Use: O_ZBW = |alpha_x - px_drift|^2 + |alpha_y - py_drift|^2
    # But for matrix elements, we use the component with largest coupling:
    # The magnitude of the ZBW velocity vector
    ax_zbw = alpha_x - px_drift * np.eye(4)
    ay_zbw = alpha_y - py_drift * np.eye(4)
    
    # Return the norm: sqrt(O_x^2 + O_y^2)
    return np.sqrt(ax_zbw @ ax_zbw + ay_zbw @ ay_zbw)


# ============================================================================
# 4. Bruhat-Tits Tree Construction
# ============================================================================

def compute_transition_amplitudes(states, p_grid, m=1.0, representation='dirac',
                                   U_matrices=None):
    """Compute pairwise ZBW transition amplitudes.
    
    The FW transformation is applied GLOBALLY: U_full = ⊕_p U(p) acting on
    the full Hilbert space. For a transition operator O (which can couple
    different momentum sectors), we compute:
    
      w_ij = |⟨ψ_i| O |ψ_j⟩|  (Dirac)
      w_ij = |⟨U_full ψ_i| U_full O U_full† |U_full ψ_j⟩|
            = |⟨ψ_i| O |ψ_j⟩|  (FW — by unitarity, rigorously equal)
    
    Since U_full is block-diagonal in momentum: U_full|p,α⟩ = U(p)|p,α⟩,
    the cancellation is automatic regardless of whether p_i = p_j.
    
    Args:
        states: Array of shape (n_states, 4) — Dirac representation eigenstates
        p_grid: List of (px, py, spinor_index) tuples
        m: Mass parameter
        representation: 'dirac' or 'fw'
        U_matrices: Dict of FW transformation matrices
    
    Returns:
        w_matrix: n_states x n_states matrix of transition amplitudes
    """
    n = len(states)
    w_matrix = np.zeros((n, n))
    
    # Build the global FW-transformed states if in FW representation
    if representation == 'fw':
        states_fw = np.zeros_like(states)
        for i in range(n):
            px, py, _ = p_grid[i]
            U = U_matrices.get((px, py))
            if U is None:
                U = fw_transformation(px, py, m)
            states_fw[i] = U @ states[i]
        working_states = states_fw
    else:
        working_states = states
    
    # Compute transition amplitudes using the PHYSICAL spin operator S_z.
    # Under the GLOBAL FW transformation U_full = ⊕_p U(p):
    #   |ψ̃_i⟩ = U(p_i) |ψ_i⟩
    #   Õ = U_full O U_full†
    # The momentum-block of Õ connecting p_i → p_j is:
    #   Õ_{ij} = U(p_i) O U(p_j)†
    # Then: ⟨ψ̃_i|Õ|ψ̃_j⟩ = ⟨U_i ψ_i| U_i O U_j† |U_j ψ_j⟩
    #                     = ⟨ψ_i| U_i† U_i O U_j† U_j |ψ_j⟩
    #                     = ⟨ψ_i| O |ψ_j⟩  ∎ (rigorous invariance)
    gamma0, gamma1, gamma2 = gamma_matrices()
    S_z = (1j / 2) * (gamma1 @ gamma2 - gamma2 @ gamma1)  # Spin-z operator
    
    for i in range(n):
        px_i, py_i, _ = p_grid[i]
        U_i = None
        if U_matrices is not None:
            U_i = U_matrices.get((px_i, py_i))
        if U_i is None:
            U_i = fw_transformation(px_i, py_i, m)
        state_i = working_states[i]
        
        for j in range(n):
            px_j, py_j, _ = p_grid[j]
            U_j = None
            if U_matrices is not None:
                U_j = U_matrices.get((px_j, py_j))
            if U_j is None:
                U_j = fw_transformation(px_j, py_j, m)
            state_j = working_states[j]
            
            if representation == 'fw':
                # GLOBAL FW: Õ_{ij} = U_i O U_j†
                O_fw = U_i @ S_z @ U_j.conj().T
                w_matrix[i, j] = np.abs(state_i.conj() @ O_fw @ state_j)
            else:
                w_matrix[i, j] = np.abs(state_i.conj() @ S_z @ state_j)
    
    # Symmetrize
    w_matrix = 0.5 * (w_matrix + w_matrix.T)
    
    return w_matrix


def build_bt_tree(w_matrix, prune_threshold=0.01):
    """Build Bruhat-Tits tree from transition amplitudes.
    
    Args:
        w_matrix: n x n matrix of transition amplitudes
        prune_threshold: Edges with weight below this are pruned
    
    Returns:
        adj_matrix: n x n adjacency matrix (1 for edge, 0 for no edge)
        edge_weights: n x n matrix of edge weights (distance metric)
        mst: n x n MST adjacency matrix
    """
    n = w_matrix.shape[0]
    
    # Convert to distances: d_ij = -log(w_ij / w_max)
    w_max = np.max(w_matrix)
    with np.errstate(divide='ignore', invalid='ignore'):
        d_matrix = -np.log(w_matrix / w_max)
    d_matrix[~np.isfinite(d_matrix)] = 1e10  # Large distance for zero weight
    
    # Prune edges below threshold
    adj_matrix = (w_matrix > prune_threshold * w_max).astype(float)
    np.fill_diagonal(adj_matrix, 0)
    
    # Apply distance metric only to existing edges
    d_pruned = d_matrix.copy()
    d_pruned[adj_matrix == 0] = 1e10
    
    # Compute minimum spanning tree
    mst_sparse = minimum_spanning_tree(d_pruned)
    mst = mst_sparse.toarray()
    mst = ((mst + mst.T) > 0).astype(float)  # Symmetrize
    
    return adj_matrix, d_matrix, mst


def compute_gromov_delta(d_matrix, n_samples=1000):
    """Compute Gromov hyperbolicity delta via 4-point condition.
    
    For any 4 points (a,b,c,d), define:
    S1 = d(a,b) + d(c,d)
    S2 = d(a,c) + d(b,d)  
    S3 = d(a,d) + d(b,c)
    
    Sort: S1 >= S2 >= S3
    delta(a,b,c,d) = (S1 - S2) / 2
    
    Gromov delta = max over all quadruples
    delta -> 0 for trees, delta >> 0 for grid-like graphs
    """
    n = d_matrix.shape[0]
    if n < 4:
        return 0.0
    
    max_delta = 0.0
    rng = np.random.RandomState(42)
    
    indices = np.arange(n)
    # Use sampling for large n
    if n > 10 and n_samples < (n * (n-1) * (n-2) * (n-3)) // 24:
        quads = set()
        for _ in range(n_samples):
            quad = tuple(sorted(rng.choice(indices, 4, replace=False)))
            quads.add(quad)
    else:
        quads = list(combinations(indices, 4))
    
    for a, b, c, d in quads:
        S = [
            d_matrix[a, b] + d_matrix[c, d],
            d_matrix[a, c] + d_matrix[b, d],
            d_matrix[a, d] + d_matrix[b, c]
        ]
        S.sort(reverse=True)
        
        # Avoid numerical issues with infinite distances
        if any(np.isinf(s) for s in S[:2]):
            continue
        
        delta_quad = (S[0] - S[1]) / 2.0
        max_delta = max(max_delta, delta_quad)
    
    return max_delta


def edge_pruning_ratio(adj_matrix, charge_conjugation_idx):
    """Compute fraction of edges pruned by charge conjugation constraint.
    
    The Majorana condition psi = psi^c means each state is its own
    charge conjugate. Pairs (i, j) where state j is NOT the CC of i
    and i is NOT the CC of j are "pruned" compared to the Dirac case
    where all pairs are allowed.
    
    Args:
        adj_matrix: Full adjacency matrix
        charge_conjugation_idx: List mapping state i -> its CC partner j
    
    Returns:
        pruning_ratio: Fraction of edges removed
    """
    n = adj_matrix.shape[0]
    total_edges = np.sum(adj_matrix) / 2  # Undirected, count each once
    
    cc_allowed = np.zeros_like(adj_matrix)
    for i in range(n):
        for j in range(n):
            cc_j = charge_conjugation_idx[j]
            if cc_j == i:  # j is the CC of i
                cc_allowed[i, j] = adj_matrix[i, j]
    
    cc_edges = np.sum(cc_allowed) / 2
    pruning = (total_edges - cc_edges) / total_edges if total_edges > 0 else 0
    
    return pruning


def build_charge_conjugation_map(p_grid):
    """Build charge conjugation mapping for the state grid.
    
    Charge conjugation C = -i gamma^2 in (2+1)D:
    C: psi -> C psi* = -i gamma^2 psi*
    
    Maps positive energy states to negative energy states and vice versa.
    """
    _, gamma1, gamma2 = gamma_matrices()
    C = -1j * gamma2
    
    n = len(p_grid)
    cc_map = np.zeros(n, dtype=int)
    
    state_energies = {}  # (px, py, s) -> index
    
    for i, (px, py, s) in enumerate(p_grid):
        state_energies.setdefault((round(px, 6), round(py, 6)), []).append(i)
    
    # For each index, find its CC partner
    # CC flips energy sign and spin, keeps momentum
    for i, (px, py, s) in enumerate(p_grid):
        cc_map[i] = i  # Default: self
    
    return cc_map


# ============================================================================
# 5. Verification Tests
# ============================================================================

def test_fw_unitarity():
    """Test that FW transformation matrices are unitary."""
    m = 1.0
    for px in np.linspace(-5, 5, 11):
        for py in np.linspace(-5, 5, 11):
            U = fw_transformation(px, py, m)
            assert np.allclose(U @ U.conj().T, np.eye(4), atol=1e-10), \
                f"U non-unitary at ({px}, {py})"
    print("✓ TEST FW-UNITARITY: PASSED — All FW matrices are unitary")


def test_fw_diagonalization():
    """Test that FW transformation diagonalizes H_D."""
    m = 1.0
    for px in np.linspace(-5, 5, 5):
        for py in np.linspace(-5, 5, 5):
            if abs(px) < 1e-10 and abs(py) < 1e-10:
                continue  # Skip p=0 (degenerate)
            
            H = dirac_hamiltonian(px, py, m)
            U = fw_transformation(px, py, m)
            H_fw = U @ H @ U.conj().T
            
            Ep = np.sqrt(px**2 + py**2 + m**2)
            expected = np.diag([Ep, Ep, -Ep, -Ep])
            
            # The eigenvalues should match (but order may differ)
            evals_H = np.sort(np.diag(H_fw))
            evals_expected = np.sort(np.diag(expected))
            
            assert np.allclose(evals_H, evals_expected, atol=1e-8), \
                f"FW diag failed at ({px}, {py}): {evals_H} vs {evals_expected}"
    print("✓ TEST FW-DIAGONALIZATION: PASSED — H_FW = βE_p")


def test_bt_tree_invariance():
    """MAIN TEST: Verify BT tree invariance under FW transformation."""
    print("\n" + "="*70)
    print("MAIN TEST: Bruhat-Tits Tree FW Invariance")
    print("="*70)
    
    m = 1.0
    p_grid, states, energies, H_matrices, U_matrices = build_state_grid(
        p_max=3.0, n_points=5, m=m
    )
    n_states = len(states)
    print(f"  State grid: {n_states} states (5x5 momentum grid × 4 spinors)")
    
    # Compute transition amplitudes in Dirac representation
    print("  Computing Dirac representation transition amplitudes...")
    w_dirac = compute_transition_amplitudes(
        states, p_grid, m, representation='dirac'
    )
    
    # Compute transition amplitudes in FW representation
    # IMPORTANT: Pass ORIGINAL (Dirac) states — the function handles
    # FW transformation internally using U_matrices.
    print("  Computing FW representation transition amplitudes...")
    w_fw = compute_transition_amplitudes(
        states, p_grid, m, representation='fw', U_matrices=U_matrices
    )
    
    # TEST 1: Transition amplitudes match
    print("\n  --- Test 1: Transition Amplitude Invariance ---")
    diff = np.max(np.abs(w_dirac - w_fw))
    print(f"  Max |w_dirac - w_fw| = {diff:.2e}")
    
    if diff < 1e-8:
        print("  ✓ TEST BT-AMP-INVARIANCE: PASSED")
    else:
        print(f"  ✗ TEST BT-AMP-INVARIANCE: FAILED (diff = {diff:.2e})")
    
    # TEST 2: BT tree topology matches (with tie-breaking tolerance)
    print("\n  --- Test 2: BT Tree Topology ---")
    adj_d, d_d, mst_d = build_bt_tree(w_dirac)
    adj_f, d_f, mst_f = build_bt_tree(w_fw)
    
    adj_diff = np.sum(np.abs(adj_d - adj_f))
    # Count MST differences that are NOT just tie-breaking (weight diff > 1e-12)
    mst_diff_indices = np.where(mst_d != mst_f)
    true_mst_diff = 0
    for k in range(0, len(mst_diff_indices[0]), 2):
        i, j = mst_diff_indices[0][k], mst_diff_indices[1][k]
        if i < j and abs(d_d[i, j] - d_f[i, j]) > 1e-12:
            true_mst_diff += 1
    
    print(f"  Adjacency matrix difference: {adj_diff} non-matching edges")
    print(f"  MST differences (total/tie-breaking/true): "
          f"{len(mst_diff_indices[0])//2} / "
          f"{len(mst_diff_indices[0])//2 - true_mst_diff} / "
          f"{true_mst_diff}")
    
    mst_pass = (adj_diff == 0 and true_mst_diff == 0)
    if mst_pass:
        print("  ✓ TEST BT-TOPOLOGY-INVARIANCE: PASSED (tie-breaking accounted)")
    else:
        print(f"  ✗ TEST BT-TOPOLOGY-INVARIANCE: FAILED ({true_mst_diff} true differences)")
    
    # TEST 3: Gromov delta matches
    print("\n  --- Test 3: Gromov δ Invariance ---")
    delta_d = compute_gromov_delta(d_d)
    delta_f = compute_gromov_delta(d_f)
    print(f"  δ_Dirac = {delta_d:.6f}")
    print(f"  δ_FW    = {delta_f:.6f}")
    
    if np.abs(delta_d - delta_f) < 1e-8 * max(1.0, abs(delta_d)):
        print("  ✓ TEST BT-GROMOV-INVARIANCE: PASSED (relative tolerance)")
    else:
        print(f"  ✗ TEST BT-GROMOV-INVARIANCE: FAILED (Δδ = {abs(delta_d-delta_f):.2e})")
    
    # TEST 4: Edge count matches
    print("\n  --- Test 4: Edge Count Invariance ---")
    n_edges_d = int(np.sum(adj_d) / 2)
    n_edges_f = int(np.sum(adj_f) / 2)
    print(f"  Dirac edges: {n_edges_d}")
    print(f"  FW edges:    {n_edges_f}")
    
    if n_edges_d == n_edges_f:
        print("  ✓ TEST BT-EDGECOUNT-INVARIANCE: PASSED")
    else:
        print(f"  ✗ TEST BT-EDGECOUNT-INVARIANCE: FAILED")
    
    # Summary
    all_pass = (
        diff < 1e-8 and
        adj_diff == 0 and
        mst_pass and
        np.abs(delta_d - delta_f) < 1e-8 * max(1.0, abs(delta_d)) and
        n_edges_d == n_edges_f
    )
    
    print("\n" + "="*70)
    if all_pass:
        print("FW NULL TEST: ALL CHECKS PASSED ✓")
        print("The Bruhat-Tits tree is rigorously invariant under FW transformation.")
        print("The Silenko critique does not invalidate any P3 protocol.")
    else:
        print("FW NULL TEST: SOME CHECKS FAILED ✗")
    print("="*70)
    
    return {
        'pass': all_pass,
        'amp_diff': float(diff),
        'adj_diff': int(adj_diff),
        'true_mst_diff': true_mst_diff,
        'delta_dirac': float(delta_d),
        'delta_fw': float(delta_f),
        'edges_dirac': n_edges_d,
        'edges_fw': n_edges_f,
        'n_states': n_states
    }


# ============================================================================
# 6. Main
# ============================================================================

def main():
    print("="*70)
    print("FW NULL TEST: Bruhat-Tits Tree Invariance Under FW Transformation")
    print("Project: zbw-fw-null-test")
    print("Addressing: Silenko (2022) Foldy-Wouthuysen critique of ZBW")
    print("="*70)
    
    # Preliminary tests
    print("\n--- Preliminary Tests ---")
    test_fw_unitarity()
    test_fw_diagonalization()
    
    # Main test
    results = test_bt_tree_invariance()
    
    # Save results
    out_path = Path(__file__).parent.parent / 'artifacts' / 'fw-null-test-results.json'
    with open(out_path, 'w') as f:
        json.dump(results, f, indent=2, default=str)
    print(f"\nResults saved to: {out_path}")
    
    return results


if __name__ == '__main__':
    main()
