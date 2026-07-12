---
title: "AC Power Flow — Part III: Power-Flow Methods"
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

Part II left us staring at a circle we couldn't break: the current a bus draws depends on its voltage, but its voltage is what we're trying to find. **This document is where we actually solve for the voltages** — the power-flow (load-flow) problem.

Stated cleanly: *given the network $Y_\text{bus}$, the slack voltage, and the specified power injection at every other bus, find every bus voltage magnitude and angle.* Once you have those, every line current, every line flow, and every loss follows by simple substitution. The obstacle is that the governing equations are **nonlinear** (Part II), so instead of one matrix solve we must either **approximate** the nonlinearity away or **iterate** toward the answer.

We'll meet four methods, in order of increasing honesty, and then do the one that fits our radial feeder — **backward/forward sweep** — by hand, watching the far-end voltage sag. Here's the feeder again, carried from Part II:

```
   (1) Substation ──Z12── (2) Mid ──Z23── (3) End
       slack             PQ load          PQ load
       V1 = 1.0∠0°       S2 = 0.20+j0.10  S3 = 0.50+j0.30   (pu)

   Z12 = 0.02 + j0.04     Z23 = 0.04 + j0.08   (pu)
   y12 = 10 - j20         y23 = 5 - j10
```

# The power-flow equations

Expand $S_i = \mathbf V_i \mathbf I_i^*$ with $\mathbf I = Y_\text{bus}\mathbf V$ and you get the injection at each bus written out in magnitudes and angles (with $Y_{ik} = G_{ik} + jB_{ik}$ and $\theta_{ik} = \theta_i - \theta_k$):

$$ P_i = \sum_k |V_i||V_k|\big(G_{ik}\cos\theta_{ik} + B_{ik}\sin\theta_{ik}\big) $$
$$ Q_i = \sum_k |V_i||V_k|\big(G_{ik}\sin\theta_{ik} - B_{ik}\cos\theta_{ik}\big) $$

Don't be alarmed — you rarely plug into these by hand. Their job is to show *why the problem is hard*: every equation mixes products of unknown magnitudes with sines and cosines of unknown angles. There's no isolating $\mathbf V$. A solver's entire personality is **how** it copes with that.

\newpage

# DC power flow — the fast lie

The quickest thing you can do is refuse to solve the nonlinear problem at all, by assuming it away. Three assumptions, each roughly true **on transmission**:

1. Line resistance is negligible next to reactance, $R \approx 0$ — lines are treated as lossless.
2. Every voltage magnitude is flat at $1.0$ pu.
3. Angle differences are small, so $\sin\theta_{ik} \approx \theta_{ik}$ and $\cos\theta_{ik} \approx 1$.

Now watch the trigonometry collapse. Start from the exact real-power injection and apply the three assumptions *one at a time* — this is the whole trick, and it's worth seeing done rather than asserted:

$$ P_i = \sum_k |V_i||V_k|\big(G_{ik}\cos\theta_{ik} + B_{ik}\sin\theta_{ik}\big) \qquad\text{(exact)} $$

**Assumption 1 — $R \approx 0$ kills conductance.** A branch admittance is $y = 1/(R+jX)$, whose real part is $G = R/(R^2+X^2)$ and imaginary part $B = -X/(R^2+X^2)$. Let $R \to 0$ and $G \to 0$ while $B \to -1/X$. The entire $G\cos\theta$ term vanishes:

$$ P_i \approx \sum_k |V_i||V_k|\,B_{ik}\sin\theta_{ik} $$

**Assumption 2 — flat voltages $|V| \approx 1$.** Every magnitude product becomes $1$:

$$ P_i \approx \sum_k B_{ik}\sin\theta_{ik} $$

**Assumption 3 — small angles, $\sin\theta_{ik} \approx \theta_{ik} = \theta_i - \theta_k$.** (The $k = i$ term has $\theta_{ii} = 0$, so it drops out.) Writing each line's susceptance as $B_{ik} = 1/X_{ik}$:

$$ \boxed{\;P_i \approx \sum_{k\neq i} \frac{\theta_i - \theta_k}{X_{ik}}\;} $$

Read that last line: the real power flowing from bus $i$ toward bus $k$ is just the **angle difference divided by the line reactance**. No products of unknowns, no sines — every term is *linear* in the angles. Stack one such equation per bus and you have a linear system,

$$ \mathbf P = B\,\boldsymbol\theta, $$

