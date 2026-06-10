---
title: "AC Power Flow in Distribution Networks"
subtitle: "A condensed pen-and-paper companion (Parts I–IV)"
author: "Self-learning curriculum"
date: "Flight edition"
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

This is a **map of the whole course in one sitting** — readable cover-to-cover on a flight, no computer needed. It condenses Parts I–IV of the curriculum (electrical fundamentals → network modelling → power-flow methods → distribution-specific concerns). OpenDSS (Part V) is deliberately left out: it's a tool you drive once the ideas below are solid.

The goal is **understanding, not testing**. Section 1 is a pure lookup card — identities and formulas worth having in front of you. Sections 2–5 walk the curriculum, each idea stated tightly with the *why* attached. The questions near the end are all doable with pen and paper; they're there to make you *use* an idea rather than nod at it. **Worked answers are at the very back** — read a question, think for thirty seconds, then check.

Conventions used throughout, matching the course:

- **Cosine reference.** Every sinusoid is $v(t) = V_m\cos(\omega t + \phi)$. Convert any sine to cosine first: $\sin\theta = \cos(\theta - \tfrac{\pi}{2})$.
- **RMS phasors.** From complex power onward, a phasor's magnitude is the **RMS** value, not the peak. "1.0 pu on an 11 kV feeder" means 11 kV RMS line-to-line.
- **Load sign convention.** Power *consumed* by a load is positive $P$, positive $Q$ (for a lagging/inductive load). Power *injected* by a generator or DER is negative load — i.e. it flips sign.

\newpage

# Quick reference — identities & lookups

## Complex numbers and Euler's formula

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

## Trig you actually reuse

$$ \cos^2\theta = \tfrac{1}{2}(1+\cos 2\theta), \qquad \sin^2\theta = \tfrac{1}{2}(1-\cos 2\theta) $$
$$ \cos(x\pm y) = \cos x\cos y \mp \sin x\sin y, \qquad \sin(x\pm y)=\sin x\cos y \pm \cos x \sin y $$

| $\theta$ | $0$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $90^\circ$ | $120^\circ$ |
|---|---|---|---|---|---|---|
| $\cos\theta$ | $1$ | $\tfrac{\sqrt3}{2}$ | $\tfrac{1}{\sqrt2}$ | $\tfrac12$ | $0$ | $-\tfrac12$ |
| $\sin\theta$ | $0$ | $\tfrac12$ | $\tfrac{1}{\sqrt2}$ | $\tfrac{\sqrt3}{2}$ | $1$ | $\tfrac{\sqrt3}{2}$ |

## AC, RMS, and the numbers worth memorising

$$ \omega = 2\pi f, \qquad T = \frac{1}{f} = \frac{2\pi}{\omega}, \qquad V_\text{rms} = \frac{V_m}{\sqrt2}\approx 0.707\,V_m $$

| | UK / Europe | North America |
|---|---|---|
| $f$ | 50 Hz | 60 Hz |
| $\omega$ | $\approx 314$ rad/s | $\approx 377$ rad/s |
| mains $V_\text{rms}$ | 230 V | 120 V |

For orthogonal components (DC + AC, or different harmonics), RMS adds **in quadrature**: $V_\text{rms} = \sqrt{\sum_k V_{k,\text{rms}}^2}$.

## Impedance and admittance

$$ Z_R = R, \qquad Z_L = j\omega L, \qquad Z_C = \frac{1}{j\omega C} = -\frac{j}{\omega C} $$
$$ Z = R + jX, \qquad Y = \frac{1}{Z} = G + jB $$

- $X>0$ inductive (voltage **leads** current); $X<0$ capacitive (voltage **lags**).
- Series: $Z$ add. Parallel: $Y$ add (i.e. $1/Z$ add).
- $G,B$ are **not** $1/R, 1/X$ in general: $G = \dfrac{R}{R^2+X^2}$, $B = \dfrac{-X}{R^2+X^2}$.

## Complex power (RMS phasors)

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
- Sign of $Q$ is the whole game in distribution voltage support (Section 5).

## Per-unit

