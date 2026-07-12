---
title: "AC Power Flow — Quick Reference"
subtitle: "Identities, formulas, and recipes for Parts I–IV"
author: "Self-learning curriculum"
date: "Paper textbook edition"
geometry: "a4paper, margin=2cm"
fontsize: 10pt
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

# How to use this card

This is the **appendix to the four-part paper textbook** — every identity, formula, and step-by-step recipe from Parts I–IV on lookup cards, with the derivations and intuition stripped out. Keep it open beside whichever part you're reading. If a line here looks unfamiliar, the *why* is in the matching part:

- **§2–§8** — Part I (electrical fundamentals): complex numbers, phasors, impedance, power, per-unit.
- **§9–§10** — Part II (network modelling): $Y_\text{bus}$, bus types.
- **§11** — Part III (power-flow methods): DC, Gauss–Seidel, Newton–Raphson, backward/forward sweep.
- **§12** — Part IV (distribution): voltage lever, capacitors, reverse flow, Volt-VAR, ZIP.
- **§13** — the shared textbook feeder, with its solved numbers.

Conventions (matching the course): cosine reference $v(t) = V_m\cos(\omega t + \phi)$; **RMS** phasor magnitudes from complex power onward; load convention — power *consumed* is positive $P$, positive $Q$ (lagging), and a generator/DER is negative load.

\newpage

# Complex numbers and Euler's formula

$$ e^{j\theta} = \cos\theta + j\sin\theta \qquad\text{(the one identity everything rests on)} $$

$$ \cos\theta = \frac{e^{j\theta}+e^{-j\theta}}{2}, \qquad \sin\theta = \frac{e^{j\theta}-e^{-j\theta}}{2j} $$

A phasor in the two forms you constantly switch between:

$$ \mathbf{V} = V_m\,e^{j\phi} = V_m\angle\phi = \underbrace{V_m\cos\phi}_{a} + j\underbrace{V_m\sin\phi}_{b} = a + jb $$

$$ V_m = \sqrt{a^2+b^2}, \qquad \phi = \operatorname{atan2}(b,a) \quad(\text{never plain } \arctan(b/a)) $$

Conjugate: $\mathbf{V}^* = a - jb = V_m\angle(-\phi)$ — reflect across the real axis.

## Algebra of $j$

$$ j = \sqrt{-1}, \quad j^2 = -1, \quad j^3 = -j, \quad j^4 = 1, \quad \frac{1}{j} = -j, \quad j = 1\angle 90^\circ $$

Multiplying a phasor by $j$ rotates it $+90^\circ$; by $-j$ rotates $-90^\circ$; by $-1$ rotates $180^\circ$.

## Arithmetic: which form for which operation

| Operation | Best form | Rule |
|-----------|-----------|------|
| Add / subtract | rectangular | add real parts, add imag parts |
| Multiply | polar | multiply magnitudes, **add** angles |
| Divide | polar | divide magnitudes, **subtract** angles |
| Differentiate $d/dt$ | phasor | multiply by $j\omega$ |
| Integrate $\int dt$ | phasor | multiply by $1/(j\omega)$ |

# Trig you actually reuse

$$ \cos^2\theta = \tfrac{1}{2}(1+\cos 2\theta), \qquad \sin^2\theta = \tfrac{1}{2}(1-\cos 2\theta) $$
$$ \cos(x\pm y) = \cos x\cos y \mp \sin x\sin y, \qquad \sin(x\pm y)=\sin x\cos y \pm \cos x \sin y $$

| $\theta$ | $0$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ |
|---|---|---|---|---|---|---|
| $\cos\theta$ | $1$ | $\tfrac{\sqrt3}{2}$ | $\tfrac{1}{\sqrt2}$ | $\tfrac12$ | $0$ | $-\tfrac12$ |
| $\sin\theta$ | $0$ | $\tfrac12$ | $\tfrac{1}{\sqrt2}$ | $\tfrac{\sqrt3}{2}$ | $1$ | $\tfrac{\sqrt3}{2}$ |

# AC, RMS, and the numbers worth memorising

