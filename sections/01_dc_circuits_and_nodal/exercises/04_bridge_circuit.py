r"""Exercise 04 — End-to-end: solve a Wheatstone bridge.

This exercise exercises the full pipeline you built in 01-03. Copy your three
working functions into the slots below, then add a `study_bridge()` function
that ties them together.

Network (Wheatstone bridge):

         (1)
        /   \
      R1     R3
      /       \
    (2) --R5-- (3)
      \       /
      R2     R4
        \   /
         (0)

Inject 1 A into node 1. Node 0 is the reference.

For the BALANCED case (R1=R2=R3=R4=R5=1 ohm):
  - By symmetry, V_2 = V_3.
  - With V_2 = V_3 no current flows through R5, so the bridge collapses to two
    parallel 2-ohm legs (1+1) carrying 0.5 A each.
  - V_1 = 1 V, V_2 = V_3 = 0.5 V.

Run:
    uv run pytest sections/01_dc_circuits_and_nodal/exercises/04_bridge_circuit.py -v
"""

from __future__ import annotations

import numpy as np
import pytest

Branch = tuple[int, int, float]

BALANCED_BRIDGE: list[Branch] = [
    (1, 2, 1.0),  # R1
    (2, 0, 1.0),  # R2
    (1, 3, 1.0),  # R3
    (3, 0, 1.0),  # R4
    (2, 3, 1.0),  # R5
]

UNBALANCED_BRIDGE: list[Branch] = [
    (1, 2, 1.0),
    (2, 0, 2.0),
    (1, 3, 2.0),
    (3, 0, 1.0),
    (2, 3, 5.0),
]


# ============================================================================
# YOUR IMPLEMENTATIONS — paste in your working code from exercises 01-03.
# ============================================================================

def build_conductance_matrix(
    branches: list[Branch], n_nodes: int, ref: int
) -> np.ndarray:
    """Return the reduced (n_nodes - 1) x (n_nodes - 1) conductance matrix.

    The row/column corresponding to `ref` is removed; remaining rows/cols
    are in ascending node order.
    """
    G = np.zeros((n_nodes, n_nodes))


    for from_node, to_node, resistance in branches:
        S = 1 / resistance
        G[from_node][from_node] += S
        G[to_node][to_node] += S
        G[from_node][to_node] -= S
        G[to_node][from_node] -= S
    
    G = np.delete(G, ref, axis=0)
    G = np.delete(G, ref, axis=1)

    return G

def solve(G: np.ndarray, i_inj: np.ndarray) -> np.ndarray:
    """Solve G v = i_inj and return the reduced voltage vector v."""
    v = np.linalg.solve(G, i_inj)
    return v

def solve_full(
    G_reduced: np.ndarray,
    i_reduced: np.ndarray,
    ref: int,
    n_nodes: int,
) -> np.ndarray:
    """Same as solve() but return the FULL n_nodes-vector with V[ref] = 0 inserted."""

    v_red = solve(G_reduced, i_reduced)
    v = np.insert(v_red, ref, 0) 
    return v


def verify_kcl(
    branches: list[Branch],
    voltages: np.ndarray,
    i_inj: np.ndarray,
    tol: float = 1e-9,
) -> bool:
    """Return True iff KCL holds at every node within tolerance."""
    passing = True
    for n in range(len(voltages)):
        print(f'Assessing node {n}')
        v_n = voltages[n]
        i_inj_n = i_inj[n]
        i_tot = 0 # Currents +ve = into node
        i_tot += i_inj_n
        print(f"\tInjected current = {i_inj_n}")
        for from_node, to_node, resistance_ohms in branches:
            V_from = voltages[from_node]
            V_to = voltages[to_node]

            if to_node == n:
                i = (V_from - V_to) / resistance_ohms
                i_tot += i

            elif from_node == n:
                i = (V_from - V_to) / resistance_ohms
                i_tot -= i


        if i_tot <= tol:
            pass
        else:
            passing = False
            print(f"Kirchoff violated at node {n}")
    
    return passing


# ============================================================================
# NEW: tie them together.
# ============================================================================