$$ \text{quantity}_\text{pu} = \frac{\text{actual}}{\text{base}}, \qquad Z_\text{base} = \frac{V_\text{base}^2}{S_\text{base}}, \qquad I_\text{base} = \frac{S_\text{base}}{\sqrt3\,V_\text{base,LL}} $$

Pick one $S_\text{base}$ for the whole network and a $V_\text{base}$ per voltage level (tied by transformer ratios). Per-unit makes transformers "disappear" and keeps numbers near 1.0.

## Network and power-flow equations

$$ \mathbf{I} = Y_\text{bus}\,\mathbf{V} \qquad\text{(nodal, AC, per bus: } I_i = \textstyle\sum_k Y_{ik}V_k) $$

Power injected at bus $i$ (with $Y_{ik} = G_{ik} + jB_{ik}$, $\theta_{ik} = \theta_i - \theta_k$):

$$ P_i = \sum_{k} |V_i||V_k|\big(G_{ik}\cos\theta_{ik} + B_{ik}\sin\theta_{ik}\big) $$
$$ Q_i = \sum_{k} |V_i||V_k|\big(G_{ik}\sin\theta_{ik} - B_{ik}\cos\theta_{ik}\big) $$

DC power flow (lossless, flat voltages, small angles):

$$ P_i \approx \sum_{k} B_{ik}(\theta_i - \theta_k) \quad\Longleftrightarrow\quad \mathbf{P} = B\,\boldsymbol\theta $$

\newpage

# Part I — Electrical fundamentals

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

# Part II — Network modelling

## Network equations

One component generalises to many by stacking nodal analysis. For an $N$-bus AC network, KCL at every bus at once is:

$$ \mathbf I = Y_\text{bus}\,\mathbf V $$

where $\mathbf I$ is the vector of **current injections** and $\mathbf V$ the bus voltage phasors. This is $G\mathbf v = \mathbf i$ from Section 2.1 with complex numbers. The catch that makes power flow *hard*: we rarely know current injections. We know **power** injections $S_i = P_i + jQ_i$, and $S_i = \mathbf V_i \mathbf I_i^*$ makes the relationship **nonlinear** in $\mathbf V$. That nonlinearity is what Part III exists to solve.

## The Y-bus matrix

Built by inspection, identical rule to the DC conductance matrix:

- **Diagonal** $Y_{ii}$ = sum of all admittances connected to bus $i$ (including shunt elements to ground).
- **Off-diagonal** $Y_{ij} = -\,$(admittance of the branch directly between $i$ and $j$); $0$ if no direct branch.

Properties worth knowing: $Y_\text{bus}$ is **symmetric** (for passive networks), **sparse** (most buses connect to few others — real feeders are nearly radial), and **complex**. Lines are modelled with a series impedance plus shunt charging (the $\pi$-model); transformers add off-nominal turns ratios that make their $2\times2$ stamp asymmetric. You build $Y_\text{bus}$ once from the line/transformer data, then reuse it every iteration.

## Bus types: slack, PV, PQ

Each bus has four quantities — $|V|$, $\theta$, $P$, $Q$ — and you know **two**, solve for the other two. Which two are known defines the bus type:

| Type | Known | Unknown | Physical meaning |
|---|---|---|---|
| **Slack** (swing) | $|V|,\ \theta$ | $P,\ Q$ | Reference bus. $\theta=0$ by choice. Absorbs whatever P/Q balances the network (incl. losses). Exactly one. |
| **PV** (generator) | $P,\ |V|$ | $Q,\ \theta$ | A generator holding a voltage setpoint by adjusting its $Q$. |
| **PQ** (load) | $P,\ Q$ | $|V|,\ \theta$ | Loads, and most distribution buses. P and Q are specified by demand. |

The slack bus solves two problems at once: it provides the **angle reference** (every other angle is relative), and it **closes the power balance** — since losses aren't known until the flow is solved, *some* bus must supply the slack. In distribution, the slack is typically the substation / grid connection. The job of a power-flow solver is to fill in every unknown so that $\mathbf I = Y_\text{bus}\mathbf V$ and the specified $P$/$Q$ are simultaneously satisfied.