where $B$ is built by the same by-inspection stamping rule as $Y_\text{bus}$ (Part II), but on the quantity $1/X$: diagonal $B_{ii} = \sum_{k} 1/X_{ik}$ (sum of the reciprocal reactances of lines at bus $i$), off-diagonal $B_{ik} = -1/X_{ik}$. One matrix solve, no iteration, guaranteed to "converge" (there's nothing to converge — it's linear). This is why grid operators use it for contingency screening and electricity-market clearing, where speed beats precision and only real-power flows matter.

> **Do not trust it on a feeder.** Assumption 1 is simply *false* in distribution: feeder resistance is comparable to — sometimes larger than — reactance. Throwing away $R$ throws away both the losses *and* the mechanism (the $RP$ term, Part IV) by which real power moves voltage on a feeder. DC power flow is a transmission tool; on an 11 kV line it can be badly, confidently wrong. Know it for context; reach for something honest below.

# Gauss–Seidel — the first honest solver

Keep the full nonlinear equation and just rearrange it to isolate one bus's voltage. Start from bus $i$'s row of $\mathbf I = Y_\text{bus}\mathbf V$, and split off its own diagonal term:

$$ I_i = \sum_k Y_{ik}\mathbf V_k = Y_{ii}\mathbf V_i + \sum_{k\neq i} Y_{ik}\mathbf V_k. $$

Now substitute the current we actually know in terms of power, $I_i = (S_i^\text{inj}/\mathbf V_i)^* = S_i^\text{inj}{}^{*}/\mathbf V_i^*$, and solve the line above for $\mathbf V_i$:

$$ \boxed{\;\mathbf V_i = \frac{1}{Y_{ii}}\left(\frac{S_i^\text{inj}{}^{*}}{\mathbf V_i^*} - \sum_{k\neq i} Y_{ik}\mathbf V_k\right)\;} $$