$$ \omega = 2\pi f, \qquad T = \frac{1}{f} = \frac{2\pi}{\omega}, \qquad V_\text{rms} = \frac{V_m}{\sqrt2}\approx 0.707\,V_m $$

| | UK / Europe | North America |
|---|---|---|
| $f$ | 50 Hz | 60 Hz |
| $\omega$ | $\approx 314$ rad/s | $\approx 377$ rad/s |
| mains $V_\text{rms}$ | 230 V | 120 V |

For orthogonal components (DC + AC, or different harmonics), RMS adds **in quadrature**: $V_\text{rms} = \sqrt{\sum_k V_{k,\text{rms}}^2}$.

# Impedance and admittance

$$ Z_R = R, \qquad Z_L = j\omega L, \qquad Z_C = \frac{1}{j\omega C} = -\frac{j}{\omega C} $$
$$ Z = R + jX, \qquad Y = \frac{1}{Z} = G + jB $$

- $X>0$ inductive (voltage **leads** current); $X<0$ capacitive (voltage **lags**).
- Series: $Z$ add. Parallel: $Y$ add (i.e. $1/Z$ add).
- $G,B$ are **not** $1/R, 1/X$ in general: $G = \dfrac{R}{R^2+X^2}$, $B = \dfrac{-X}{R^2+X^2}$.
- Handy: $\dfrac{1}{Z} = \dfrac{R - jX}{R^2 + X^2}$ (inverting mixes real and imaginary parts).

# Complex power (RMS phasors)

$$ \boxed{\;S = \mathbf{V}\,\mathbf{I}^* = P + jQ\;} \qquad |S| = |V|\,|I| \text{ (VA)} $$
$$ P = |V||I|\cos\phi \ \text{(W)}, \qquad Q = |V||I|\sin\phi \ \text{(VAR)}, \qquad \phi = \angle V - \angle I $$

$$ \text{power factor } = \cos\phi = \frac{P}{|S|}, \qquad |S| = \sqrt{P^2 + Q^2} $$

```
        |S|  /|
            / |  Q   (reactive, VAR)
           /  |
          /phi_|
            P       (real, W)
```

- **Lagging** PF (inductive load, current lags voltage): $Q>0$, load **absorbs** VARs.
- **Leading** PF (capacitive load): $Q<0$, load **supplies** VARs.
- Inductor **absorbs** $Q>0$; capacitor **supplies** $Q<0$. Sign of $Q$ is the whole game in voltage support (§12).

# Per-unit

$$ \text{quantity}_\text{pu} = \frac{\text{actual}}{\text{base}}, \qquad Z_\text{base} = \frac{V_\text{base}^2}{S_\text{base}}, \qquad I_\text{base} = \frac{S_\text{base}}{\sqrt3\,V_\text{base,LL}} $$

Pick one $S_\text{base}$ for the whole network and a $V_\text{base}$ per voltage level (tied by transformer ratios). Per-unit makes transformers "disappear" and keeps numbers near 1.0.

\newpage

# Network equations and $Y_\text{bus}$ (Part II)

$$ \boxed{\;\mathbf{I} = Y_\text{bus}\,\mathbf{V}\;} \qquad\text{per bus: } I_i = \textstyle\sum_k Y_{ik}V_k $$

Linear in $\mathbf V$ *if* you know $\mathbf I$ — but you know **power**, and $\mathbf I_i = (S_i/\mathbf V_i)^*$ makes it nonlinear (→ §11).

**Build $Y_\text{bus}$ by inspection** (convert each branch to $y = 1/Z$ first):

- **Diagonal** $Y_{ii}$ = sum of admittances of every branch touching bus $i$ (**include shunts** to ground).
- **Off-diagonal** $Y_{ij} = -\,$(admittance of the branch directly between $i$ and $j$); $0$ if none.

Properties: **symmetric** (passive), **sparse** (radial feeders → mostly zeros), **complex**. Built once; reused every iteration.