\newpage

# Part III — Power-flow methods

The power-flow (load-flow) problem: given the network ($Y_\text{bus}$), the slack voltage, and the specified injections at every PV/PQ bus, find **all** bus voltage magnitudes and angles. From those, every line flow and loss follows. The equations are nonlinear ($P_i, Q_i$ are sums of $|V||V|\cos/\sin$ terms), so we either linearise or iterate.

## DC power flow

A fast linear approximation got by three assumptions that hold *roughly* on transmission systems:

1. Line resistance $\ll$ reactance, so lines are nearly lossless ($R\approx 0$).
2. All voltage magnitudes $\approx 1.0$ pu (flat).
3. Angle differences are small, so $\sin\theta_{ik}\approx\theta_{ik}$ and $\cos\theta_{ik}\approx 1$.

The active-power equations collapse to a **linear** system:

$$ \mathbf P = B\,\boldsymbol\theta $$

with $B$ a real matrix of line susceptances. One matrix solve, no iteration, always "converges." Used for contingency screening and markets where speed beats precision.

> **Caution for distribution.** Assumption 1 is *false* on feeders — distribution lines have $R$ comparable to or larger than $X$. DC power flow is a transmission tool; on a feeder it can be badly wrong. Know it for context, don't trust it on an 11 kV line.

## AC power flow — Gauss–Seidel

The first honest (full nonlinear) method. Rearrange the nodal equation at each PQ bus to isolate its own voltage:

$$ \mathbf V_i = \frac{1}{Y_{ii}}\left(\frac{P_i - jQ_i}{\mathbf V_i^*} - \sum_{k\neq i} Y_{ik}\mathbf V_k\right) $$

Sweep through the buses updating each $\mathbf V_i$ using the **latest** available values, and repeat until voltages stop changing. Simple to code and light on memory, but **slow** — convergence is linear, and iteration count grows with system size. Good for understanding the iteration *idea*; rarely the production choice.

## AC power flow — Newton–Raphson

The transmission workhorse. Treat power flow as "drive the mismatch to zero." Define mismatches between specified and calculated injections:

$$ \Delta P_i = P_i^\text{spec} - P_i(\mathbf V,\boldsymbol\theta), \qquad \Delta Q_i = Q_i^\text{spec} - Q_i(\mathbf V,\boldsymbol\theta) $$

Linearise with the **Jacobian** of partial derivatives and solve for the voltage/angle correction each step:

$$ \begin{bmatrix} \Delta P \\ \Delta Q \end{bmatrix} = \underbrace{\begin{bmatrix} \partial P/\partial\theta & \partial P/\partial|V| \\ \partial Q/\partial\theta & \partial Q/\partial|V| \end{bmatrix}}_{\text{Jacobian } J} \begin{bmatrix} \Delta\theta \\ \Delta|V| \end{bmatrix} $$

Solve for $[\Delta\theta,\ \Delta|V|]$, update, rebuild $J$, repeat. Convergence is **quadratic** — the number of correct digits roughly doubles each iteration, so it lands in 3–5 iterations almost regardless of system size. Cost is forming and factorising $J$ each step. This is what virtually every transmission tool runs.

> **Intuition.** It's multidimensional Newton's method: follow the local slope (the Jacobian) straight at the root of "mismatch = 0." The quadratic convergence is why we tolerate the bookkeeping of the Jacobian.

## Radial networks — backward/forward sweep

Distribution feeders are mostly **radial** (tree-shaped: one source, branches out, no loops). That structure permits a method simpler and more robust than Newton–Raphson:

1. **Backward sweep.** Start at the leaves with a voltage guess; sum currents (or powers) from the tips back toward the substation to get each branch current.
2. **Forward sweep.** Start at the substation (known voltage); apply voltage drops outward along each branch to update every bus voltage.

Repeat until voltages settle. No Jacobian, no matrix factorisation, and it handles the high $R/X$ ratios and poor conditioning of feeders gracefully — exactly where Newton–Raphson struggles. **This is the method most distribution tools, including OpenDSS, actually use.** When the network has loops, it's patched with compensation techniques, but radial is the home turf.

