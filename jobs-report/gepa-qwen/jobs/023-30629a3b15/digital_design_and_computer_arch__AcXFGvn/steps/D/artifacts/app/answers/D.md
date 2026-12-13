# Solution to Question D — Which Design to Choose?

## Given Data

**Baseline P1 instruction-type CPIs:**

| Instruction Type | CPI | Fraction |
|:---:|:---:|:---:|
| Load  | 10  | 0.20 |
| Store | 8   | 0.20 |
| Arithmetic | 4 | 0.50 |
| Branch | 4   | 0.10 |

**Baseline CPI:** $\text{CPI}_{\text{base}} = 6.00$

## Design Option 1 — Faster Branch Execution Unit

The branch latency is reduced by a factor of 4:

$$\text{CPI}_{\text{branch}} = \frac{4}{4} = 1.0$$

All other CPIs remain unchanged. The new average CPI is:

$$
\begin{aligned}
\text{CPI}_1 &= 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 1 \\
&= 2.00 + 1.60 + 2.00 + 0.10 \\
&= \boxed{5.70}
\end{aligned}
$$

CPI reduction: $6.00 - 5.70 = 0.30$

## Design Option 2 — Faster Memory Device

The memory operation latencies are reduced by a factor of 2:

$$\text{CPI}_{\text{load}} = \frac{10}{2} = 5.0, \qquad \text{CPI}_{\text{store}} = \frac{8}{2} = 4.0$$

All other CPIs remain unchanged. The new average CPI is:

$$
\begin{aligned}
\text{CPI}_2 &= 0.20 \times 5 + 0.20 \times 4 + 0.50 \times 4 + 0.10 \times 4 \\
&= 1.00 + 0.80 + 2.00 + 0.40 \\
&= \boxed{4.20}
\end{aligned}
$$

CPI reduction: $6.00 - 4.20 = 1.80$

## Comparison

| Design | Average CPI | CPI Reduction |
|:---|:---:|:---:|
| Baseline P1 | 6.00 | — |
| Option 1 (faster branch) | 5.70 | $-0.30$ |
| Option 2 (faster memory) | **4.20** | **$-1.80$** |

Option 2 yields a **much larger CPI reduction** (1.80 vs 0.30), a **6× greater improvement**. This is because:

- Memory operations (load + store) account for **40%** of all instructions and have **high base CPIs** (10 and 8). Halving both has a large impact.
- Branches only account for **10%** of instructions, so even a 4× speedup yields a modest improvement.

## Answer

**Choose the faster memory device (Option 2).** It reduces the CPI from 6.00 to **4.20**, a significant 30% reduction, compared to only 5.70 (5% reduction) from the faster branch unit.
