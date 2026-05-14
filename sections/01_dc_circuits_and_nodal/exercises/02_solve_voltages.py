"""Exercise 02 — Solve for node voltages.

Read concepts.md section 5 before starting.

TASK
----
Implement `solve(G, i_inj)` which takes the reduced conductance matrix and the
reduced current-injection vector, and returns the reduced voltage vector by
solving the linear system

    G v = i_inj

Then implement `solve_full(G_reduced, i_reduced, ref, n_nodes)` which inserts
a zero at position `ref` so the returned vector has length `n_nodes` — the
full set of node voltages including the reference.

Use `numpy.linalg.solve` rather than `numpy.linalg.inv`. It uses LU decomposition
and is both faster and more numerically stable.

Run:
    uv run pytest sections/01_dc_circuits_and_nodal/exercises/02_solve_voltages.py -v
"""

from __future__ import annotations

import numpy as np
import pytest


# ============================================================================
# YOUR IMPLEMENTATION
# ============================================================================

def solve(G: np.ndarray, i_inj: np.ndarray) -> np.ndarray:
    """Solve G v = i_inj and return the reduced voltage vector v."""
    raise NotImplementedError("Implement me — use numpy.linalg.solve.")


def solve_full(
    G_reduced: np.ndarray,
    i_reduced: np.ndarray,
    ref: int,
    n_nodes: int,
) -> np.ndarray:
    """Same as solve() but return the FULL n_nodes-vector with V[ref] = 0 inserted."""
    raise NotImplementedError("Implement me — call solve() and reinsert the zero.")


# ============================================================================
# TESTS
# ============================================================================

def test_two_node_solve():
    # G = [[0.5]], i = [1]. Hand answer: v = [2].
    G = np.array([[0.5]])
    i = np.array([1.0])
    v = solve(G, i)
    assert np.allclose(v, [2.0])


def test_three_node_series_parallel_solve():
    # From concepts.md section 6: G = [[1.5,-0.5],[-0.5,0.75]], i = [1, 0].
    # Hand answer: v = [6/7, 4/7].
    G = np.array([[1.5, -0.5], [-0.5, 0.75]])
    i = np.array([1.0, 0.0])
    v = solve(G, i)
    assert np.allclose(v, [6 / 7, 4 / 7])


def test_solve_matches_numpy_for_random_pd_system():
    # Build a random symmetric positive-definite matrix and verify our solve
    # agrees with numpy's reference solver to machine precision.
    rng = np.random.default_rng(seed=0)
    A = rng.standard_normal((5, 5))
    G = A @ A.T + 5 * np.eye(5)  # guaranteed positive definite
    i = rng.standard_normal(5)
    v_ours = solve(G, i)
    v_ref = np.linalg.solve(G, i)
    assert np.allclose(v_ours, v_ref)


def test_solve_full_reinserts_ref_zero():
    # Reduced G/i for the 3-node example, ref=0. Full v should be [0, 6/7, 4/7].
    G = np.array([[1.5, -0.5], [-0.5, 0.75]])
    i = np.array([1.0, 0.0])
    v_full = solve_full(G, i, ref=0, n_nodes=3)
    assert v_full.shape == (3,)
    assert np.allclose(v_full, [0.0, 6 / 7, 4 / 7])


def test_solve_full_with_non_zero_ref():
    # If ref were node 1 (just to check insertion logic), the zero goes at index 1.
    G = np.array([[1.0]])
    i = np.array([2.0])
    v_full = solve_full(G, i, ref=1, n_nodes=2)
    # Reduced has one entry = 2/1 = 2; that maps to the *non-ref* node, which
    # is node 0 since ref=1. So expect v_full = [2, 0].
    assert np.allclose(v_full, [2.0, 0.0])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
