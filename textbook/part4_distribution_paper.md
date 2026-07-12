---
title: "AC Power Flow — Part IV: Distribution"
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

Part III solved our feeder and handed back a problem: the far-end voltage sagged to $0.919$ pu, under-voltage for the last customer. **This document is about the problems a solved power flow lets you see, and the levers distribution engineers pull to fix them** — voltage sag, reactive power, capacitor banks, reverse power flow from rooftop solar, and smart-inverter control.

This is where distribution stops being "transmission with smaller numbers." Everything here rests on the same solved feeder from Parts II–III, so keep its picture in mind:

```
   (1) Substation ──Z12── (2) Mid ──Z23── (3) End
   Solved (peak load):  V1 = 1.000∠0°   V2 = 0.967∠−1.2°   V3 = 0.919∠−3.0°  pu
   Z12 = 0.02 + j0.04    Z23 = 0.04 + j0.08    (R/X = 0.5 — resistance matters)
   Loads (peak):  S2 = 0.20 + j0.10    S3 = 0.50 + j0.30   (pu, lagging)
```

# Why distribution is its own beast

Four facts separate a feeder from a transmission line. Each one breaks an assumption transmission engineers take for granted, and together they're why a dedicated tool like OpenDSS exists.

- **Unbalanced three-phase.** Transmission is analysed one phase at a time, assuming the three phases are identical and $120^\circ$ apart — solve one, you know all three. Distribution shatters that: houses are single-phase and tap one phase at a time, lines aren't transposed, and current returns through a neutral/ground. So a feeder is modelled in **phase coordinates** — each "bus" is really 3–4 nodes and $Y_\text{bus}$ is built from $3\times3$ line blocks — roughly **triple** the unknowns. This is the single biggest reason transmission code can't be reused on a feeder.
- **High $R/X$.** Feeder resistance is comparable to reactance (ours: $R/X = 0.5$). This is why DC power flow fails here, and — as we'll see — why *real* power export can move voltage.
- **Radial.** One source, tree-shaped, no loops. It's why backward/forward sweep is the natural solver (Part III), and why voltage marches steadily downhill from the substation.
- **Increasingly two-way.** For a century power flowed substation → load, full stop. Rooftop solar and batteries now push it back the other way — the reverse-flow story below.

We'll spend most of this document on the voltage consequences of the last three; the unbalanced-phase machinery is flagged here and left for a tool to carry.

\newpage

# Reading the sag

The first thing you do with a solved power flow is check the **voltage profile** against limits. The standard band is $0.95$–$1.05$ pu; some jurisdictions use $\pm 6\%$. Our feeder:

```
 |V| (pu)
 1.05 ─────────────────────────────── upper limit
 1.00 ●V1
      │   ╲
 0.95 ┼──────╲────────────────────── lower limit
      │        ●V2 (0.967)
      │            ╲
 0.92 │               ●V3 (0.919)  ✗ under-voltage
      └────┬──────┬──────┬────────── distance
          bus1   bus2   bus3
```

Voltage falls monotonically with distance because every branch drops some voltage carrying the load current beneath it. The **far end sags worst** — the classic distribution problem is the last customer at peak demand. Here $V_3 = 0.919$ breaches the $0.95$ floor: lights dim, motors run hot, and the utility is in violation. The rest of this document is levers to lift that curve.

# The voltage lever: $\Delta V \approx (RP + XQ)/|V|$

Why does voltage drop, and what can raise it? For a line of impedance $R + jX$ carrying power $P + jQ$ to a receiving end at voltage $|V|$, the approximate drop from sending to receiving end is:

$$ \boxed{\;\Delta V \approx \frac{RP + XQ}{|V|}\;} $$

