# Section 01 — DC Circuits & Nodal Analysis

> **Why this comes first, before any AC theory.** The entire AC power flow problem is *nodal analysis with a nonlinear right-hand side*. If you can build a DC nodal solver today, then in section 7 the AC version is "the same code, but $G$ becomes $Y$ and currents become complex." Spending time now on the linear-algebra bookkeeping pays back across the rest of the course.

---

## 1. Ohm's law and sign conventions

For a resistor with resistance $R$ (in ohms, $\Omega$) connecting two nodes, the current $I$ flowing through it and the voltage drop $V$ across it are related by:

$$V = IR$$

We'll use the **passive sign convention**: if we declare a current direction $i \to j$ through a resistor, then the current is

$$I_{ij} = \frac{V_i - V_j}{R}$$

— positive when $V_i > V_j$, i.e. current flows from high voltage to low. If we'd guessed the wrong direction, the value just comes out negative; the math is unaffected.

## 2. Kirchhoff's laws

**KCL (Current Law):** at any node, current in = current out. Charge doesn't pile up. Equivalently:

$$\sum_{\text{branches at node } n} I_{n \to k} = i_n^{\text{inj}}$$

where $i_n^{\text{inj}}$ is the external current injected into node $n$ (from a source, say).

**KVL (Voltage Law):** around any closed loop, the algebraic sum of voltage drops is zero. Energy is conserved.

KCL gets you nodal analysis. KVL gets you mesh analysis. Power systems uses nodal, so we'll focus there.

## 3. Conductance: why we work with $G$, not $R$

Define **conductance** $G = 1/R$ (units: siemens, $S$). Then Ohm's law for a branch becomes:

$$I_{ij} = G_{ij}(V_i - V_j)$$

This is linear in the *voltages*, with conductance as the coefficient. That's the magic — when we stack KCL equations at every node, we get a linear system in the voltages, with conductances forming the matrix.

If you tried to write the same equations in terms of $R$, you'd get rational expressions — much messier.

## 4. From KCL equations to the matrix system $\mathbf{G}\mathbf{v} = \mathbf{i}$

We're going to do this in four explicit steps, on the same 3-node triangle used in §6:

- branches with conductances $G_a$ (between nodes 0–1), $G_b$ (between 1–2), $G_c$ (between 0–2);
- external current injections $i_0, i_1, i_2$ at each node;
- unknown node voltages $V_0, V_1, V_2$.

### Step 1 — Write KCL at every node

At each node, "current leaving the node through resistors = current injected from outside." Plug in Ohm's law $I_{n \to k} = G_{nk}(V_n - V_k)$ for each branch:

$$
\begin{aligned}
\text{Node 0:}\quad & G_a(V_0 - V_1) + G_c(V_0 - V_2) = i_0 \\
\text{Node 1:}\quad & G_a(V_1 - V_0) + G_b(V_1 - V_2) = i_1 \\
\text{Node 2:}\quad & G_b(V_2 - V_1) + G_c(V_2 - V_0) = i_2
\end{aligned}
$$

Three scalar equations, three unknown voltages. Each equation is *linear* in the voltages — that's the whole point of working in $G$ rather than $R$.

### Step 2 — Collect like terms

Expand each equation and group by which voltage it multiplies:

$$
\begin{aligned}
\text{Node 0:}\quad & (G_a + G_c)\,V_0 \;+\; (-G_a)\,V_1 \;+\; (-G_c)\,V_2 = i_0 \\
\text{Node 1:}\quad & (-G_a)\,V_0 \;+\; (G_a + G_b)\,V_1 \;+\; (-G_b)\,V_2 = i_1 \\
\text{Node 2:}\quad & (-G_c)\,V_0 \;+\; (-G_b)\,V_1 \;+\; (G_b + G_c)\,V_2 = i_2
\end{aligned}
$$

Now each equation is in *standard linear-system form*:
$(\text{coeff on }V_0)\,V_0 + (\text{coeff on }V_1)\,V_1 + (\text{coeff on }V_2)\,V_2 = \text{RHS}.$

### Step 3 — Repackage as a matrix equation

A system of linear equations $\mathbf{A}\mathbf{x} = \mathbf{b}$ is just bookkeeping: row $n$ of $\mathbf{A}$ holds the coefficients of equation $n$, column $k$ holds the coefficient of $x_k$ everywhere it appears, $\mathbf{x}$ holds the unknowns, $\mathbf{b}$ holds the right-hand sides.

Apply that here. The coefficient table from Step 2 is:

| | coeff of $V_0$ | coeff of $V_1$ | coeff of $V_2$ | RHS |
|---|---|---|---|---|
| KCL at node 0 | $G_a + G_c$ | $-G_a$ | $-G_c$ | $i_0$ |
| KCL at node 1 | $-G_a$ | $G_a + G_b$ | $-G_b$ | $i_1$ |
| KCL at node 2 | $-G_c$ | $-G_b$ | $G_b + G_c$ | $i_2$ |

Lift that table into matrix–vector form:

