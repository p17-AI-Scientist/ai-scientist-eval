# Answer to Question D

## Problem recap

- Processor **P1** (baseline) instruction latencies:
  - Load: **10** cycles
  - Store: **8** cycles
  - Arithmetic: **4** cycles
  - Branch: **4** cycles
- Instruction mix for application **A**:
  - Load: 20 % (0.20)
  - Store: 20 % (0.20)
  - Arithmetic: 50 % (0.50)
  - Branch: 10 % (0.10)
- Two possible enhancements, each using the same extra chip area:
  1. **Faster branch execution unit** – branch latency reduced by a factor of 4.
  2. **Faster memory device** – latency of **both** load and store instructions reduced by a factor of 2.
- Clock frequency remains unchanged; therefore performance improvement is measured solely by the resulting **CPI** (cycles per instruction).

---

## Option 1 – Faster branch unit

Branch latency is divided by 4:

\[\text{Branch cycles}_{\text{new}} = \frac{4}{4}=1\]

All other instruction latencies stay the same.

CPI calculation (weighted average):

\[
\begin{aligned}
\text{CPI}_{\text{branch‑fast}} &= 0.20\times10 \;+\; 0.20\times8 \;+\; 0.50\times4 \;+\; 0.10\times1 \\
&= 2.0 \;+\; 1.6 \;+\; 2.0 \;+\; 0.1 \\
&= **5.7**\text{ cycles/instruction}
\end{aligned}
\]

---

## Option 2 – Faster memory device

Both load and store latencies are halved:

\[\text{Load cycles}_{\text{new}} = \frac{10}{2}=5\]
\[\text{Store cycles}_{\text{new}} = \frac{8}{2}=4\]

Branch and arithmetic latencies stay at 4 cycles.

CPI calculation:

\[
\begin{aligned}
\text{CPI}_{\text{mem‑fast}} &= 0.20\times5 \;+\; 0.20\times4 \;+\; 0.50\times4 \;+\; 0.10\times4 \\
&= 1.0 \;+\; 0.8 \;+\; 2.0 \;+\; 0.4 \\
&= **4.2**\text{ cycles/instruction}
\end{aligned}
\]

---

## Comparison & decision

| Design option | Resulting CPI |
|---------------|----------------|
| Faster branch unit | 5.7 |
| Faster memory device | **4.2** |

A lower CPI directly translates to a shorter average instruction execution time (since the clock period is unchanged).  Therefore the **memory‑device enhancement yields better overall performance**.

### Choice

**Select the faster memory device** (reducing load/store latencies by a factor of 2). This option reduces the CPI from the original 6.0 to 4.2, a **30 % improvement** over the baseline and a **26 % improvement** relative to the branch‑unit option.

---

*All reasoning follows from the given instruction mix, the specified latency reductions, and the definition of CPI. No external resources were consulted.*