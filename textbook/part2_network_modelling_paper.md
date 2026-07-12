---
title: "AC Power Flow — Part II: Network Modelling"
subtitle: "A pen-and-paper companion"
author: "Self-learning curriculum"
date: "Paper textbook edition"
geometry: "a4paper, margin=2.2cm"
fontsize: 11pt
toc: true
toc-depth: 2
numbersections: true
header-includes:
  - \usepackage{amsmath}
  - \usepackage{mathtools}
  - \renewcommand{\Re}{\operatorname{Re}}
  - \renewcommand{\Im}{\operatorname{Im}}
---

\newpage

# Why this document

Part I ended with a single component reduced to one complex number: an impedance $Z$, or its inverse the admittance $Y$. That's the whole toolkit for *one* branch. **This document is about going from one branch to a whole network** — a substation, some lines, a handful of buses with loads hanging off them.

The good news is that you already did this once, in Part I, for a DC resistor network: nodal analysis, $G\mathbf v = \mathbf i$, with the conductance matrix $G$ built by inspection. Everything here is that same move with two changes: the numbers become **complex** (admittances instead of conductances), and — the twist that makes power flow genuinely hard — we usually know the **power** at each bus, not the current. That single mismatch is what turns a one-line-of-algebra problem into the iterative solvers of Part III.

By the end you will be able to look at a small feeder, write its $Y_\text{bus}$ matrix straight off the diagram, and label every bus with what's known and what has to be solved for.

**The textbook feeder.** From here through Part IV we carry one small example — a three-bus radial feeder — so the ideas stack instead of restarting. Meet it now:

```
   (1) Substation ──Z12── (2) Mid-feeder ──Z23── (3) Feeder end
       11 kV, "stiff"        a cluster of load     the last customer
       V1 = 1.0∠0° pu        S2 = 0.20 + j0.10     S3 = 0.50 + j0.30  (pu)
```

- **Radial** means tree-shaped: one source, branches outward, no loops. Real distribution feeders are almost all like this.
- Everything is in **per-unit** (Part I quick reference): pick one base power (say $S_\text{base} = 1$ MVA) and the 11 kV line voltage as $V_\text{base}$, and every quantity becomes a number near 1.0. Per-unit is why $V_1 = 1.0$ exactly at the substation.
- The two line impedances are **distribution-like** — resistance is a real fraction of reactance ($R/X = 0.5$ here), not the $R \approx 0$ you can pretend on transmission. Keep an eye on that $R$; it drives half the surprises in Part IV.

$$ Z_{12} = 0.02 + j0.04 \text{ pu}, \qquad Z_{23} = 0.04 + j0.08 \text{ pu} $$

\newpage

# From one component to a network

Pick a reference bus (the substation earth). At every *other* bus, Kirchhoff's Current Law says the currents injected from outside equal the currents leaving through the branches. Using $\mathbf I = Y\mathbf V$ on each branch and collecting every bus's equation into one system gives the master equation of network analysis:

$$ \boxed{\; \mathbf I = Y_\text{bus}\,\mathbf V \;} $$