- **Series line:** stamp $+y$ on both diagonals, $-y$ on both off-diagonals.
- **Line charging ($\pi$-model):** add $+jB/2$ shunt to each endpoint diagonal.
- **Shunt element (capacitor bank, reactor):** adds to **one diagonal only**; capacitor $+jB_C$, reactor $-jB_L$.
- **Transformer with off-nominal tap $t$:** $2\times2$ stamp scaled asymmetrically by $t$ → breaks symmetry.

# Bus types (Part II)

Each bus has $\{|V|, \theta, P, Q\}$; you specify **two**, solve the other two.

| Type | Known | Unknown | Models |
|---|---|---|---|
| **Slack** (swing) | $|V|,\ \theta$ | $P,\ Q$ | Reference bus; $\theta=0$. Balances P/Q + losses. **Exactly one.** |
| **PV** (generator) | $P,\ |V|$ | $Q,\ \theta$ | Generator holding a voltage setpoint via $Q$. |
| **PQ** (load) | $P,\ Q$ | $|V|,\ \theta$ | Loads; most distribution buses. |

**One slack, always:** (i) fixes the angle reference (else solution floats); (ii) closes power balance (losses unknown until solved).

# Power-flow equations (Part III)

With $Y_{ik} = G_{ik} + jB_{ik}$, $\theta_{ik} = \theta_i - \theta_k$:

$$ P_i = \sum_{k} |V_i||V_k|\big(G_{ik}\cos\theta_{ik} + B_{ik}\sin\theta_{ik}\big) $$
$$ Q_i = \sum_{k} |V_i||V_k|\big(G_{ik}\sin\theta_{ik} - B_{ik}\cos\theta_{ik}\big) $$

\newpage

# Solver recipes (Part III)

## DC power flow — linear, transmission only

Assumes $R \approx 0$ (so $G \to 0$, $B \to -1/X$), flat $|V| = 1$, small angles ($\sin\theta_{ik}\approx\theta_{ik}$, $\cos\approx 1$). The exact $P$ equation collapses term by term to a branch flow and a linear system:

$$ P_{i\to k} \approx \frac{\theta_i - \theta_k}{X_{ik}} \qquad\Longrightarrow\qquad \boxed{\;\mathbf P = B\,\boldsymbol\theta\;} $$

$B$ is stamped like $Y_\text{bus}$ but on $1/X$: diagonal $B_{ii} = \sum_k 1/X_{ik}$, off-diagonal $B_{ik} = -1/X_{ik}$. One matrix solve, no iteration.

**Do not use on feeders** ($R \approx X$): throws away losses and the $RP$ voltage mechanism.

## Gauss–Seidel — simple, slow (linear convergence)

Sweep buses, update each with the latest values, repeat:

$$ \mathbf V_i = \frac{1}{Y_{ii}}\left(\frac{S_i^\text{inj}{}^{*}}{\mathbf V_i^*} - \sum_{k\neq i} Y_{ik}\mathbf V_k\right) $$

## Newton–Raphson — quadratic, the transmission standard

Drive mismatch $\Delta P, \Delta Q$ to zero via the Jacobian; 3–5 iterations regardless of size:

$$ \begin{bmatrix} \Delta P \\ \Delta Q \end{bmatrix} = \begin{bmatrix} \partial P/\partial\theta & \partial P/\partial|V| \\ \partial Q/\partial\theta & \partial Q/\partial|V| \end{bmatrix}\begin{bmatrix} \Delta\theta \\ \Delta|V| \end{bmatrix} $$

Struggles on high-$R/X$ radial feeders (poorly conditioned Jacobian).

## Backward/forward sweep — the radial (distribution) workhorse

No Jacobian, no matrix. Alternate until voltages settle:

1. **Backward** (leaves → source): loads to currents $\mathbf I = (S/\mathbf V)^*$; sum up the tree so each branch carries all downstream current.
2. **Forward** (source → leaves): from the slack voltage, subtract each branch drop $\mathbf I_\text{branch}Z_\text{branch}$ outward.

\newpage

# Distribution recipes (Part IV)

## The voltage lever

$$ \boxed{\;\Delta V \approx \frac{RP + XQ}{|V|}\;} \quad\text{(drop from sending to receiving end)} $$