$$
\underbrace{\begin{bmatrix}
G_a + G_c & -G_a & -G_c \\
-G_a & G_a + G_b & -G_b \\
-G_c & -G_b & G_b + G_c
\end{bmatrix}}_{\displaystyle \mathbf{G}}
\;
\underbrace{\begin{bmatrix} V_0 \\ V_1 \\ V_2 \end{bmatrix}}_{\displaystyle \mathbf{v}}
=
\underbrace{\begin{bmatrix} i_0 \\ i_1 \\ i_2 \end{bmatrix}}_{\displaystyle \mathbf{i}}
$$

**What each row means.** Row $n$ of $\mathbf{G}\mathbf{v} = \mathbf{i}$ is literally the KCL equation at node $n$, just written differently. Multiplying row 0 of $\mathbf{G}$ into $\mathbf{v}$ gives

$$(G_a + G_c)\,V_0 + (-G_a)\,V_1 + (-G_c)\,V_2 = i_0,$$

which is exactly the node-0 equation from Step 2. Row 1 reproduces the node-1 equation. Row 2 reproduces the node-2 equation. The matrix isn't introducing new physics — it's the same three equations stacked vertically, with the voltages factored out into a shared vector.

**What each column means.** Column $k$ collects everywhere $V_k$ shows up across all the KCL equations. $V_1$, for instance, appears in node 0's equation (with coefficient $-G_a$), node 1's equation (with coefficient $G_a + G_b$), and node 2's equation (with coefficient $-G_b$) — those are exactly the entries of column 1.

### Step 4 — Pin down the reference

Notice the rows of $\mathbf{G}$ sum to zero — and the columns too. That means $\mathbf{G}$ is singular: there are really only $n-1$ independent equations. That's not a mistake; it's physics. KCL alone fixes the voltage *differences* between nodes, not the absolute level. Add $5\,V$ to every node and all the branch currents — which depend only on $V_n - V_k$ — are unchanged. Without a reference, infinitely many voltage vectors satisfy the same KCL.

So we pin one node down. Pick node 0 as the **reference** and declare $V_0 = 0$. Two consequences:

1. $V_0$ is no longer an unknown → drop column 0 of $\mathbf{G}$.
2. The KCL equation at node 0 becomes redundant (the others now determine everything) → drop row 0 of $\mathbf{G}$ and entry 0 of $\mathbf{i}$.

That leaves the reduced $(n-1) \times (n-1)$ system you actually solve:

$$
\begin{bmatrix}
G_a + G_b & -G_b \\
-G_b & G_b + G_c
\end{bmatrix}
\begin{bmatrix} V_1 \\ V_2 \end{bmatrix}
=
\begin{bmatrix} i_1 \\ i_2 \end{bmatrix}
$$

Row 1 here is "KCL at node 1, with $V_0 = 0$ already substituted in." Row 2 is the same for node 2.

### General form

For a network with $n$ nodes, the procedure above gives an $n \times n$ singular matrix $\mathbf{G}_\text{full}$ whose row $n$ encodes KCL at node $n$. The generic per-row formula (which you can read off Step 2) is:

$$\underbrace{\left(\sum_{k \neq n} G_{nk}\right)}_{\text{diagonal } G_{nn}} V_n \;+\; \sum_{k \neq n} \underbrace{(-G_{nk})}_{\text{off-diagonal}} V_k = i_n^{\text{inj}}.$$

After deleting the reference row/column you get the reduced $(n-1) \times (n-1)$ system $\mathbf{G}\mathbf{v} = \mathbf{i}$.

### How to build $\mathbf{G}$ by inspection

This is the punchline of the section. **$\mathbf{G}$ is *one* matrix for the *whole network*** — not one per node. It is $n \times n$ where $n$ is the number of nodes. Row $n$ encodes KCL at node $n$; column $k$ tells you how node $k$'s voltage influences that equation.

Two equivalent recipes for filling it in:

**Recipe A — by inspection, entry by entry:**