- $\mathbf V$ — the vector of bus voltage **phasors** (what we want).
- $\mathbf I$ — the vector of **current injections** at each bus (current pushed *into* the network from outside — a generator, or the negative of a load's draw).
- $Y_\text{bus}$ — the **bus admittance matrix**, the complex sibling of the DC conductance matrix $G$.

Per bus $i$ this reads $I_i = \sum_k Y_{ik} V_k$ — bus $i$'s injection is its own voltage times the diagonal, plus a contribution from every neighbour. It is *linear*: if we knew all the current injections, one matrix solve $\mathbf V = Y_\text{bus}^{-1}\mathbf I$ would finish the job, no iteration.

> **The catch that creates the whole subject.** We almost never know the current injection at a bus. A house doesn't draw "5 amps" — it draws "4 kW at 0.95 power factor," i.e. a fixed **power** $S_i = P_i + jQ_i$. And power ties current to voltage through
> $$ S_i = \mathbf V_i\, \mathbf I_i^* \quad\Longrightarrow\quad \mathbf I_i = \left(\frac{S_i}{\mathbf V_i}\right)^{\!*}. $$
> Substitute that into $\mathbf I = Y_\text{bus}\mathbf V$ and the unknown $\mathbf V$ now appears **both** on the left (inside $S/V$) and on the right. The equation is **nonlinear** in $\mathbf V$. There is no rearrangement that isolates $\mathbf V$ cleanly — which is exactly why Part III has to *iterate*.

So network modelling splits into two honest halves. This document builds the linear, knowable part: the matrix $Y_\text{bus}$ and the bookkeeping of what's known at each bus. Part III attacks the nonlinear part.

# Building $Y_\text{bus}$ by inspection

You never assemble $Y_\text{bus}$ by writing out KCL longhand. There's a by-inspection rule, identical in shape to the DC conductance-matrix rule from Part I — only the entries are complex admittances:

> **The stamping rule.**
>
> - **Diagonal** $Y_{ii}$ = sum of the admittances of *every* branch touching bus $i$ (including any shunt element from bus $i$ to ground).
> - **Off-diagonal** $Y_{ij}$ = $-\,$(admittance of the branch directly joining $i$ and $j$); it is $0$ if no branch joins them directly.

Two habits make this fast: first convert each series impedance to an admittance $y = 1/Z$; then walk the diagram stamping each branch into four cells.

## Worked slowly on the textbook feeder

**Step 1 — branch admittances.** Invert each line impedance. Recall $1/Z = (R - jX)/|Z|^2$ (Part I: inverting a complex number mixes the parts):

$$ y_{12} = \frac{1}{0.02 + j0.04} = \frac{0.02 - j0.04}{0.02^2 + 0.04^2} = \frac{0.02 - j0.04}{0.002} = 10 - j20 $$

$$ y_{23} = \frac{1}{0.04 + j0.08} = \frac{0.04 - j0.08}{0.008} = 5 - j10 $$

(The impedances were chosen to give clean integer admittances — normally they won't, and that's fine.)

**Step 2 — stamp each branch.** Branch 1–2 with admittance $y_{12}$ adds $+y_{12}$ to cells $(1,1)$ and $(2,2)$, and $-y_{12}$ to $(1,2)$ and $(2,1)$. Branch 2–3 does the same with $y_{23}$ on buses 2 and 3. Bus 2 is touched by *both* branches, so its diagonal sums them.

$$ Y_\text{bus} = \begin{bmatrix}
 y_{12} & -y_{12} & 0 \\
 -y_{12} & y_{12}+y_{23} & -y_{23} \\
 0 & -y_{23} & y_{23}
\end{bmatrix}
= \begin{bmatrix}
 10-j20 & -10+j20 & 0 \\
 -10+j20 & 15-j30 & -5+j10 \\
 0 & -5+j10 & 5-j10
\end{bmatrix} $$

Read the structure back off it and every property of $Y_\text{bus}$ is visible:

- **Symmetric.** $Y_{ij} = Y_{ji}$ for a passive network — a line looks the same from either end. (Transformers with off-nominal taps break this; see below.)
- **Sparse.** Bus 1 and bus 3 don't touch, so $Y_{13} = Y_{31} = 0$. On a real feeder with hundreds of buses, almost every off-diagonal is zero — this sparsity is what makes large power flow tractable.
- **Complex**, and each row of the *off-diagonals* sums to minus the diagonal's branch part — a bookkeeping check that you stamped every branch into all four of its cells.

> **Why this matters.** $Y_\text{bus}$ is built **once** from the wiring and never changes as the solver iterates — only $\mathbf V$ changes. Getting it right, by inspection, in seconds, is the single most reusable skill in this whole course. It is also literally what an OpenDSS `.dss` deck compiles down to internally.

## What real feeders add (in one breath)

The textbook feeder uses bare series lines. A production model stamps a few richer elements the same way:

- **Line charging (the $\pi$-model).** A real line has shunt capacitance to ground at each end. You add a small $+jB/2$ shunt admittance to *each* endpoint's diagonal. Negligible on a short feeder, not on a long one.
- **Transformers** enter as a $2\times2$ stamp between their two buses; an **off-nominal tap ratio** $t \neq 1$ scales the four cells *asymmetrically*, so a transformer branch makes $Y_\text{bus}$ non-symmetric. The tap is a voltage-control lever we'll pull in Part IV.
- **Shunt capacitor banks / reactors** are pure shunt admittances — they land only on a diagonal. That's the hook for the capacitor-bank story in Part IV.

None of these change the stamping *rule*; they just add more branches to stamp.

\newpage

# Bus types: slack, PV, PQ

Each bus carries four real quantities — voltage magnitude $|V|$, voltage angle $\theta$, real power $P$, reactive power $Q$. The physics fixes a relationship among them, so at each bus you get to **specify two** and the solver finds the other two. *Which* two you know defines the bus's type.

| Type | Known | Unknown | What it models |
|---|---|---|---|
| **Slack** (swing) | $|V|,\ \theta$ | $P,\ Q$ | The reference bus. $\theta = 0$ by choice. Supplies whatever $P, Q$ is needed to balance the network, losses included. **Exactly one.** |
| **PV** (generator) | $P,\ |V|$ | $Q,\ \theta$ | A generator holding a voltage setpoint by trimming its reactive output $Q$. |
| **PQ** (load) | $P,\ Q$ | $|V|,\ \theta$ | Loads — and almost every bus on a distribution feeder. Demand fixes $P$ and $Q$. |

On the textbook feeder: bus 1 is the substation, our window onto the wider grid, so it's the **slack**; buses 2 and 3 are loads, so both are **PQ**. Simple — but the reasoning behind "exactly one slack" is worth having straight, because it's the most common conceptual slip.

> **Why exactly one slack — never zero, never two.**
>
> *(i) It fixes the angle reference.* Phasor angles are only meaningful *relative* to something. Rotate every bus voltage by the same $30^\circ$ and all the power flows are identical — so the raw equations don't pin down a unique answer. The slack nails $\theta_1 = 0$ and everything else is measured from it. With **zero** slack buses, the angles float freely and the solution isn't unique; with **two**, you've fixed the reference twice and over-constrained it.
>
> *(ii) It closes the power balance.* Total generation must equal total load **plus network losses** — but the losses ($\sum I^2 R$) aren't known until *after* you've solved for the currents. So you cannot specify every bus's power in advance; one bus must be left free to supply "whatever it takes." That's the slack. With none, nothing absorbs the loss mismatch and the balance can't close; with two, how they *share* the balancing job is undetermined.

In distribution the slack is essentially always the substation / grid connection — the point where your little feeder meets a grid so large it holds voltage steady no matter what you do. That's what "stiff" meant on the diagram.

\newpage

# Worked exercise — model the feeder

Do this with pencil before reading the answer. Everything you need is above.

**The task.** For the textbook feeder:

1. Write the branch admittances $y_{12}$ and $y_{23}$.
2. Assemble the $3\times3$ $Y_\text{bus}$.
3. Label each bus with its type and list which two of $\{|V|, \theta, P, Q\}$ are known there.
4. Write the specified **current injection** you'd use at bus 3 *if* you already knew its voltage was $V_3 = 0.95\angle{-3^\circ}$ pu — i.e. turn its load power into a current. (This is the exact move Part III's solver makes every iteration.)

