# Performance Evaluation (II) — Solution to Question D

## Problem Statement (Recap — Processor $P1$)

| Instruction Type | Fraction | CPI on $P1$ |
|---|---|---|
| Load   | 20 % (0.20) | 10 |
| Store  | 20 % (0.20) | 8  |
| Arithmetic | 50 % (0.50) | 4 |
| Branch   | 10 % (0.10) | 4 |

Baseline CPI of $P1$: $0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 4 = \mathbf{6.00}$.

We must choose **between two mutually exclusive hardware enhancements**:

1. **Faster branch unit**: branch CPI is reduced by a factor of 4 (only affects branch instructions).
2. **Faster memory device**: load and store CPIs are each reduced by a factor of 2 (affects load and store instructions).

We evaluate the resulting CPI for each option and pick the lower one (lower CPI → faster execution, since the instruction count and clock frequency are unchanged).

---

## Option 1 — Faster Branch Execution Unit

The branch latency is reduced by a factor of 4:

$$C_{\text{branch},\,P1'} = \frac{4}{4} = 1$$

All other latencies stay the same. The new CPI is:

$$
\begin{align*}
\text{CPI}_{\text{branch}} &= 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 1 \\
&= 2.00 + 1.60 + 2.00 + 0.10 \\
&= \mathbf{5.70}
\end{align*}
$$

Speedup relative to $P1$: $\displaystyle \frac{6.00}{5.70} \approx 1.053\times$.

---

## Option 2 — Faster Memory Device

Memory operations (load and store) are reduced by a factor of 2:

$$C_{\text{load},\,P1''} = \frac{10}{2} = 5, \qquad C_{\text{store},\,P1''} = \frac{8}{2} = 4$$

All other latencies stay the same. The new CPI is:

$$
\begin{align*}
\text{CPI}_{\text{memory}} &= 0.20 \times 5 + 0.20 \times 4 + 0.50 \times 4 + 0.10 \times 4 \\
&= 1.00 + 0.80 + 2.00 + 0.40 \\
&= \mathbf{4.20}
\end{align*}
$$

Speedup relative to $P1$: $\displaystyle \frac{6.00}{4.20} = \frac{10}{7} \approx 1.429\times$.

---

## Comparison and Choice

| Design | Resulting CPI | Speedup over $P1$ |
|---|---|---|
| Baseline $P1$ | 6.00 | 1.00× |
| Faster branch unit | 5.70 | ≈ 1.05× |
| Faster memory device | 4.20 | ≈ 1.43× |

The faster memory device gives a **much larger improvement** because load and store instructions together account for **40 %** of the instruction mix, whereas branches account for only **10 %**. Even though the branch speedup is more dramatic (4× vs. 2×), the much broader impact of the memory improvement wins decisively.

## Answer

**Choose the faster memory device.** It yields a CPI of **4.20** compared to 5.70 for the faster branch unit, delivering a speedup of approximately **1.43×** versus only **1.05×**.
