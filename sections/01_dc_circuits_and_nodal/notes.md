# Section 01 — Notes

Your scratchpad. Write whatever you want here as you work through the section — questions, things that confused you, "aha" moments, links to outside reading. We'll refer back to this when planning later sections.

---

Define **conductance** $G = 1/R$ (units: siemens, $S$). 

We use conductance as it makes the sum of Is linear at each node. $V = IR$ -> $I = V / R$ $I = GV$

What we are fundamentally doing with power flow analysis is doing nodal analysis to ensure sums of current at each node add to zero. This uses Kirchoffs Current Law (KCL). By doing this we can calculate the voltage at each node (relative to some reference node).

We build a matrix where each row is all the nodal flows into a node (based on voltage delta between nodes) and set these equal to any non-nodal flows (current injection or withdrawal).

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


