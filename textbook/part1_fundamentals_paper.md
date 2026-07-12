---
title: "AC Power Flow — Part I: Electrical Fundamentals"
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

# How to use this document

This is **Part I of a five-document paper textbook** — a set you can read cover-to-cover on a flight, no computer needed. Each document stands alone but they build in order:

- **Part I — Electrical fundamentals** *(this document)*: the physics of a single circuit — sinusoids, phasors, impedance, complex power.
- **Part II — Network modelling** (`part2_network_modelling_paper.md`): one component becomes many. The $Y_\text{bus}$ matrix and bus types.
- **Part III — Power-flow methods** (`part3_power_flow_paper.md`): solving the nonlinear network — Gauss–Seidel, Newton–Raphson, backward/forward sweep.
- **Part IV — Distribution** (`part4_distribution_paper.md`): voltage sag, capacitor banks, reverse power flow, smart-inverter control.
- **Quick reference** (`quick_reference_paper.md`): every identity, formula, and recipe from all four parts on lookup cards — the appendix you keep open beside whichever part you're reading.

The goal is **understanding, not testing**. This document walks the fundamentals, each idea stated tightly with the *why* attached. The questions near the end are all doable with pen and paper; they're there to make you *use* an idea rather than nod at it. **Worked answers are at the very back** — read a question, think for thirty seconds, then check. Formulas and lookup tables live in the separate quick-reference document so this one can stay prose.

Conventions used throughout, matching the course:

- **Cosine reference.** Every sinusoid is $v(t) = V_m\cos(\omega t + \phi)$. Convert any sine to cosine first: $\sin\theta = \cos(\theta - \tfrac{\pi}{2})$.
- **RMS phasors.** From complex power onward, a phasor's magnitude is the **RMS** value, not the peak. "1.0 pu on an 11 kV feeder" means 11 kV RMS line-to-line.
- **Load sign convention.** Power *consumed* by a load is positive $P$, positive $Q$ (for a lagging/inductive load). Power *injected* by a generator or DER is negative load — i.e. it flips sign.

\newpage

# Electrical fundamentals

## DC circuits and nodal analysis

The whole course is a ladder built on one rung: **nodal analysis**. Pick a reference node (ground, $v=0$). For every other node write Kirchhoff's Current Law — currents in equal currents out — using Ohm's law $i = Gv$ for each branch ($G = 1/R$). Collected over all nodes this is one linear system:

$$ G\mathbf{v} = \mathbf{i} $$

- $\mathbf{v}$ — unknown node voltages; $\mathbf{i}$ — known current injections.
- $G$ — the **conductance matrix**, built by inspection:
  - **Diagonal** $G_{ii}$ = sum of conductances of all branches touching node $i$.
  - **Off-diagonal** $G_{ij}$ = $-$(conductance directly between $i$ and $j$).

Solve $\mathbf{v} = G^{-1}\mathbf{i}$ (in practice, Gaussian elimination, never an explicit inverse). This $G$-build-by-inspection rule reappears unchanged as the **Y-bus** in Part II — the only difference is the numbers become complex.

> **Why it matters.** Every later solver, however nonlinear, ends up linearising back to "matrix times voltage-update equals mismatch." If $G\mathbf v=\mathbf i$ is in your fingers, Newton–Raphson holds no surprises.

## AC sinusoids

Three facts justify a whole course built on sine waves:

1. **Generators emit them** (a coil spinning in a field, by Faraday's law).
2. **Linear R/L/C circuits preserve frequency** — feed in $\omega$, every voltage and current is also at $\omega$, only amplitude and phase change. *This* is what makes phasors possible.
3. **Anything periodic is a sum of sinusoids** (Fourier).

A sinusoid carries **two** pieces of information once $\omega$ is fixed: amplitude $V_m$ and phase $\phi$. The third number, **RMS**, is what makes AC comparable to DC for power:

$$ V_\text{rms} = \sqrt{\frac{1}{T}\int_0^T v(t)^2\,dt} = \frac{V_m}{\sqrt2}\ \text{(sinusoid only)} $$

RMS is the DC-equivalent heating value: 230 V RMS mains heats a resistor exactly like a 230 V battery, though it actually swings to $\pm 325$ V. The $\sqrt2$ is specific to a pure sinusoid (a square wave's RMS is its peak); it falls out of $\int\cos^2 = \tfrac12(1+\cos 2\theta)$.

## Phasors

A **phasor** is the single complex number that encodes one sinusoid:

$$ v(t) = V_m\cos(\omega t + \phi) \;\longleftrightarrow\; \mathbf{V} = V_m\,e^{j\phi} = V_m\angle\phi $$

The trick: write $v(t) = \Re\{V_m e^{j\phi}\,e^{j\omega t}\}$ and notice the spinning factor $e^{j\omega t}$ is shared by *every* signal in the network. Strip it off; keep the static part $V_m e^{j\phi}$. The frequency is carried once, in your head — never on individual variables.

Why this is the master move of the course: **every linear time-domain operation becomes simple complex arithmetic.**

| Time domain | Phasor | Geometric meaning |
|---|---|---|
| add $v_1+v_2$ | $\mathbf V_1+\mathbf V_2$ | tip-to-tail (this is KCL/KVL) |
| scale by $k$ | $k\mathbf V$ | stretch |
| phase shift $\Delta\phi$ | $\mathbf V e^{j\Delta\phi}$ | rotate |
| $\times j$ | $j\mathbf V$ | rotate $+90^\circ$ (inductor) |
| differentiate | $j\omega\mathbf V$ | scale $\omega$, rotate $+90^\circ$ |
| integrate | $\mathbf V/(j\omega)$ | scale $1/\omega$, rotate $-90^\circ$ |

The single most important row: **multiply by a complex constant $c = |c|e^{j\alpha}$** scales by $|c|$ *and* rotates by $\alpha$ at once. An impedance is exactly such a constant. That collapse of calculus ($d/dt \to {\times}j\omega$) into algebra is the entire reason AC analysis is tractable.

## Impedance and admittance

Take each component's defining equation, assume a sinusoidal current, and phasorise using $d/dt \to j\omega$:

| Component | Time domain | Phasor | Impedance $Z=\mathbf V/\mathbf I$ |
|---|---|---|---|
| Resistor | $v = Ri$ | $\mathbf V = R\mathbf I$ | $R$ (real) |
| Inductor | $v = L\,di/dt$ | $\mathbf V = j\omega L\,\mathbf I$ | $j\omega L$ (rotate $+90^\circ$) |
| Capacitor | $i = C\,dv/dt$ | $\mathbf I = j\omega C\,\mathbf V$ | $1/(j\omega C)$ (rotate $-90^\circ$) |

So an inductor makes voltage **lead** current by $90^\circ$; a capacitor makes voltage **lag** by $90^\circ$ — captured entirely by the $\pm j$.

> **Intuition — the inductor is electrical inertia.** It stores energy in a magnetic field, and that field resists *change* in current. Push current through it and it fights back with $v = L\,di/dt$, a voltage proportional to how fast you're changing the current — like a flywheel's inertia resisting a change of speed. To get current *moving* you must apply voltage *first*, and the current responds afterwards: that is why **voltage leads current by $90^\circ$**. At DC ($\omega = 0$) nothing changes, so $Z_L = 0$ — a plain wire; at high frequency it chokes the current, since $Z_L = j\omega L$ grows with $\omega$.

> **Intuition — the capacitor is an electrical bucket.** It stores energy in an electric field as accumulated charge, and its voltage is simply "how full the bucket is," $v = q/C$. You cannot change a full bucket's level instantly — you must pour charge (current) in *first*, and the voltage rises *afterwards*: that is why **current leads voltage by $90^\circ$**. At DC it fills up and blocks flow ($Z_C \to \infty$); at high frequency the level barely moves before the drive reverses, so it passes current easily ($Z_C = 1/j\omega C \to 0$). The capacitor is the inductor's mirror in every respect — which is exactly why their reactances carry opposite signs.

A general impedance $Z = R + jX$ rotates by $\arctan(X/R)$ and scales by $|Z| = \sqrt{R^2+X^2}$. With impedances, **KVL and KCL go through exactly as in the DC case** — Ohm's law $\mathbf V = Z\mathbf I$ is the same shape as $v = Ri$. That's the payoff: no more $\cos$, just complex linear algebra.

A subtlety that bites: admittance $Y = 1/Z = G + jB$ does **not** give $G = 1/R$. Inverting a complex number mixes real and imaginary parts: $G = R/|Z|^2$, $B = -X/|Z|^2$.

## Complex power

Multiply voltage and current phasors — but conjugate the current — and you get one complex number holding *both* kinds of power:

$$ S = \mathbf V\,\mathbf I^* = P + jQ $$

Why the conjugate? Because what matters is the **angle between** $\mathbf V$ and $\mathbf I$, $\phi = \angle V - \angle I$, and $\mathbf V\mathbf I^*$ produces exactly $|V||I|e^{j\phi}$. Then:

- $P = |V||I|\cos\phi$ — **real / active power** (W). The part that does work and dissipates in $R$. Averaged over a cycle, it's the only part that delivers net energy.
- $Q = |V||I|\sin\phi$ — **reactive power** (VAR). Energy that sloshes back and forth into L and C fields each cycle, net zero work — but it still flows as current, causing real $I^2R$ losses and voltage drop.

Sign discipline (memorise): an **inductor absorbs** $Q>0$, a **capacitor supplies** $Q<0$. A lagging (inductive) load draws positive $Q$; this is most real load. The reason distribution networks fit capacitor banks and run inverters in "absorb/supply VAR" modes is to manage this $Q$ — which is the bridge to Part IV.

> **Intuition — why $Q$ does no work yet still matters.** Over one cycle an inductor spends half the time absorbing energy into its field and half handing it back; the net work is zero. That is reactive power — energy *sloshing* in and out, never consumed. But the current that carries it is entirely real: it heats conductors ($I^2R$) and drops voltage along every line it crosses. So $Q$ is "free" in the energy ledger and very much not free on the network. A capacitor sloshes in **antiphase** to an inductor, so a capacitor bank can locally *cancel* an inductive load's $Q$ and stop it ever travelling down the feeder — the whole idea behind reactive compensation.

\newpage

# Pen-and-paper questions

No computer needed — a pencil, and the quick-reference document beside you if you want the identities. Answers (with working) start on the next page. Think before you flip.

**Q1.** Write the phasor for $v(t) = 10\cos(\omega t - 60^\circ)$ in both polar and rectangular form.

**Q2.** A signal is given as $i(t) = 5\sin(\omega t + 20^\circ)$. What is its phasor (cosine reference)?

**Q3.** Add $v_1 = 3\cos\omega t$ and $v_2 = 4\cos(\omega t + 90^\circ)$ using phasors. Give the resulting amplitude and phase.

**Q4.** A coil has $L = 50$ mH. At 50 Hz, what is its impedance $Z_L$ (magnitude and angle)?

**Q5.** A load draws current that **lags** its voltage by $30^\circ$. The voltage is $230\angle 0^\circ$ V (RMS) and the current magnitude is $10$ A. Compute $S$, $P$, $Q$, and the power factor. Is the load absorbing or supplying VARs?

**Q6.** Without a calculator, roughly: a $230$ V RMS sinusoid — what is its peak value, and what is the peak value of a $230$ V DC source? Why do the two deliver the same heat to a resistor?

**Q7.** An impedance is $Z = 3 + j4\ \Omega$. Find its admittance $Y = G + jB$. (Note $G \neq 1/3$.)

\newpage

# Answers

**Q1.** Read the polar form straight off: amplitude $10$, phase $-60^\circ$, so $\mathbf V = 10\angle(-60^\circ)$. Rectangular: $a = 10\cos(-60^\circ) = 10(\tfrac12) = 5$; $b = 10\sin(-60^\circ) = 10(-\tfrac{\sqrt3}{2}) = -5\sqrt3 \approx -8.66$. So $\mathbf V = 5 - j8.66$.

**Q2.** First convert sine to cosine: $\sin(\omega t + 20^\circ) = \cos(\omega t + 20^\circ - 90^\circ) = \cos(\omega t - 70^\circ)$. So $\mathbf I = 5\angle(-70^\circ)$. (Forgetting the $-90^\circ$ is the classic error.)

**Q3.** $\mathbf V_1 = 3\angle 0^\circ = 3 + j0$; $\mathbf V_2 = 4\angle 90^\circ = 0 + j4$. Sum $= 3 + j4$. Magnitude $\sqrt{3^2+4^2} = 5$; phase $\operatorname{atan2}(4,3) \approx 53.1^\circ$. So $v(t) = 5\cos(\omega t + 53.1^\circ)$.

**Q4.** $Z_L = j\omega L = j(2\pi\cdot 50)(0.05) = j\,(314.2)(0.05) = j\,15.7\ \Omega$. Magnitude $\approx 15.7\ \Omega$, angle $+90^\circ$ (pure inductor: voltage leads current by a quarter cycle).

**Q5.** Take voltage as reference $\angle 0^\circ$; current lags by $30^\circ$, so $\mathbf I = 10\angle(-30^\circ)$ A. $\phi = \angle V - \angle I = 0 - (-30^\circ) = +30^\circ$. Then $|S| = |V||I| = 230\times 10 = 2300$ VA. $P = 2300\cos 30^\circ \approx 2300(0.866) \approx 1992$ W. $Q = 2300\sin 30^\circ = 2300(0.5) = 1150$ VAR. Power factor $= \cos 30^\circ \approx 0.866$ lagging. $Q > 0$, so the load **absorbs** VARs (inductive — as expected for a lagging load).

**Q6.** Peak of the sinusoid $= 230\sqrt2 \approx 325$ V. A 230 V DC source has a constant value of 230 V (its "peak" is 230 V). They heat a resistor equally because RMS is *defined* as the DC-equivalent heating value: $P_\text{avg} = V_\text{rms}^2/R$, and the sinusoid's RMS is $325/\sqrt2 = 230$ V. The sinusoid spends time both above and below 230 V; the averaging of $v^2$ lands exactly at the DC value squared.

**Q7.** $|Z|^2 = 3^2 + 4^2 = 25$. $Y = 1/Z = (R - jX)/|Z|^2 = (3 - j4)/25 = 0.12 - j0.16$ S. So $G = 0.12$ S (not $1/3 = 0.33$), $B = -0.16$ S. Inverting a complex number mixes the parts — the real-only-reciprocal intuition fails.

\newpage

# One-page recap

- A sinusoid is two numbers (amplitude, phase) once $\omega$ is fixed; a **phasor** $V_m\angle\phi$ packs them into one complex number, and $d/dt \to {\times}j\omega$ turns calculus into algebra.
- **Impedance** $Z = R + jX$ is the complex Ohm's law; $j$ encodes the $\pm 90^\circ$ of L and C.
- **Complex power** $S = \mathbf V\mathbf I^* = P + jQ$. $P$ does work; $Q$ sloshes — but $Q$ is the lever for voltage.