def study_bridge(
    branches: list[Branch],
    injection_at_node_1: float = 1.0,
    n_nodes: int = 4,
    ref: int = 0,
) -> np.ndarray:
    """Run a complete DC study on a 4-node network.

    1. Build the reduced conductance matrix.
    2. Form the reduced injection vector (only node 1 has external current here).
    3. Solve for the voltages.
    4. Return the FULL voltage vector of length n_nodes (V[ref] = 0).

    You do NOT need to call verify_kcl inside here — the tests will do that.
    """

    G = build_conductance_matrix(branches, n_nodes, ref)
    i_full = np.zeros(n_nodes)
    i_full[1] = injection_at_node_1
    i_reduced = np.delete(i_full, ref)

    v = solve_full(
        G,
        i_reduced,
        ref,
        n_nodes
    )

    return v


# ============================================================================
# TESTS
# ============================================================================

def test_balanced_bridge_gives_expected_voltages():
    V = study_bridge(BALANCED_BRIDGE)
    # V_0 = 0 (reference), V_1 = 1, V_2 = V_3 = 0.5
    assert np.allclose(V, [0.0, 1.0, 0.5, 0.5])


def test_balanced_bridge_symmetry():
    V = study_bridge(BALANCED_BRIDGE)
    assert np.isclose(V[2], V[3])  # symmetric arms => equal midpoint voltages


def test_balanced_bridge_kcl_holds():
    V = study_bridge(BALANCED_BRIDGE)
    # Injections: +1A at node 1; source returns -1A at node 0; nothing at 2, 3.
    i_inj = np.array([-1.0, 1.0, 0.0, 0.0])
    assert verify_kcl(BALANCED_BRIDGE, V, i_inj) is True


def test_unbalanced_bridge_symmetry_broken():
    V = study_bridge(UNBALANCED_BRIDGE)
    assert not np.isclose(V[2], V[3], atol=1e-3)


def test_unbalanced_bridge_kcl_holds():
    V = study_bridge(UNBALANCED_BRIDGE)
    i_inj = np.array([-1.0, 1.0, 0.0, 0.0])
    assert verify_kcl(UNBALANCED_BRIDGE, V, i_inj) is True


def test_unbalanced_bridge_matches_direct_numpy_solve():
    # Independent check: solve the same system directly with numpy and verify
    # your study_bridge output agrees with it.
    G_a, G_c, G_b, G_d, G_e = 1 / 1, 1 / 2, 1 / 2, 1 / 1, 1 / 5  # R1, R2, R3, R4, R5
    # Reduced G (ref=0), nodes 1, 2, 3:
    G = np.array([
        [G_a + G_b,    -G_a,             -G_b],
        [-G_a,          G_a + G_c + G_e, -G_e],
        [-G_b,         -G_e,              G_b + G_d + G_e],
    ])
    i = np.array([1.0, 0.0, 0.0])
    v_ref = np.linalg.solve(G, i)
    V_full_expected = np.concatenate([[0.0], v_ref])
    V_full_actual = study_bridge(UNBALANCED_BRIDGE)
    assert np.allclose(V_full_actual, V_full_expected)


# ============================================================================
# OPTIONAL VISUALISATION — run this file directly to see the network.
# ============================================================================

def visualise():
    """Plot the balanced bridge with its solved voltages.

    Run `python sections/01_dc_circuits_and_nodal/exercises/04_bridge_circuit.py
    --visualise` (or call this from a REPL). Requires solve to be implemented.
    """
    import sys
    from pathlib import Path
    sys.path.insert(0, str(Path(__file__).resolve().parents[3]))
    import helpers

    V = study_bridge(BALANCED_BRIDGE)
    helpers.plot_network(
        BALANCED_BRIDGE, voltages=V,
        i_inj=np.array([-1.0, 1.0, 0.0, 0.0]),
        title="Balanced Wheatstone bridge, 1 A injection",
    )
    helpers.plot_voltage_profile(V, title="Node voltages")
    helpers.show()


if __name__ == "__main__":
    import sys
    if "--visualise" in sys.argv:
        visualise()
    else:
        pytest.main([__file__, "-v"])