It's still circular ($\mathbf V_i$ appears on both sides — once plainly, once buried in $1/\mathbf V_i^*$), but now it's a *recipe*: guess all voltages (a **flat start** — every unknown bus set to $1\angle 0^\circ$, the slack's value), then sweep bus by bus computing a fresh $\mathbf V_i$ from the latest values of everything else, and repeat until nothing moves.

**One update, on our feeder.** Start flat: $\mathbf V = [1,\,1,\,1]$. Update bus 2, whose injected power is $S_2^\text{inj} = -0.20 - j0.10$ (load, so negative). With $Y_{22} = 15 - j30$, $Y_{21} = -10+j20$, $Y_{23} = -5+j10$:

$$ \mathbf V_2 = \frac{1}{15 - j30}\left(\frac{-0.20 + j0.10}{1} - \big[(-10+j20)(1) + (-5+j10)(1)\big]\right) $$
$$ = \frac{(-0.20 + j0.10) - (-15 + j30)}{15 - j30} = \frac{14.8 - j29.9}{15 - j30} = 0.9947 - j0.0040 $$

so $|\mathbf V_2| = 0.9947$ after one touch. Keep sweeping and it crawls toward the true answer.

> **Simple, but slow.** Gauss–Seidel is a few lines of code and sips memory, which is why it's the classic teaching solver. But it only ever passes information one bus at a time, so it converges **linearly** and the iteration count balloons on large systems. Our tiny feeder takes it about **two dozen** sweeps to settle — a Jacobian method would need a handful. Good for understanding *the idea of iterating*; rarely the production choice.

# Newton–Raphson — the transmission workhorse

The professional AC solver reframes power flow as *drive the mismatch to zero*. Define, at each bus, how far the calculated injection sits from the specified one:

$$ \Delta P_i = P_i^\text{spec} - P_i(\mathbf V, \boldsymbol\theta), \qquad \Delta Q_i = Q_i^\text{spec} - Q_i(\mathbf V, \boldsymbol\theta) $$

Then take a multidimensional Newton step: linearise the mismatch with the matrix of partial derivatives — the **Jacobian** $J$ — and solve for the correction to apply:

$$ \begin{bmatrix} \Delta P \\ \Delta Q \end{bmatrix} = \underbrace{\begin{bmatrix} \partial P/\partial\theta & \partial P/\partial|V| \\ \partial Q/\partial\theta & \partial Q/\partial|V| \end{bmatrix}}_{J} \begin{bmatrix} \Delta\theta \\ \Delta|V| \end{bmatrix} $$

Solve for $[\Delta\theta,\ \Delta|V|]$, update the voltages, rebuild $J$, repeat.

> **Why it wins where it wins.** Newton's method squares its error each step, so the number of correct digits roughly **doubles per iteration** — it lands in 3–5 iterations almost regardless of system size. That quadratic convergence is worth the price: forming and factorising the Jacobian every step. Virtually every transmission tool runs some flavour of this. We won't hand-crank a Jacobian here — the point is the *idea* (follow the local slope straight at "mismatch = 0"), not the bookkeeping.

Newton–Raphson can *struggle* on distribution feeders, though: their high $R/X$ ratios and near-radial structure make the Jacobian poorly conditioned. Which is the cue for the method our feeder actually wants.

\newpage

# Backward/forward sweep — the radial solver

A radial feeder is a tree: one source, and exactly one path from the source to any bus. That structure lets us drop the matrix machinery entirely and just push currents and voltages along the branches. Two half-sweeps, alternated:

1. **Backward sweep** (leaves → source). With the present voltage estimate, turn each load into a current $\mathbf I = (S/\mathbf V)^*$, then add currents up the tree so each branch carries the total current feeding everything downstream of it.
2. **Forward sweep** (source → leaves). Starting from the known slack voltage, subtract each branch's voltage drop $\mathbf I_\text{branch} Z_\text{branch}$ as you walk outward, updating every bus voltage.

Repeat until the voltages stop moving — in practice, until the largest change between sweeps, $\max_i\,\big|\mathbf V_i^{(k+1)} - \mathbf V_i^{(k)}\big|$, drops below a tolerance such as $10^{-6}$ pu. No Jacobian, no matrix to factorise, and it shrugs off the high $R/X$ that troubles Newton–Raphson. **This is the method most distribution tools — OpenDSS included — actually use.**

## Iteration 1, fully by hand

Start flat: $\mathbf V_2 = \mathbf V_3 = 1.0$. Slack $\mathbf V_1 = 1.0$ throughout.

**Backward — load currents** (injected powers are the loads, drawn out):

$$ \mathbf I_2 = \left(\frac{0.20 + j0.10}{1.0}\right)^{\!*} = 0.20 - j0.10, \qquad \mathbf I_3 = \left(\frac{0.50 + j0.30}{1.0}\right)^{\!*} = 0.50 - j0.30 $$

**Backward — branch currents.** Branch 2–3 carries only load 3; branch 1–2 carries loads 2 and 3:

$$ \mathbf I_{23} = \mathbf I_3 = 0.50 - j0.30, \qquad \mathbf I_{12} = \mathbf I_2 + \mathbf I_3 = 0.70 - j0.40 $$

**Forward — voltage drops.** Walk out from the substation:

$$ \mathbf V_2 = \mathbf V_1 - \mathbf I_{12}Z_{12} = 1.0 - (0.70 - j0.40)(0.02 + j0.04) $$

Multiply the drop: $(0.70 - j0.40)(0.02 + j0.04) = 0.014 + j0.028 - j0.008 - j^2 0.016 = 0.030 + j0.020$. So

$$ \mathbf V_2 = 1.0 - (0.030 + j0.020) = 0.970 - j0.020 \quad\Rightarrow\quad |\mathbf V_2| = 0.9702,\ \angle -1.18^\circ $$

$$ \mathbf V_3 = \mathbf V_2 - \mathbf I_{23}Z_{23} = (0.970 - j0.020) - (0.50 - j0.30)(0.04 + j0.08) $$

The drop: $(0.50 - j0.30)(0.04 + j0.08) = 0.020 + j0.040 - j0.012 + 0.024 = 0.044 + j0.028$. So

$$ \mathbf V_3 = (0.970 - j0.020) - (0.044 + j0.028) = 0.926 - j0.048 \quad\Rightarrow\quad |\mathbf V_3| = 0.9273,\ \angle -2.97^\circ $$

One sweep and the shape of the answer is already visible: voltage falls with distance from the substation, and it falls **fastest on the heavily loaded outer branch**.

## Iterations 2 onward — let it converge

Feed $\mathbf V_2, \mathbf V_3$ from iteration 1 back into the backward sweep (the load currents shift slightly because the voltages did) and repeat. The arithmetic is the same shape; here's what the solver produces:

| Iteration | $|\mathbf V_2|$ (∠°) | $|\mathbf V_3|$ (∠°) |
|---|---|---|
| flat start | 1.0000 (0.00) | 1.0000 (0.00) |
| 1 | 0.9702 (−1.18) | 0.9273 (−2.97) |
| 2 | 0.9674 (−1.18) | 0.9194 (−2.97) |
| 3 | 0.9671 (−1.19) | 0.9188 (−2.99) |
| 4 | 0.9671 (−1.19) | 0.9187 (−2.99) |

It's essentially converged by iteration 3 — four significant figures locked. The **solved voltage profile** of our feeder is:

$$ \boxed{\;\mathbf V_1 = 1.000\angle 0^\circ, \quad \mathbf V_2 = 0.967\angle{-1.19^\circ}, \quad \mathbf V_3 = 0.919\angle{-2.99^\circ}\ \text{pu}\;} $$

> **Read what it's telling you.** The far-end voltage has sagged to **0.919 pu** — below the usual $0.95$ lower limit. Under this load, *the last customer on the feeder is under-voltage.* Nothing went wrong in the maths; this is the feeder honestly reporting a real operating problem. Notice also how quickly a well-matched method converges (4 sweeps) versus Gauss–Seidel's two dozen — and that we never built a single matrix. Fitting the method to the network's structure is most of the craft.

\newpage

# Pen-and-paper questions

**Q1.** In one sentence each: why does Newton–Raphson converge in a fixed handful of iterations regardless of size, while Gauss–Seidel slows down as the network grows?

**Q2.** DC power flow assumes $R \approx 0$. Give two distinct things this assumption throws away that matter specifically on a distribution feeder.

**Q3.** Sketch, in words, the two half-sweeps of backward/forward sweep and say what each one computes.

**Q4.** In iteration 1 above, the drop across branch 1–2 came out to $0.030 + j0.020$, yet $|\mathbf V_2|$ barely changed from 1.0 while its *angle* moved. Meanwhile the drop across 2–3 was larger. Why does the outer branch drop more, given it carries *less* current than the inner branch?

**Q5.** Suppose you ran Newton–Raphson on this feeder and it failed to converge. Give one structural reason a radial 11 kV feeder can trip up a Jacobian solver, and name the method you'd switch to.

\newpage

# Answers

**Q1.** *Newton–Raphson* uses the Jacobian (the local gradient of the mismatch), so its error squares each step — quadratic convergence, a fixed few iterations independent of size. *Gauss–Seidel* re-substitutes one bus at a time with no gradient information, so it converges linearly and needs more sweeps as information has to propagate across a larger network one bus per sweep.

**Q2.** (i) **Losses:** with $R = 0$ there is no $I^2R$, but feeder losses are significant and are often the whole point of the study. (ii) **The voltage-moving mechanism:** on a feeder, real power shifts voltage through the $RP$ term of $\Delta V \approx (RP + XQ)/|V|$; kill $R$ and you lose the ability to see PV export raising voltage or heavy load sagging it via real power (Part IV). Either alone makes DC power flow unsafe here.

**Q3.** *Backward sweep:* from the leaf buses with a voltage estimate, convert loads to currents and sum them up the tree so each branch carries the current of everything downstream — this gives every branch current. *Forward sweep:* from the substation's known voltage, subtract each branch's voltage drop moving outward — this updates every bus voltage. Alternate until voltages stop changing.

**Q4.** Voltage *drop* is current times impedance. Branch 2–3 carries less current, but its impedance is **twice** that of branch 1–2 ($Z_{23} = 0.04 + j0.08$ vs $Z_{12} = 0.02 + j0.04$), and impedance wins here — the longer, higher-impedance outer section drops more voltage even with the smaller current. (Also: what shows up as *magnitude* sag vs *angle* shift depends on the $R{:}X$ split of the drop relative to the voltage, but the headline is impedance $\times$ current.)

**Q5.** A radial feeder has high $R/X$ ratios and a nearly singular / poorly conditioned Jacobian (long thin topology, weak far-end buses), which can make Newton–Raphson's linear solves unstable or slow to converge. Switch to **backward/forward sweep**, which exploits the radial structure and needs no Jacobian.

\newpage

# What's next

We solved the feeder and it handed us a problem: $\mathbf V_3 = 0.919$ pu, an under-voltage at the far end. That number is the doorway to **Part IV**, where distribution stops being "transmission with smaller numbers" and gets its own physics.

There we'll ask the practical questions a solved power flow lets you answer: *how bad is the sag, and against what limit? How do you fix it — capacitor banks, reactive power from smart inverters? And what happens when the far-end customer bolts on rooftop solar and, one sunny noon, the current on branch 2–3 reverses and the voltage climbs the other way, above the upper limit?* Same feeder, same solver — new lever, new failure mode.