\newpage

# Part IV — Distribution-specific concerns

Where distribution diverges from transmission — and why a dedicated tool like OpenDSS exists.

## Unbalanced three-phase

Transmission is analysed **per-phase** assuming the three phases are balanced (identical, $120^\circ$ apart) — so one phase tells you all three. Distribution breaks that assumption hard:

- Single-phase loads (houses) tap one phase at a time; the three phases carry different currents.
- Untransposed lines have unequal mutual coupling between phases.
- There are four (or five) wires — three phases **plus neutral/ground** — and currents return through them.

So you can't collapse to one phase. You model the network in **phase coordinates**: each "bus" is really 3–4 nodes, and $Y_\text{bus}$ is built from $3\times3$ (or $4\times4$) line blocks capturing self- and mutual-impedances. Some analyses use **symmetrical components** — a change of basis splitting any unbalanced set into balanced *positive*, *negative*, and *zero* sequence networks — which decouples a balanced system but only partly helps an unbalanced one. The practical upshot: a distribution solver carries roughly three times the unknowns and must respect neutral/grounding. This is the single biggest reason transmission code can't just be reused on a feeder.

## Distribution components

The model library a feeder study needs, beyond plain lines:

- **Transformers** — with off-nominal **tap ratios** and a connection type (delta/wye, grounded or not) that determines how sequences and neutrals pass through. The tap is a lever for voltage control.
- **Voltage regulators** — autotransformers with a motor-driven tap changer and a control loop (line-drop compensation) that holds a downstream voltage as load varies. Discrete steps, with deadband and time delay.
- **ZIP loads** — real loads aren't constant power. The ZIP model splits demand into constant-**Z** (impedance), constant-**I** (current), and constant-**P** (power) fractions: $P = P_0\big(a_Z|V|^2 + a_I|V| + a_P\big)$. Voltage-dependence of load matters enormously near voltage limits, and constant-power loads are what make voltage collapse possible (next section).
- **Distributed / multi-segment lines** — feeders are long and tapped at many points; conductors change gauge along the way. Shunt capacitance and per-segment impedance both matter.

The theme: distribution models are **voltage-sensitive and asymmetric**, where transmission could often assume constant-power, balanced, symmetric elements.

## Typical analyses

What you actually compute once the power flow solves:

- **Voltage profile** — $|V|$ at every bus, checked against limits (commonly $0.95$–$1.05$ pu). Feeders tend to **sag** toward the far end under load; the classic problem is the last customer being under-voltage at peak.
- **Losses** — $\sum I^2R$ across all branches; higher in distribution because of the high-current, high-$R$, low-voltage environment. A direct economic number.
- **Reactive (Q) support** — where to place capacitors or set inverter VAR output to prop up voltage and cut losses (Section 5.5).
- **Voltage stability / collapse** — the **PV (nose) curve**: plot a bus voltage against its load. As load rises, voltage falls; past the **nose** there is *no* solution — the power flow diverges because the network physically cannot deliver more power. Constant-power loads (the P in ZIP) pull you toward the nose; they demand the same power at lower voltage, drawing more current, dropping voltage further.

```
 |V|
 1.0 |****
     |    ***          <- normal operating point (upper branch)
     |       **
     |         *  <- the "nose": maximum deliverable power
     |        *
     |      *      <- lower branch: unstable, not operable
     +----------------- load P
                  P_max
```

## Reverse power flow and DER

For a century, power flowed **one way**: substation → feeder → loads, voltage highest at the source and sagging downstream. **Distributed energy resources (DER)** — rooftop PV, batteries, small wind, EV chargers exporting — break that assumption. When local generation exceeds local demand on a segment, current **reverses**: power flows *back up* the feeder toward the substation.

How it shows up in the model: a DER is a **negative load** (or a PV/PQ bus injecting power). In the injection convention, generation makes $P_i$ negative. When $\sum$(generation) $>\sum$(load) downstream of a point, the branch current there flips sign — that branch is in **reverse power flow**.