---

**Answer.**

*Parts 1–2* are the stamping you just saw:

$$ y_{12} = 10 - j20, \qquad y_{23} = 5 - j10 $$
$$ Y_\text{bus} = \begin{bmatrix} 10-j20 & -10+j20 & 0 \\ -10+j20 & 15-j30 & -5+j10 \\ 0 & -5+j10 & 5-j10 \end{bmatrix} $$

*Part 3 — bus types:*

| Bus | Type | Known | Unknown |
|---|---|---|---|
| 1 (substation) | Slack | $|V_1| = 1.0,\ \theta_1 = 0$ | $P_1, Q_1$ (whatever balances the feeder) |
| 2 (mid) | PQ | $P_2 = 0.20,\ Q_2 = 0.10$ | $|V_2|, \theta_2$ |
| 3 (end) | PQ | $P_3 = 0.50,\ Q_3 = 0.30$ | $|V_3|, \theta_3$ |

(As loads, buses 2 and 3 have $P, Q$ specified as the power they *consume*. Their injection into the network is the negative: $S_2^\text{inj} = -0.20 - j0.10$, and likewise at bus 3.)

*Part 4 — power to current.* The load at bus 3 *draws* current $\mathbf I = (S_3/\mathbf V_3)^*$. Write $\mathbf V_3 = 0.95\angle{-3^\circ}$ in rectangular form first — $0.95(\cos(-3^\circ) + j\sin(-3^\circ)) = 0.9487 - j0.0497$ — then

$$ \mathbf I_3 = \left(\frac{0.50 + j0.30}{0.9487 - j0.0497}\right)^{\!*}. $$

Do the division (multiply top and bottom by the conjugate of the denominator, $|V_3|^2 = 0.9025$): the quotient is $0.509 + j0.343$, and conjugating gives

