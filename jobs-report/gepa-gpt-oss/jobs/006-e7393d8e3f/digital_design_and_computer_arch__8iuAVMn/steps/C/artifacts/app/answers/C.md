# Question C – Which processor is faster?

## 1. Data recap
| Processor | Clock frequency | CPI (application A) |
|-----------|----------------|----------------------|
| **P1**    | **f** (baseline) | **6.0** |
| **P2**    | **2 f** (double) | **7.9** |

The clock period is the reciprocal of the frequency:
- $T_{\text{P1}} = \frac{1}{f}$
- $T_{\text{P2}} = \frac{1}{2f}$

## 2. Instruction‑level execution time
The time to execute one instruction is:
$$\text{Time per instruction} = \text{CPI}\times\text{Clock period}$$

- **P1**: $\displaystyle t_{\text{P1}} = 6.0 \times \frac{1}{f}=\frac{6}{f}$
- **P2**: $\displaystyle t_{\text{P2}} = 7.9 \times \frac{1}{2f}=\frac{7.9}{2f}=\frac{3.95}{f}$

Because $\frac{3.95}{f} < \frac{6}{f}$, **P2 executes each instruction faster**.

## 3. Speedup (how much faster?)
$$\text{Speedup}=\frac{t_{\text{P1}}}{t_{\text{P2}}}=\frac{6/f}{3.95/f}=\frac{6}{3.95}\approx1.52$$

So P2 is about **1.52 × faster** than P1 (≈ 52 % improvement in execution time).

## 4. Interpretation
Even though P2 has a higher CPI (7.9 vs 6.0), the doubled clock frequency more than compensates, resulting in a lower per‑instruction time. Consequently, for the same program (same instruction count), the overall execution time on P2 is roughly 48 % of that on P1.