**Where it comes from** (worth seeing, so the $RP$ and $XQ$ aren't magic). Take the receiving-end voltage as the reference, $\mathbf V = |V|\angle 0^\circ$. The current delivering $S = P + jQ$ there is $\mathbf I = (S/\mathbf V)^* = (P - jQ)/|V|$. The exact voltage difference across the line is $\mathbf I Z$:

$$ \mathbf I Z = \frac{(P - jQ)(R + jX)}{|V|} = \frac{(RP + XQ) + j(XP - RQ)}{|V|}. $$

The **real part**, $(RP + XQ)/|V|$, is in line with $\mathbf V$ and accounts for almost all of the *magnitude* change; the imaginary part mostly rotates the angle and is second-order for the magnitude. Keep the real part and you have the boxed formula. Two readings of it:

- **On transmission** ($X \gg R$), the $XQ$ term dominates: **voltage is a reactive-power game.** Inject $Q$ (capacitive) to raise voltage; absorb $Q$ (inductive) to lower it. Real power barely touches voltage.
- **On distribution** ($R \approx X$), the $RP$ term is just as big — so **both** real and reactive power move voltage. This is the fact that makes feeders behave unlike transmission, and it cuts both ways: it's why heavy real load sags voltage, and (soon) why real-power *export* raises it.

Sanity-check it on our feeder's outer branch 2–3, carrying the bus-3 load $P = 0.50$, $Q = 0.30$ with $R = 0.04$, $X = 0.08$, $|V| \approx 0.92$:

$$ \Delta V \approx \frac{(0.04)(0.50) + (0.08)(0.30)}{0.92} = \frac{0.020 + 0.024}{0.92} = \frac{0.044}{0.92} \approx 0.048 \text{ pu} $$

which matches the $0.967 \to 0.919$ drop we solved exactly. The formula isn't just hand-waving — it's a quantitative tool, and notice the $RP$ and $XQ$ contributions here are nearly equal. Halving either would meaningfully lift $V_3$.

\newpage

# Capacitor banks — the classic fix

If $XQ$ is dropping our voltage, the oldest fix is to stop the reactive power ever flowing down the feeder: put the source of VARs *at the load*. A **shunt capacitor bank** supplies reactive power locally ($Q_C > 0$, capacitive), so the lines upstream no longer have to carry it.

Bolt a $Q_C = 0.30$ pu capacitor onto bus 3. It cancels the bus-3 reactive load ($Q_3 = 0.30$) almost exactly, so the reactive current vanishes from **both** lines. Estimate the lift with the same lever, summing the $XQ$ relief along the whole path from source to bus 3 ($X_{12} + X_{23} = 0.04 + 0.08 = 0.12$, $\Delta Q = 0.30$):

$$ \Delta V_\text{rise} \approx \frac{(X_{12}+X_{23})\,\Delta Q}{|V|} = \frac{(0.12)(0.30)}{0.92} \approx 0.039 \text{ pu} $$

Re-solving the full power flow confirms it:

| At bus 3 | No capacitor | $Q_C = 0.15$ | $Q_C = 0.30$ |
|---|---|---|---|
| $|V_3|$ (pu) | 0.919 ✗ | 0.939 | **0.958 ✓** |

The $0.30$-pu bank lifts $V_3$ from $0.919$ to $0.958$ — back inside the band. (In practice: capacitors are cheap and effective but **coarse and slow** — they switch in fixed blocks with time delays, can over-correct at light load, and do nothing for a voltage problem caused by *real* power. Which is exactly the problem that arrives next.)

> **Why a capacitor "makes" voltage.** It doesn't generate real energy — it sloshes reactive power in antiphase to the inductive load (Part I). By sourcing $Q$ right where the load consumes it, the VARs never travel the feeder, the $XQ$ voltage drop disappears, and the profile lifts. Free voltage support, in the energy-ledger sense — though it still costs the line real $I^2R$ losses and switchgear.

\newpage

# Reverse power flow and DER

Now the modern twist. The bus-3 customer installs a large rooftop **PV** array. Model it as a **negative load** — a generator injecting real power, so in the injection convention its $P$ is negative. It's the *same feeder* we've been using; we just change the operating condition to a sunny **noon**, when household demand is low (so the loads drop to a light-load level) but PV output is high:

```
   Same feeder, midday:  S2 = 0.04 + j0.02   S3 = 0.10 + j0.06  (pu)  ← light load
   Rooftop PV at bus 3 injecting P_pv = 1.5 pu (real power)
```

(The peak-load numbers from before were the *evening* condition — high demand, no sun. A feeder must be checked at both extremes; they stress it in opposite directions.)

When the PV's output exceeds everything downstream of a point, the current there **reverses** — power flows *back up* the feeder toward the substation. Re-solving:

| At bus 3 (midday) | No PV | $P_\text{pv} = 1.5$ |
|---|---|---|
| $|V_3|$ (pu) | 0.985 | **1.058 ✗** |
| Real power flow on branch 2→3 | $+0.10$ (toward load) | $-0.49$ (**reversed**) |

Two things happened at once. The branch-2–3 real power flipped sign — that's **reverse power flow**. And the far-end voltage climbed to $1.058$ pu, now breaching the *upper* limit. It's the **mirror image** of the peak-load sag, and the mechanism is the same $\Delta V \approx (RP + XQ)/|V|$ lever: real-power **export** makes $P$ negative, flipping the sign of the $RP$ term from a drop into a **rise**. On a high-$R/X$ feeder this happens from real power *alone*, before any reactive power is involved — the transmission instinct that "voltage is a $Q$ problem" would miss it entirely.

Check the size with the lever. The net real power now pushed back up the feeder from bus 3 is roughly $P_\text{pv} - P_\text{load} = 1.5 - 0.10 = 1.4$ pu, travelling both line resistances ($R_{12} + R_{23} = 0.02 + 0.04 = 0.06$). With $P$ negative (export), the $RP$ term is a rise:

$$ \Delta V_\text{rise} \approx \frac{(R_{12}+R_{23})\,P_\text{export}}{|V|} \approx \frac{(0.06)(1.4)}{1.0} \approx 0.08 \text{ pu}. $$

That's the right sign and the right size — the full solve gives a rise of $+0.073$ pu ($0.985 \to 1.058$). The approximation is rough here (the light reactive loads and the large angle shift eat into it), but it correctly predicts that a few tenths of a pu of real export is enough to push a weak feeder end over the top.

Why utilities genuinely worry about this, beyond the voltage:

- **Protection.** Fuses, relays, and reclosers were set assuming current flows one way. Reverse flow — and fault current arriving *from the DER side* — can defeat their directional logic.
- **Regulators.** Voltage regulators with line-drop compensation assume downstream load and can mis-tap when flow reverses (Part II's transformer tap, pulled the wrong way).
- **Equipment.** Transformers may be rated and cooled for one direction of flow.

The study question is concrete: **at which branches, and under which load/generation scenarios, does $P$ reverse, and does any bus voltage leave its band?** Answering it means running the power flow across scenarios — crucially the worst case for reverse flow is **minimum load + maximum PV** (our midday case), not peak demand. That's why time-series and multi-scenario capability matters in a distribution tool.

\newpage

# Smart inverters: Volt-VAR and Volt-Watt

A capacitor can't fix a *rise* — it only pushes voltage further up. The modern lever is the PV/battery **inverter itself**, which can source or sink reactive power fast and continuously, independent of its real-power output, within its apparent-power rating:

$$ |S| = \sqrt{P^2 + Q^2} \le S_\text{rated} $$

Take our bus-3 inverter exporting $P_\text{pv} = 1.5$ pu with an over-voltage on its hands. To pull voltage **down** it should **absorb** $Q$ (act inductively) — the $XQ$ term now works in reverse. Re-solving with the inverter absorbing reactive power:

| Inverter $Q$ absorbed | 0 | 0.30 | **0.60** |
|---|---|---|---|
| $|V_3|$ (pu) | 1.058 ✗ | 1.021 | **0.981 ✓** |

Absorbing $0.60$ pu of VARs walks $V_3$ from $1.058$ back to $0.981$ — inside the band. Does the inverter have the headroom? With $P = 1.5$ and a rating $S_\text{rated} = 1.8$:

$$ Q_\text{max} = \sqrt{S_\text{rated}^2 - P^2} = \sqrt{1.8^2 - 1.5^2} = \sqrt{0.99} \approx 0.99 \text{ pu} $$

so $0.60$ sits comfortably within budget. This automatic response — *absorb $Q$ when local voltage is high, supply $Q$ when it's low, along a drooping curve with a deadband* — is **Volt-VAR** control, now standard in inverter grid codes. When $Q$ alone can't hold the line (voltage still too high with $Q$ maxed out), the last resort is **Volt-Watt**: curtail real output $P$ — throwing away solar energy to save the voltage.

## How much voltage does a VAR buy? $\partial|V|/\partial Q$

The key sensitivity a study estimates is $\partial|V|/\partial Q$ — how much voltage moves per unit of reactive power injected at a bus. Read it straight off the capacitor table: $Q_C$ from $0$ to $0.30$ lifted $V_3$ by $\approx 0.040$, so

$$ \frac{\partial |V_3|}{\partial Q} \approx \frac{0.040}{0.30} \approx 0.13 \ \text{pu per pu-VAR at bus 3.} $$

That's *large* — bus 3 is **weak** (far from the source, high impedance back to it), so a little $Q$ moves it a lot. At bus 2, closer in, the same VAR would do less; right at the stiff substation it would do almost nothing. The sensitivity is essentially the **Thévenin reactance** seen at the bus. The practical rule: **reactive support does the most good at the weak far end** — put your capacitor or your Volt-VAR inverter where the feeder is weakest.

> **Reactive power is "free" voltage support only in the energy sense.** It does no net work, but it still burns real $I^2R$ losses in the lines and eats inverter capacity you might want for real power. So $Q$ is optimised, not lavished — sized by $\partial|V|/\partial Q$ against the voltage you actually need.

\newpage

# ZIP loads and voltage collapse

One more distribution subtlety: real loads aren't constant power. The **ZIP model** splits a load into constant-impedance (**Z**), constant-current (**I**), and constant-power (**P**) fractions:

$$ P = P_0\big(a_Z |V|^2 + a_I |V| + a_P\big), \qquad a_Z + a_I + a_P = 1 $$

A constant-**Z** load (a heater) *helps* voltage stability: when voltage sags, it politely draws less. A constant-**P** load (anything behind a switched-mode power supply or a motor drive) is the dangerous one — it insists on the *same power* no matter how low the voltage goes, and that's what makes voltage collapse possible.

The picture is the **PV (nose) curve** — bus voltage plotted against the load it's asked to deliver:

```
 |V|
 1.0 |****
     |    ***          ← normal operating point (upper branch)
     |       **
     |         *  ← the "nose": maximum deliverable power
     |        *
     |      *      ← lower branch: unstable, not operable
     +----------------- load P
                  P_max
```

Push the load up and voltage falls; past the **nose** there is simply *no solution* — the network physically cannot deliver more power, and the power flow diverges. A constant-power load drags you toward the nose because of a vicious circle: voltage dips → to hold $P = |V||I|\cos\phi$ fixed the current must **rise** → more current means more $\Delta V$ drop → voltage dips further → current rises again. Near the nose there's no margin left to absorb this, and it runs away to **voltage collapse**. (A power-flow *divergence* on a heavily loaded feeder is often the solver bumping into the nose — not always a bug.)

\newpage

# Pen-and-paper questions

**Q1.** Why can't you analyse an unbalanced three-phase feeder by solving one phase and multiplying by three, the way transmission often does?

**Q2.** A long feeder has all its load at the far end. Under heavy load, is the far-end voltage higher or lower than the substation? Then the customer adds rooftop PV that at noon generates far more than local demand — what happens to the far-end voltage, and why is it the "mirror image" of the heavy-load case?

**Q3.** Using $\Delta V \approx (RP + XQ)/|V|$: on a transmission line ($X \gg R$), which of $P$ or $Q$ controls voltage? On a feeder ($R \approx X$), why does real-power export from PV raise voltage even before any $Q$ is involved?

**Q4.** A smart inverter is rated $|S| = 5$ kVA. At noon it exports $P = 4$ kW. How much $Q$ can it provide for voltage support, and in which direction should it act to counter a high-voltage condition?

**Q5.** You have $0.3$ pu of capacitive support to place on our feeder. Will it raise $V_3$ more if placed at bus 2 or at bus 3? What single quantity captures the difference?

**Q6.** A constant-power load sits near the nose of its PV curve and voltage dips slightly. Walk through the feedback loop that can drive it to collapse. Would a constant-impedance load do the same?

\newpage

# Answers

**Q1.** Because the phases aren't balanced: single-phase house loads, untransposed lines with unequal mutual coupling, and neutral/ground return currents make the three phases carry different currents and voltages. One phase no longer represents the others, so you must model all three (plus neutral) explicitly in phase coordinates — roughly triple the unknowns.

**Q2.** Under heavy load the far end is **lower** (voltage sags with distance as load current drops voltage along the line impedance). With large midday PV export it goes **higher** than the substation — injected power pushes current back up the feeder and the $\Delta V$ turns from a drop into a rise. It's the mirror image because the **sign of the power flow flipped**: load pulls the far end down, generation pushes it up, potentially above the upper limit. On our feeder, $V_3$ went from $0.919$ (peak load) to $1.058$ (midday PV).

**Q3.** On transmission the $XQ$ term dominates, so **$Q$ controls voltage**. On a feeder $R \approx X$, so the $RP$ term is comparable: real-power export makes $P$ negative, flipping the sign of $RP$ into a voltage **rise** — no reactive power needed. High-$R/X$ feeders therefore see voltage problems from PV that a "voltage is a $Q$ problem" transmission instinct would miss.

**Q4.** Budget $|S| = \sqrt{P^2 + Q^2} \le 5$ kVA, so with $P = 4$: $Q \le \sqrt{5^2 - 4^2} = \sqrt{9} = 3$ kVAR available either way. To counter **high** voltage it should **absorb** $Q$ (act inductively / consume VARs), which lowers local voltage — the Volt-VAR response to over-voltage.

**Q5.** It raises $V_3$ more when placed **at bus 3**, the weaker (higher-impedance, further-out) bus — reactive support does the most where the feeder is weakest. The quantity is the **voltage sensitivity** $\partial|V|/\partial Q$, essentially the Thévenin reactance seen at the bus: large at the weak far end, small near the stiff substation. (Placing it at bus 3 also relieves $XQ$ along *both* lines, not just the inner one.)

**Q6.** Constant $P$ means the load demands the same power regardless of voltage. Voltage dips → current must **rise** to keep $P = |V||I|\cos\phi$ fixed → higher current means larger $\Delta V$ drop along the feeder → voltage dips further → current rises again: positive feedback. Near the nose there's no margin, so it can run to **voltage collapse** (the power flow stops converging). A constant-**impedance** load would *not*: as voltage falls it draws proportionally less current, which is self-stabilising.

\newpage

# Where this leaves you

You've now walked the whole chain, on one small feeder: model it ($Y_\text{bus}$, Part II) → solve it (backward/forward sweep, Part III) → read and fix its voltage problems (this document). The distribution throughline, in one breath:

> Distribution is **unbalanced** (phase coordinates), **high-$R/X$** (both $P$ and $Q$ move voltage), **radial** (backward/forward sweep), and increasingly **two-way** (DER → reverse flow and voltage rise). You manage its voltage with **reactive power** — capacitor banks and smart-inverter Volt-VAR — placed where the sensitivity $\partial|V|/\partial Q$ is largest, i.e. the weak far end.

Those four facts are the reason "just run Newton–Raphson per phase" isn't the answer, and why a purpose-built tool exists. **Part V of the curriculum** picks up there — driving **OpenDSS**, which does all of the above (unbalanced, radial, voltage-aware, reverse-flow-capable) on real feeders, now that you've earned the right to trust it because you can do the small cases by hand. Keep the `quick_reference_paper.md` beside you; every recipe used here lives on its lookup cards.
