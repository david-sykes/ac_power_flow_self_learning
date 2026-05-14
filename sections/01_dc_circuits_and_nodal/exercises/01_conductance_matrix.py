"""Exercise 01 — Build the conductance matrix.

Read concepts.md sections 3 and 4 before starting.

TASK
----
Implement `build_conductance_matrix(branches, n_nodes, ref)` which returns the
**reduced** (n-1) x (n-1) conductance matrix for a resistive DC network.

A "branch" is a (from_node, to_node, resistance) tuple. A network has `n_nodes`
nodes labelled 0..n_nodes-1; one of them, `ref`, is the reference (its voltage
is fixed at 0 and its row/column gets removed from the matrix).

Build the full G first, then delete the ref row and column. Rule:

    G_full[n][n] = + sum of conductances of all branches at node n
    G_full[n][k] = - conductance of the branch between n and k   (0 if no branch)

where conductance = 1 / resistance.

The matrix should be symmetric. Branches may be given in either direction
((i, j, R) is the same as (j, i, R)). Multiple branches between the same pair
of nodes should be combined (their conductances sum).

Run:
    uv run pytest sections/01_dc_circuits_and_nodal/exercises/01_conductance_matrix.py -v
"""

from __future__ import annotations

import numpy as np
import pytest

Branch = tuple[int, int, float]  # (from_node, to_node, resistance_ohms)


# ============================================================================
# YOUR IMPLEMENTATION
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




# ============================================================================
# TESTS
# ============================================================================

def test_two_node_single_resistor():
    # One 2-ohm resistor between node 0 (ref) and node 1.
    # Reduced G is 1x1 with G_11 = 1/2 = 0.5.
    G = build_conductance_matrix([(0, 1, 2.0)], n_nodes=2, ref=0)
    assert G.shape == (1, 1)
    assert np.allclose(G, [[0.5]])


def test_three_node_series_parallel():
    # The worked example from concepts.md section 6.
    branches = [
        (0, 1, 1.0),   # G_a = 1
        (1, 2, 2.0),   # G_b = 0.5
        (0, 2, 4.0),   # G_c = 0.25
    ]
    G = build_conductance_matrix(branches, n_nodes=3, ref=0)
    expected = np.array([
        [1.5, -0.5],
        [-0.5, 0.75],
    ])
    assert G.shape == (2, 2)
    assert np.allclose(G, expected)


def test_four_node_network():
    # Nodes 0..3. Branches: (0,1,1), (1,2,1), (2,3,1), (1,3,2).
    branches = [
        (0, 1, 1.0),
        (1, 2, 1.0),
        (2, 3, 1.0),
        (1, 3, 2.0),
    ]
    G = build_conductance_matrix(branches, n_nodes=4, ref=0)
    expected = np.array([
        [2.5, -1.0, -0.5],
        [-1.0, 2.0, -1.0],
        [-0.5, -1.0, 1.5],
    ])
    assert G.shape == (3, 3)
    assert np.allclose(G, expected)


def test_different_reference_node():
    # Same 4-node network as above, but reference = node 1.
    # Rows/cols for nodes {0, 2, 3} should remain.
    branches = [
        (0, 1, 1.0),
        (1, 2, 1.0),
        (2, 3, 1.0),
        (1, 3, 2.0),
    ]
    G = build_conductance_matrix(branches, n_nodes=4, ref=1)
    expected = np.array([
        [1.0, 0.0, 0.0],
        [0.0, 2.0, -1.0],
        [0.0, -1.0, 1.5],
    ])
    assert G.shape == (3, 3)
    assert np.allclose(G, expected)


def test_matrix_is_symmetric():
    branches = [(0, 1, 1.0), (1, 2, 2.0), (0, 2, 4.0), (2, 3, 0.5)]
    G = build_conductance_matrix(branches, n_nodes=4, ref=0)
    assert np.allclose(G, G.T)


def test_branch_direction_does_not_matter():
    # (i, j, R) and (j, i, R) should produce the same matrix.
    G1 = build_conductance_matrix([(0, 1, 2.0), (1, 2, 4.0)], n_nodes=3, ref=0)
    G2 = build_conductance_matrix([(1, 0, 2.0), (2, 1, 4.0)], n_nodes=3, ref=0)
    assert np.allclose(G1, G2)


def test_parallel_branches_combine():
    # Two 2-ohm resistors in parallel between nodes 0 and 1 = effective 1 ohm
    # = conductance 1 S. Reduced G should be [[1.0]].
    G = build_conductance_matrix([(0, 1, 2.0), (0, 1, 2.0)], n_nodes=2, ref=0)
    assert np.allclose(G, [[1.0]])


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