- **Diagonal element $G_{nn}$** = sum of conductances of all branches connected to node $n$.
- **Off-diagonal element $G_{nk}$ (for $n \ne k$)** = *negative* of the conductance between node $n$ and node $k$. (If they aren't directly connected, $G_{nk} = 0$.)

**Recipe B — branch stamping (this is what code does):**

Start with $\mathbf{G} = \mathbf{0}$. For each branch with conductance $g$ between nodes $a$ and $b$, add four contributions:

$$
G_{aa} \mathrel{+}= g, \qquad
G_{bb} \mathrel{+}= g, \qquad
G_{ab} \mathrel{-}= g, \qquad
G_{ba} \mathrel{-}= g.
$$

Walking through every branch once gives you the full matrix. This is exactly how `numpy` / power-system software builds $\mathbf{Y}_\text{bus}$.

Then **delete the row and column** corresponding to the reference node. You're left with the reduced $\mathbf{G}$.

The matrix $\mathbf{G}$ is symmetric (because $G_{nk} = G_{kn}$ — a resistor doesn't know which direction the current flows) and, for a connected network, positive definite (so it's invertible).

## 5. Solving the system

Once $\mathbf{G}$ and $\mathbf{i}$ are built:

$$\mathbf{v} = \mathbf{G}^{-1} \mathbf{i}$$

In practice you never actually invert — you do `numpy.linalg.solve(G, i)`, which uses LU decomposition. Same answer, more numerically stable and faster.

To get back to *all* node voltages including the reference, insert a zero at the reference position.

## 6. Worked example — 3-node series-parallel

Three nodes: $0, 1, 2$. Branches:

- Between 0 and 1: $R = 1\,\Omega$, so $G_a = 1\,S$
- Between 1 and 2: $R = 2\,\Omega$, so $G_b = 0.5\,S$
- Between 0 and 2: $R = 4\,\Omega$, so $G_c = 0.25\,S$

Current source injects $1\,A$ into node 1. Node 0 is the reference.

```
                       1 A
                        │
                        ▼
                     (Node 1)
                     ╱       ╲
                    ╱         ╲
              Gₐ=1 S         G_b=0.5 S
              (1 Ω)           (2 Ω)
                  ╱             ╲
                 ╱               ╲
            (Node 0)─── G_c=0.25 S ───(Node 2)
                │           (4 Ω)
               ═══
            reference
            (V₀ = 0)
```

### Building $\mathbf{G}$ by branch stamping

Start with a $3 \times 3$ zero matrix. Stamp each branch:

*Branch $G_a$ (nodes 0–1, $g = 1$):* add $+1$ to $(0,0)$ and $(1,1)$; add $-1$ to $(0,1)$ and $(1,0)$.

$$
\begin{bmatrix} 1 & -1 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 0 \end{bmatrix}
$$

*Branch $G_b$ (nodes 1–2, $g = 0.5$):* add $+0.5$ to $(1,1)$ and $(2,2)$; add $-0.5$ to $(1,2)$ and $(2,1)$.

$$
\begin{bmatrix} 1 & -1 & 0 \\ -1 & 1.5 & -0.5 \\ 0 & -0.5 & 0.5 \end{bmatrix}
$$

*Branch $G_c$ (nodes 0–2, $g = 0.25$):* add $+0.25$ to $(0,0)$ and $(2,2)$; add $-0.25$ to $(0,2)$ and $(2,0)$.

$$
\begin{bmatrix} 1.25 & -1 & -0.25 \\ -1 & 1.5 & -0.5 \\ -0.25 & -0.5 & 0.75 \end{bmatrix}
$$

That's the full conductance matrix — same result as filling in by inspection:

$$
\mathbf{G}_\text{full} =
\begin{bmatrix}
G_a + G_c & -G_a & -G_c \\
-G_a & G_a + G_b & -G_b \\
-G_c & -G_b & G_b + G_c
\end{bmatrix}
=
\begin{bmatrix}
1.25 & -1 & -0.25 \\
-1 & 1.5 & -0.5 \\
-0.25 & -0.5 & 0.75
\end{bmatrix}
$$

Delete row/column 0 (the reference):

$$
\mathbf{G} =
\begin{bmatrix}
1.5 & -0.5 \\
-0.5 & 0.75
\end{bmatrix}
\qquad
\mathbf{i} = \begin{bmatrix} 1 \\ 0 \end{bmatrix}
$$

Solve $\mathbf{G}\mathbf{v} = \mathbf{i}$:

$$\mathbf{v} = \begin{bmatrix} V_1 \\ V_2 \end{bmatrix} = \begin{bmatrix} 6/7 \\ 4/7 \end{bmatrix} \approx \begin{bmatrix} 0.857 \\ 0.571 \end{bmatrix} \mathrm{V}$$

Full voltage vector: $\mathbf{V} = [0, 0.857, 0.571]\,\mathrm{V}$.

### Sanity-check with KCL at node 1

Current out via the $1\,\Omega$ resistor to node 0: $(V_1 - V_0)/1 = 0.857\,A$
Current out via the $2\,\Omega$ resistor to node 2: $(V_1 - V_2)/2 = (0.857 - 0.571)/2 = 0.143\,A$
Total out of node 1: $0.857 + 0.143 = 1.000\,A$ ✓ — matches the injection.

## 7. Where this is going

- **Section 7 (Y-bus):** the matrix $\mathbf{G}$ becomes $\mathbf{Y}_\text{bus}$, with complex admittances $Y_{ij} = G_{ij} + jB_{ij}$ instead of real conductances.
- **Section 8 (slack/PQ/PV buses):** in power flow we don't actually inject *current* — we inject (or extract) real and reactive *power*. The right-hand side becomes nonlinear in $V$.
- **Section 10/11 (Newton–Raphson):** iterate $V$ until the nonlinear power equations balance.

But the matrix-building pattern you learn here — diagonal = sum at node, off-diagonal = negative of branch — is *exactly* the same in all of these.

---

Now to the exercises in `exercises/`. Open `01_conductance_matrix.py` and start filling in.
