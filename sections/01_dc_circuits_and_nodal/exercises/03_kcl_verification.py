"""Exercise 03 — Verify Kirchhoff's Current Law at every node.

Read concepts.md section 2 before starting.

TASK
----
Implement `verify_kcl(branches, voltages, i_inj, tol=1e-9)`. For each node n
in 0..n_nodes-1, compute the sum of currents *leaving* the node via its branches
and check that it equals the external injection at that node, within `tol`.

For a branch (i, j, R) the current leaving node i toward node j is

    I_{i->j} = (V_i - V_j) / R

That same branch contributes current leaving node j toward node i:

    I_{j->i} = (V_j - V_i) / R   (just the negative)

So when summing for node n, look at every branch that touches n and add the
appropriate signed current.

`voltages` and `i_inj` are FULL vectors of length n_nodes (the reference node
appears at its index — its voltage is 0 and its injection is whatever balances
the rest of the network).

Return True if KCL holds at every node within `tol`, False otherwise.

Run:
    uv run pytest sections/01_dc_circuits_and_nodal/exercises/03_kcl_verification.py -v
"""

from __future__ import annotations

import numpy as np
import pytest

Branch = tuple[int, int, float]


# ============================================================================
# YOUR IMPLEMENTATION
# ============================================================================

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
                print(f"\tFrom {from_node} at {V_from}V to {to_node} at {V_to}V - current = {i}")

            elif from_node == n:
                i = (V_from - V_to) / resistance_ohms
                i_tot -= i

                print(f"\tFrom {from_node} at {V_from}V to {to_node} at {V_to}V - current = {i}")

        if i_tot <= tol:
            pass
        else:
            passing = False
            print(f"Kirchoff violated at node {n}")
    
    return passing
    




# ============================================================================
# TESTS
# ============================================================================

def test_two_node_correct_solution():
    # Branch (0,1,R=2). 1A injected at node 1, -1A "injected" at node 0 (current
    # source returns 1A there). Solution: V = [0, 2]. KCL must hold.
    branches = [(0, 1, 2.0)]
    voltages = np.array([0.0, 2.0])
    i_inj = np.array([-1.0, 1.0])
    assert verify_kcl(branches, voltages, i_inj) is True


def test_two_node_wrong_solution():
    # Same network but a perturbed voltage. KCL must fail.
    branches = [(0, 1, 2.0)]
    voltages = np.array([0.0, 1.5])   # wrong (should be 2.0)
    i_inj = np.array([-1.0, 1.0])
    assert verify_kcl(branches, voltages, i_inj) is False


def test_three_node_series_parallel_correct():
    # Worked example from concepts.md section 6.
    branches = [(0, 1, 1.0), (1, 2, 2.0), (0, 2, 4.0)]
    voltages = np.array([0.0, 6 / 7, 4 / 7])
    # Injection: +1A at node 1 from external source; the source pulls -1A at node 0.
    # No external injection at node 2.
    i_inj = np.array([-1.0, 1.0, 0.0])
    assert verify_kcl(branches, voltages, i_inj) is True


def test_three_node_wrong_injection_at_one_node():
    # Correct voltages but injection vector claims +0.5A at node 2 — KCL must fail.
    branches = [(0, 1, 1.0), (1, 2, 2.0), (0, 2, 4.0)]
    voltages = np.array([0.0, 6 / 7, 4 / 7])
    i_inj = np.array([-1.0, 1.0, 0.5])
    assert verify_kcl(branches, voltages, i_inj) is False


def test_tolerance_is_respected():
    # Voltages off by less than tol — should still pass.
    branches = [(0, 1, 2.0)]
    voltages = np.array([0.0, 2.0 + 1e-12])
    i_inj = np.array([-1.0, 1.0])
    assert verify_kcl(branches, voltages, i_inj, tol=1e-9) is True
    # Voltages off by more than tol — should fail.
    voltages = np.array([0.0, 2.0 + 1e-6])
    assert verify_kcl(branches, voltages, i_inj, tol=1e-9) is False


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