Why it's a genuine concern, not a curiosity:

- **Voltage rise.** Normally voltage drops along a feeder; injection makes it *rise*. A sunny midday with heavy PV export can push the far end **above** the upper limit — the mirror image of the classic under-voltage problem. On a high-$R/X$ feeder, real-power injection alone moves voltage significantly (unlike transmission, where it's mostly $Q$).
- **Protection.** Directional assumptions in fuses, relays, and reclosers can be violated; fault current can come from the DER side.
- **Equipment.** Voltage regulators with line-drop compensation can mis-tap when flow reverses (they assume downstream load); transformers may be rated/cooled for one direction.

The detection question in a study is simply: **at which branches, and under which load/generation scenarios, does the sign of $P$ flow reverse, and does any bus voltage leave its band?** This requires running the power flow across scenarios (e.g. min-load + max-PV), which is exactly why time-series and multi-scenario capability matters in distribution tools.

## Voltage support and reactive power

The lever distribution uses to *manage* the voltage problems above — including those caused by reverse flow — is **reactive power $Q$**.

Why $Q$ moves voltage. Along a line of impedance $R + jX$ carrying power $P + jQ$, the approximate voltage drop from sending to receiving end is:

$$ \Delta V \approx \frac{R\,P + X\,Q}{|V|} $$

- On **transmission** ($X \gg R$), the $X\,Q$ term dominates: **voltage is controlled almost entirely by $Q$.** Inject $Q$ (capacitive) to raise voltage; absorb $Q$ (inductive) to lower it.
- On **distribution** ($R$ comparable to $X$), the $R\,P$ term is *also* significant — so **both** real and reactive power shift voltage. This is precisely why DER real-power export raises voltage, and why $Q$ control is necessary but not always sufficient on a feeder.

The tools that supply or absorb $Q$:

- **Capacitor banks** — fixed or switched; supply $Q$ (raise voltage), classic and cheap, but coarse and slow.
- **Smart inverters (DER)** — the PV/battery inverter can source or sink $Q$ continuously and fast, independent of its real-power output, within its apparent-power rating $|S| = \sqrt{P^2 + Q^2}$. Two standard control modes:
  - **Volt-VAR** — inject/absorb $Q$ as a function of local voltage: absorb $Q$ when voltage is high (counter the rise from PV export), supply $Q$ when low. A drooping $Q$-vs-$V$ curve with a deadband.
  - **Volt-Watt** — as a last resort, curtail real-power output $P$ when voltage is still too high after $Q$ is maxed out.
- **On-load tap changers / regulators** — shift the whole downstream profile up or down in discrete steps (Section 4.2).

The key sensitivity a study estimates is $\partial |V| / \partial Q$ at a bus — how many VARs buy how much voltage. On a stiff (low-impedance) bus near the substation, $Q$ barely moves voltage; at a weak feeder end, a modest $Q$ injection has large effect. **Reactive power is "free" voltage support in the sense that it does no net work — but it still costs real losses and inverter capacity, so it's optimised, not lavished.**

> **The Part IV throughline.** Distribution is unbalanced, high-$R/X$, radial, and increasingly two-way. Those four facts are why it needs phase-coordinate models, BFS solvers, voltage-aware load models, and active $Q$ management — and why "just run Newton–Raphson per phase" is not the answer.

\newpage

# Pen-and-paper questions

No computer needed — a pencil, and the reference card on page 2. Answers (with working) start on the next page. Think before you flip.

**Part I — fundamentals**

**Q1.** Write the phasor for $v(t) = 10\cos(\omega t - 60^\circ)$ in both polar and rectangular form.

**Q2.** A signal is given as $i(t) = 5\sin(\omega t + 20^\circ)$. What is its phasor (cosine reference)?

**Q3.** Add $v_1 = 3\cos\omega t$ and $v_2 = 4\cos(\omega t + 90^\circ)$ using phasors. Give the resulting amplitude and phase.

**Q4.** A coil has $L = 50$ mH. At 50 Hz, what is its impedance $Z_L$ (magnitude and angle)?

**Q5.** A load draws current that **lags** its voltage by $30^\circ$. The voltage is $230\angle 0^\circ$ V (RMS) and the current magnitude is $10$ A. Compute $S$, $P$, $Q$, and the power factor. Is the load absorbing or supplying VARs?

**Q6.** Without a calculator, roughly: a $230$ V RMS sinusoid — what is its peak value, and what is the peak value of a $230$ V DC source? Why do the two deliver the same heat to a resistor?

**Q7.** An impedance is $Z = 3 + j4\ \Omega$. Find its admittance $Y = G + jB$. (Note $G \neq 1/3$.)

**Part II — network modelling**

**Q8.** Two buses are joined by a single line of impedance $Z = j0.1$ pu (no shunts). Write the $2\times2$ $Y_\text{bus}$.

**Q9.** For each bus, name the type (slack / PV / PQ) and state which two of $\{|V|, \theta, P, Q\}$ are known: (a) the grid-connection substation of a feeder; (b) a house with a fixed 4 kW, 0.95-lagging load; (c) a synchronous generator set to hold 1.02 pu and deliver 50 MW.

**Q10.** Why must every power-flow case have **exactly one** slack bus — not zero, not two? Answer in terms of (i) angle reference and (ii) power balance.

**Part III — power-flow methods**

**Q11.** Newton–Raphson converges in 3–5 iterations almost regardless of network size, while Gauss–Seidel needs many more and slows on large systems. In one sentence each, why?

**Q12.** DC power flow assumes $R \approx 0$. Explain in one or two sentences why this makes it unsafe to use on an 11 kV distribution feeder.

**Q13.** A feeder is radial. Sketch in words the two half-sweeps of backward/forward sweep and state what each one computes.

**Part IV — distribution**

**Q14.** Why can't you analyse an unbalanced three-phase feeder by solving a single phase and multiplying by three, the way transmission often does?

**Q15.** A long feeder has all its load at the far end. Under heavy load, is the far-end voltage higher or lower than the substation? Now the customer installs a large rooftop PV array that, at noon, generates far more than the local load. What happens to the far-end voltage at noon, and why is this the "mirror image" of the heavy-load case?

**Q16.** Using $\Delta V \approx (RP + XQ)/|V|$: on a transmission line ($X \gg R$), which of $P$ or $Q$ controls voltage? On a distribution feeder ($R \approx X$), why does real-power **export** from PV raise voltage even before any $Q$ is involved?

**Q17.** A smart inverter is rated $|S| = 5$ kVA. At noon it is exporting $P = 4$ kW of real power. How much reactive power $Q$ can it provide for voltage support, and in which direction would it absorb $Q$ to counter a high-voltage condition?

**Q18.** A constant-power (the "P" in ZIP) load sits near the nose of the PV curve. Voltage dips slightly. Explain the vicious circle that can drive the bus toward voltage collapse.

**Q19.** Conceptually: you have $1$ MVAR of capacitive support to place on a feeder. Will it raise voltage more if placed at a "stiff" bus right at the substation, or at a "weak" bus at the far end? What quantity captures this?

\newpage

# Answers

**Q1.** Read the polar form straight off: amplitude $10$, phase $-60^\circ$, so $\mathbf V = 10\angle(-60^\circ)$. Rectangular: $a = 10\cos(-60^\circ) = 10(\tfrac12) = 5$; $b = 10\sin(-60^\circ) = 10(-\tfrac{\sqrt3}{2}) = -5\sqrt3 \approx -8.66$. So $\mathbf V = 5 - j8.66$.

**Q2.** First convert sine to cosine: $\sin(\omega t + 20^\circ) = \cos(\omega t + 20^\circ - 90^\circ) = \cos(\omega t - 70^\circ)$. So $\mathbf I = 5\angle(-70^\circ)$. (Forgetting the $-90^\circ$ is the classic error.)

**Q3.** $\mathbf V_1 = 3\angle 0^\circ = 3 + j0$; $\mathbf V_2 = 4\angle 90^\circ = 0 + j4$. Sum $= 3 + j4$. Magnitude $\sqrt{3^2+4^2} = 5$; phase $\operatorname{atan2}(4,3) \approx 53.1^\circ$. So $v(t) = 5\cos(\omega t + 53.1^\circ)$.

**Q4.** $Z_L = j\omega L = j(2\pi\cdot 50)(0.05) = j\,(314.2)(0.05) = j\,15.7\ \Omega$. Magnitude $\approx 15.7\ \Omega$, angle $+90^\circ$ (pure inductor: voltage leads current by a quarter cycle).

**Q5.** Take voltage as reference $\angle 0^\circ$; current lags by $30^\circ$, so $\mathbf I = 10\angle(-30^\circ)$ A. $\phi = \angle V - \angle I = 0 - (-30^\circ) = +30^\circ$. Then $|S| = |V||I| = 230\times 10 = 2300$ VA. $P = 2300\cos 30^\circ \approx 2300(0.866) \approx 1992$ W. $Q = 2300\sin 30^\circ = 2300(0.5) = 1150$ VAR. Power factor $= \cos 30^\circ \approx 0.866$ lagging. $Q > 0$, so the load **absorbs** VARs (inductive — as expected for a lagging load).

**Q6.** Peak of the sinusoid $= 230\sqrt2 \approx 325$ V. A 230 V DC source has a constant value of 230 V (its "peak" is 230 V). They heat a resistor equally because RMS is *defined* as the DC-equivalent heating value: $P_\text{avg} = V_\text{rms}^2/R$, and the sinusoid's RMS is $325/\sqrt2 = 230$ V. The sinusoid spends time both above and below 230 V; the averaging of $v^2$ lands exactly at the DC value squared.

**Q7.** $|Z|^2 = 3^2 + 4^2 = 25$. $Y = 1/Z = (R - jX)/|Z|^2 = (3 - j4)/25 = 0.12 - j0.16$ S. So $G = 0.12$ S (not $1/3 = 0.33$), $B = -0.16$ S. Inverting a complex number mixes the parts — the real-only-reciprocal intuition fails.

**Q8.** Line admittance $y = 1/Z = 1/(j0.1) = -j10$ pu. Diagonal = sum at each bus = $-j10$; off-diagonal = $-y = +j10$.
$$ Y_\text{bus} = \begin{bmatrix} -j10 & +j10 \\ +j10 & -j10 \end{bmatrix} $$

**Q9.** (a) **Slack** — known $|V|, \theta$ (it's the reference/grid connection). (b) **PQ** — known $P, Q$ (load demand specified; here $P = 4$ kW and $Q$ from the 0.95 PF). (c) **PV** — known $P, |V|$ (holds $1.02$ pu, delivers $50$ MW; $Q$ and $\theta$ solved for).

**Q10.** (i) *Angle reference:* phases are only meaningful relative to something; the slack fixes $\theta = 0$ so the solution is unique. With **zero** slack buses every angle is undetermined (you could rotate them all freely); with **two**, you've over-constrained the reference and generally no consistent solution exists. (ii) *Power balance:* network losses aren't known until the flow is solved, so the total generation needed isn't known in advance. The slack bus is the one allowed to supply "whatever it takes" to balance load + losses. Without one, nothing closes the balance; with two, the split between them is undetermined.

**Q11.** *Newton–Raphson:* it uses the Jacobian (local gradient) so its error squares each step — quadratic convergence, a fixed handful of iterations independent of size. *Gauss–Seidel:* it just re-substitutes one bus at a time with no gradient information, giving linear convergence whose iteration count grows as information propagates slowly across a larger network.

**Q12.** DC power flow assumes lines are lossless ($R \approx 0$) and voltage is controlled by angle alone. On a feeder $R$ is comparable to or larger than $X$, so losses are significant and voltage is driven by both $P$ and $Q$ through the $R$ term — the core assumption is violated and results (especially voltages and losses) can be badly wrong.

**Q13.** *Backward sweep:* start from the leaf nodes with a voltage estimate and accumulate branch currents/powers from the tips inward toward the substation — this computes the current in every branch. *Forward sweep:* start from the substation's known voltage and apply each branch's voltage drop outward to the leaves — this updates every bus voltage. Alternate until voltages stop changing.

**Q14.** Because the phases aren't balanced: single-phase loads, untransposed lines with unequal mutual coupling, and neutral/ground return currents all make the three phases carry different currents and voltages. One phase no longer represents the others, so you must model all three (plus neutral) explicitly in phase coordinates — roughly triple the unknowns.

**Q15.** Under heavy load the far end is **lower** than the substation (voltage sags with distance as load current drops voltage along the line impedance). With large PV export at noon, the far end is **higher** than the substation — the injected power pushes current *back up* the feeder and the voltage drop reverses into a voltage *rise*. It's the mirror image because the sign of the power flow (and hence the sign of $\Delta V$ along the line) has flipped: load pulls the far end down, generation pushes it up, potentially above the upper limit.

**Q16.** On transmission ($X \gg R$), the $XQ$ term dominates $\Delta V \approx (RP + XQ)/|V|$, so **$Q$ controls voltage**. On a feeder $R \approx X$, so the $RP$ term is comparable: real-power **export** makes $P$ negative (injection), flipping the sign of $RP$ and producing a voltage **rise** all on its own — no reactive power required. That's why high-$R/X$ feeders see voltage problems from PV that a transmission engineer's "voltage is a $Q$ problem" intuition would miss.

**Q17.** The inverter's apparent-power budget is $|S| = \sqrt{P^2 + Q^2} \le 5$ kVA. With $P = 4$ kW: $Q \le \sqrt{5^2 - 4^2} = \sqrt{25 - 16} = \sqrt9 = 3$ kVAR available (in either direction). To counter a **high-voltage** condition it should **absorb** $Q$ (act inductively, $Q > 0$ from the grid's view / consuming VARs), which lowers local voltage — the Volt-VAR response to over-voltage.

**Q18.** A constant-power load demands the same $P$ regardless of voltage. If voltage dips, $P = |V||I|\cos\phi$ fixed means the current must **rise** to keep $P$ constant. More current means more voltage drop along the feeder impedance, which lowers voltage further, which forces even more current — a positive feedback loop. Near the nose of the PV curve there's little margin, so this circle can run away until the power flow has no solution: **voltage collapse**.

**Q19.** It raises voltage far more at the **weak** far-end bus. A stiff bus near the substation has low impedance back to the source, so injected $Q$ barely changes its voltage; a weak bus has high impedance, so the same $Q$ produces a large $\Delta V$. The capturing quantity is the **voltage sensitivity** $\partial |V|/\partial Q$ (large at weak buses, small at stiff ones) — essentially the Thévenin reactance seen at that bus.

\newpage

# One-page recap

- A sinusoid is two numbers (amplitude, phase) once $\omega$ is fixed; a **phasor** $V_m\angle\phi$ packs them into one complex number, and $d/dt \to {\times}j\omega$ turns calculus into algebra.
- **Impedance** $Z = R + jX$ is the complex Ohm's law; $j$ encodes the $\pm 90^\circ$ of L and C.
- **Complex power** $S = \mathbf V\mathbf I^* = P + jQ$. $P$ does work; $Q$ sloshes — but $Q$ is the lever for voltage.
- The network is $\mathbf I = Y_\text{bus}\mathbf V$; build $Y_\text{bus}$ by inspection. Power flow is nonlinear because we know $S$, not $\mathbf I$.
- **Bus types** assign knowns/unknowns: one slack (reference + balance), PV (generators), PQ (loads).
- Solve it: **DC** (linear, transmission-only), **Gauss–Seidel** (simple, slow), **Newton–Raphson** (quadratic, the transmission standard), **backward/forward sweep** (radial feeders — the distribution standard).
- Distribution is different: **unbalanced** (phase coordinates), **high $R/X$** (both $P$ and $Q$ move voltage), **radial**, and now **two-way** (DER → reverse flow, voltage rise). Manage it with **reactive power** — capacitors and smart-inverter Volt-VAR — sized by the bus voltage sensitivity $\partial|V|/\partial Q$.
