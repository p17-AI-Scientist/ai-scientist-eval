# Solution to Question D: Choosing Between Two Hardware Enhancements

## Baseline: Processor $P1$

Recall the baseline CPI on $P1$:

| Instruction Type | Fraction $f_i$ | CPI on $P1$ |
|:---:|:---:|:---:|
| Load    | $0.20$ | 10 |
| Store   | $0.20$ | 8 |
| Arithmetic | $0.50$ | 4 |
| Branch  | $0.10$ | 4 |
| **Total CPI** | | **6.0** |

We evaluate each enhancement separately on $P1$ (clock frequency remains unchanged).

---

## Option 1: Faster Branch Execution Unit

The branch latency is reduced by a factor of 4:

$$\text{CPI}_{P1,\text{branch, new}} = \frac{4}{4} = 1$$

Only branch instructions are affected. The new CPI is:

$$
\begin{aligned}
\text{CPI}_{\text{branch-unit}} &= (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 1) \\[6pt]
&= 2.0 + 1.6 + 2.0 + 0.1 \\[6pt]
&= \boxed{5.70}
\end{aligned}
$$

CPI improvement: $6.0 - 5.70 = 0.30$.

---

## Option 2: Faster Memory Device

Memory operations (loads and stores) have their latency reduced by a factor of 2:

$$\text{CPI}_{P1,\text{load, new}} = \frac{10}{2} = 5, \qquad \text{CPI}_{P1,\text{store, new}} = \frac{8}{2} = 4$$

The new CPI is:

$$
\begin{aligned}
\text{CPI}_{\text{memory}} &= (0.20 \times 5) + (0.20 \times 4) + (0.50 \times 4) + (0.10 \times 4) \\[6pt]
&= 1.0 + 0.8 + 2.0 + 0.4 \\[6pt]
&= \boxed{4.20}
\end{aligned}
$$

CPI improvement: $6.0 - 4.20 = 1.80$.

---

## Comparison

| Enhancement | New CPI | CPI Reduction | Speedup (Amdahl's Law) |
|:---|:---:|:---:|:---:|
| Faster branch unit | 5.70 | 0.30 | $6.0 / 5.70 \approx 1.05\times$ |
| Faster memory device | 4.20 | 1.80 | $6.0 / 4.20 \approx 1.43\times$ |

## Conclusion

**Choose the faster memory device.** It reduces the CPI from 6.0 to 4.20, yielding a speedup of approximately **1.43×**, compared to only 1.05× from the faster branch unit.

The memory device is far more beneficial because:
1. **Both** loads and stores are improved (affecting 40% of instructions) rather than only branches (10% of instructions).
2. The individual latency reductions are larger: loads drop by 5 cycles (from 10 to 5) and stores drop by 4 cycles (from 8 to 4), compared to a drop of only 3 cycles for branches.
