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

def build_conductance_matrix(branches, n_nodes, ref):
    """From exercise 01."""
    raise NotImplementedError("Paste your working implementation.")


def solve(G, i_inj):
    """From exercise 02."""
    raise NotImplementedError("Paste your working implementation.")


def solve_full(G_reduced, i_reduced, ref, n_nodes):
    """From exercise 02."""
    raise NotImplementedError("Paste your working implementation.")


def study_bridge(branches, injection_at_node_1=1.0, n_nodes=4, ref=0):
    """From exercise 04."""
    raise NotImplementedError("Paste your working implementation.")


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
    raise NotImplementedError("Implement using PySpice — see hints above.")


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
