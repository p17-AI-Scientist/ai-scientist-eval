# Question D: Choosing Between Faster Branch Unit and Faster Memory Device

## Given

Baseline CPIs for $P1$:

| Instruction Class | Cycles | Fraction |
|---|---|---|
| Load      | 10     | $0.20$ |
| Store     | 8      | $0.20$ |
| Arithmetic| 4      | $0.50$ |
| Branch    | 4      | $0.10$ |

**Option 1 — Faster branch execution unit:** branch latency divided by 4 (4 → 1 cycle).

**Option 2 — Faster memory device:** memory-operation latency divided by 2 (load: 10 → 5; store: 8 → 4).

## Evaluation Metric

Since the instruction count and clock frequency are unchanged, the **CPI** directly determines execution time. The design yielding the lower CPI is faster.

## Option 1: Faster Branch Execution Unit

Only branch CPI changes (4 ÷ 4 = 1).

$$\begin{aligned}
\text{CPI}_{\text{branch-unit}} &= (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 1) \\[4pt]
&= 2.0 + 1.6 + 2.0 + 0.1 \\[4pt]
&= \boxed{5.7}
\end{aligned}$$

Reduction from baseline: $6.0 - 5.7 = 0.3$.

## Option 2: Faster Memory Device

Load: 10 ÷ 2 = 5. Store: 8 ÷ 2 = 4.

$$\begin{aligned}
\text{CPI}_{\text{memory}} &= (0.20 \times 5) + (0.20 \times 4) + (0.50 \times 4) + (0.10 \times 4) \\[4pt]
&= 1.0 + 0.8 + 2.0 + 0.4 \\[4pt]
&= \boxed{4.2}
\end{aligned}$$

Reduction from baseline: $6.0 - 4.2 = 1.8$.

## Comparison

| Design                     | New CPI | CPI Reduction |
|---|---|---|
| Baseline $P1$              | 6.0     | —            |
| Faster branch unit         | 5.7     | 0.3          |
| **Faster memory device**   | **4.2** | **1.8**      |

The faster memory device yields a much larger CPI reduction (1.8 vs. 0.3) because:
1. Memory operations (load + store) account for 40% of the instruction mix — four times the branch share (10%).
2. Each memory instruction saves 2–3 cycles on average, while each branch saves only 3 cycles but on far fewer instructions.

## Answer

Choose **the faster memory device**. It reduces CPI to **4.2**, compared to 5.7 with the faster branch unit, giving a **speedup of $\frac{6.0}{4.2} = \frac{10}{7} \approx 1.43\times$** over the baseline $P1$, versus only $\frac{6.0}{5.7} \approx 1.05\times$ for the branch-unit option.