- Transmission ($X \gg R$): $XQ$ dominates → **voltage is a $Q$ game**.
- Distribution ($R \approx X$): $RP$ matters too → **both $P$ and $Q$ move voltage**; PV real-power export ($P<0$) → voltage **rise**.

## Capacitor banks

Shunt $Q_C > 0$ at a load bus cancels local reactive draw so VARs never travel the feeder. Approximate lift along the path from source to the bus:

$$ \Delta V_\text{rise} \approx \frac{\left(\sum X_\text{path}\right)\Delta Q}{|V|} $$

Cheap, coarse, slow (fixed blocks, time delay); useless against a *real-power* rise.

## Reverse power flow / DER

DER = **negative load** ($P_i < 0$). Branch reverses when downstream generation > downstream load. Worst case: **min load + max PV**. Symptoms: far-end voltage **rise** (mirror of sag), protection mis-coordination, regulator mis-tap, transformer direction rating.

## Smart-inverter control

Apparent-power budget: $|S| = \sqrt{P^2 + Q^2} \le S_\text{rated}$, so available reactive headroom is

$$ Q_\text{max} = \sqrt{S_\text{rated}^2 - P^2}. $$

- **Volt-VAR:** absorb $Q$ when voltage high, supply $Q$ when low (drooping curve + deadband). Absorb $Q$ to cut an over-voltage.
- **Volt-Watt:** last resort — curtail real $P$ when $Q$ is maxed and voltage still high.

## Voltage sensitivity

$$ \frac{\partial |V|}{\partial Q} \approx \text{Thévenin reactance at the bus.} $$

Large at **weak** (far-end) buses, small at **stiff** (substation) buses → place reactive support at the weak end.

## ZIP load model

$$ P = P_0\big(a_Z|V|^2 + a_I|V| + a_P\big), \qquad a_Z + a_I + a_P = 1 $$

Constant-$Z$ self-stabilises; constant-$P$ drives voltage collapse (nose curve: past $P_\text{max}$ no solution exists).

## Voltage band

Standard operating limits: $0.95 \le |V| \le 1.05$ pu (some use $\pm 6\%$).

\newpage

# The textbook feeder (worked reference)

The 3-bus radial feeder carried through Parts II–IV, in per-unit:

```
   (1) Substation ──Z12── (2) Mid ──Z23── (3) End
       slack             PQ load          PQ load
```

$$ Z_{12} = 0.02 + j0.04,\quad Z_{23} = 0.04 + j0.08 \;\Rightarrow\; y_{12} = 10 - j20,\quad y_{23} = 5 - j10 $$

$$ Y_\text{bus} = \begin{bmatrix} 10-j20 & -10+j20 & 0 \\ -10+j20 & 15-j30 & -5+j10 \\ 0 & -5+j10 & 5-j10 \end{bmatrix} $$

**Bus 1** slack ($V_1 = 1.0\angle 0^\circ$); **buses 2, 3** PQ.

| Scenario | Loads (pu) | DER | $|V_3|$ (pu) | Note |
|---|---|---|---|---|
| Peak load | $S_2=0.20{+}j0.10$, $S_3=0.50{+}j0.30$ | — | **0.919** | under-voltage ✗ |
| Peak + capacitor | as above | $Q_C = 0.30$ at bus 3 | **0.958** | in band ✓ |
| Midday light load | $S_2=0.04{+}j0.02$, $S_3=0.10{+}j0.06$ | — | 0.985 | forward flow |
| Midday + PV | as above | $P_\text{pv} = 1.5$ at bus 3 | **1.058** | over-voltage ✗, branch 2→3 reversed |
| Midday + PV + Volt-VAR | as above | $P_\text{pv}=1.5$, absorb $Q=0.60$ | **0.981** | in band ✓ |

Peak solved profile: $V_1 = 1.000\angle 0^\circ$, $V_2 = 0.967\angle{-1.2^\circ}$, $V_3 = 0.919\angle{-3.0^\circ}$.
Sensitivity at bus 3: $\partial|V_3|/\partial Q \approx 0.13$ pu per pu-VAR.
