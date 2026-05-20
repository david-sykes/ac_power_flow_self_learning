"""Exercise 05 (optional) — Verify your solver against SPICE.

This is a sanity check: solve the unbalanced Wheatstone bridge with PySpice
(which wraps the ngspice solver) and confirm your node voltages from exercise 04
agree to high precision.

Why this is worth doing
-----------------------
SPICE is itself a numerical nodal solver — the exact same maths you implemented,
just hardened over four decades. Seeing your hand-rolled answers match SPICE
within 1e-6 is a satisfying validation that the underlying physics and your
linear-algebra setup are correct.

Prerequisites
-------------
    brew install ngspice
    uv sync --extra spice

If PySpice isn't importable, the test below auto-skips.

Run:
    uv run pytest sections/01_dc_circuits_and_nodal/exercises/05_compare_with_spice.py -v
"""

from __future__ import annotations

import numpy as np
from PySpice.Spice.Netlist import Circuit
from PySpice.Unit import u_V, u_Ohm
import pytest

# Reuse the bridge definition from exercise 04.
UNBALANCED_BRIDGE = [
    (1, 2, 1.0),
    (2, 0, 2.0),
    (1, 3, 2.0),
    (3, 0, 1.0),
    (2, 3, 5.0),
]


# ============================================================================
# YOUR IMPLEMENTATIONS — paste in from exercises 01, 02, 04.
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
# SPICE SIDE — you implement this.
# ============================================================================

def solve_with_spice(branches: list[tuple[int, int, float]], injection_at_node_1: float = 1.0) -> np.ndarray:
    """Build the same 4-node network in PySpice, run a .op (operating-point)
    analysis, and return the full voltage vector [V_0, V_1, V_2, V_3].

    Hints
    -----
    - Import: `from PySpice.Spice.Netlist import Circuit`
    - PySpice uses 0 as ground automatically. Map your node n to SPICE node `f"n{n}"`.
    - Add resistors with `circuit.R("name", node_a, node_b, R@u_Ohm)` (the u_Ohm
      helper comes from `PySpice.Unit`).
    - Add the current source with `circuit.I("src", "0", "n1", injection_at_node_1@u_A)`.
      Note SPICE's I-source convention: positive current flows from the first node
      to the second (so '0' -> 'n1' means current enters node 1, which is what we want).
    - Run `simulator = circuit.simulator()`, then `analysis = simulator.operating_point()`.
    - Read `analysis["n1"]` (or `analysis.nodes["n1"]`) to get the voltage at node 1.
      Cast to float with `float(analysis["n1"])`.
    """
    n_nodes = max(max(a, b) for a, b, _ in branches) + 1

    c = Circuit('bridge')
    c.I('src', c.gnd, 1, injection_at_node_1)
    for i, (a, b, r) in enumerate(branches):
        c.R(i, a, b, r@u_Ohm)

    result = c.simulator().operating_point()
    V_spice = np.zeros(n_nodes)
    for n in range(1, n_nodes):
        V_spice[n] = float(result[str(n)][0])
    return V_spice


# ============================================================================
# TESTS
# ============================================================================

PySpice = pytest.importorskip(
    "PySpice",
    reason="PySpice not installed. Run: brew install ngspice && uv sync --extra spice",
)


def test_unbalanced_bridge_matches_spice():
    V_ours = study_bridge(UNBALANCED_BRIDGE)
    V_spice = solve_with_spice(UNBALANCED_BRIDGE, injection_at_node_1=1.0)
    assert V_ours.shape == V_spice.shape == (4,)
    assert np.allclose(V_ours, V_spice, atol=1e-6)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