$$ \mathbf I_3 = 0.509 - j0.343 \text{ pu}, \qquad |\mathbf I_3| = \frac{|S_3|}{|V_3|} = \frac{0.583}{0.95} = 0.614 \text{ pu.} $$

The current *lags* the voltage (negative imaginary part, angle $\approx -34^\circ$) — exactly what an inductive load should do. As an **injection** into the network it carries a minus sign ($\mathbf I_3^\text{inj} = -0.509 + j0.343$), because the load pulls current *out*. Either way, notice what just happened: to get the current you needed the voltage, but the voltage is exactly what you're solving for. **That circularity is the whole of Part III.**

\newpage

# Pen-and-paper questions

Answers overleaf. Think first.

**Q1.** Two buses are joined by a single line of impedance $Z = j0.1$ pu (a pure reactance, no shunts). Write the $2\times2$ $Y_\text{bus}$.

**Q2.** In the textbook feeder, why is $Y_{13} = 0$? What would have to change on the diagram to make it non-zero?

**Q3.** For each, name the type (slack / PV / PQ) and state the two known quantities: (a) the grid-connection substation of a feeder; (b) a house with a fixed 4 kW, 0.95-lagging load; (c) a synchronous generator set to hold 1.02 pu while delivering 50 MW.

**Q4.** A capacitor bank rated $Q_C = 0.2$ pu (supplying VARs) is bolted onto bus 3 of the feeder. As a shunt element, where does it land in $Y_\text{bus}$ — which cell(s) — and does it change any off-diagonal?

**Q5.** Explain in your own words why the network equation $\mathbf I = Y_\text{bus}\mathbf V$ is *linear*, yet the power-flow problem built on it is *nonlinear*.

\newpage

# Answers

**Q1.** Line admittance $y = 1/Z = 1/(j0.1) = -j10$ pu. Each diagonal is the sum at that bus ($-j10$); the off-diagonals are $-y = +j10$:
$$ Y_\text{bus} = \begin{bmatrix} -j10 & +j10 \\ +j10 & -j10 \end{bmatrix}. $$

**Q2.** $Y_{13}$ is the *negative of the admittance of a branch joining bus 1 directly to bus 3* — and on a radial feeder there is no such branch (1 connects only to 2, and 2 to 3). So $Y_{13} = 0$. It would become non-zero only if you added a direct line (or a tie) between buses 1 and 3 — which would also make the network non-radial (a loop). Sparsity is a direct picture of the wiring.

**Q3.** (a) **Slack** — known $|V|, \theta$. (b) **PQ** — known $P, Q$ ($P = 4$ kW; $Q$ from the 0.95 power factor). (c) **PV** — known $P, |V|$ (holds 1.02 pu, delivers 50 MW; $Q$ and $\theta$ are solved for).

**Q4.** A shunt element connects a bus to ground, so it stamps onto that bus's **diagonal only** — here it adds its admittance to $Y_{33}$. A capacitor supplying VARs has admittance $+jB_C$ (positive susceptance), so $Y_{33}$ gains a $+jB_C$ term. **No off-diagonal changes** — a shunt touches exactly one bus. (This is precisely how the Part IV capacitor-bank fix enters the model.)

**Q5.** $\mathbf I = Y_\text{bus}\mathbf V$ is linear because $Y_\text{bus}$ is a constant matrix: double every injection and every voltage doubles. The *problem* is nonlinear because we don't know $\mathbf I$ — we know power $S = \mathbf V \mathbf I^*$, and solving $\mathbf I = (S/\mathbf V)^*$ back into the network equation puts the unknown $\mathbf V$ on both sides (once as itself, once buried inside $S/\mathbf V$). Products and quotients of the unknown make it nonlinear, so it can't be solved in one matrix step.

\newpage

# What's next

You can now turn a feeder diagram into $Y_\text{bus}$ and say exactly what's known at each bus. What you *can't* do yet is find the unknown voltages, because — as the worked exercise made painfully clear — the current at a bus depends on the very voltage you're solving for.

**Part III** breaks that circle. It shows the three main ways to solve $\mathbf I = Y_\text{bus}\mathbf V$ when the injections are powers, not currents: the linear **DC** approximation, iterative **Gauss–Seidel** and **Newton–Raphson**, and the **backward/forward sweep** that radial feeders like ours were made for. We'll solve *this* feeder, by hand, and watch the far-end voltage sag below 1.0 — the problem Part IV then sets out to fix.
