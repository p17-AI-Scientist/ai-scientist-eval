# Question C — Which Processor is Faster (P1 or P2)? By How Much? (10 points)

## Solution

### Step 1: Recall the relevant parameters for each processor

From Parts A and B:

| Processor | CPI (for application A) | Clock frequency |
|---|---:|---:|
| P1 | $\text{CPI}_{P1} = 6.0$ | $f_1$ |
| P2 | $\text{CPI}_{P2} = 7.9$ | $f_2 = 2 \cdot f_1$ (doubled) |

The instruction count $\text{IC}$ is the **same** for both processors, since the compiler produces the same number of instructions for program $A$.

### Step 2: Compare execution times

The CPU execution time is given by:

$$
\text{CPU time} = \frac{\text{IC} \times \text{CPI}}{\text{Clock Rate}} = \text{IC} \times \text{CPI} \times T_{\text{cycle}}
$$

where $T_{\text{cycle}} = 1 / f$ is the clock period.

For P1:
$$
T_{P1} = \frac{\text{IC} \times \text{CPI}_{P1}}{f_1} = \frac{\text{IC} \times 6.0}{f_1}
$$

For P2 (with doubled clock rate, so clock period is halved):
$$
T_{P2} = \frac{\text{IC} \times \text{CPI}_{P2}}{f_2} = \frac{\text{IC} \times 7.9}{2 \cdot f_1}
$$

### Step 3: Compute the speedup

The speedup of P2 over P1 is the ratio of their execution times:

$$
\begin{align*}
\text{Speedup} &= \frac{T_{P1}}{T_{P2}} \\[6pt]
&= \frac{\displaystyle \frac{\text{IC} \times 6.0}{f_1}}{\displaystyle \frac{\text{IC} \times 7.9}{2 \cdot f_1}} \\[6pt]
&= \frac{6.0}{\dfrac{7.9}{2}} \\[6pt]
&= \frac{6.0}{3.95} \\[6pt]
&\approx 1.519
\end{align*}
$$

### Conclusion

$$
\boxed{\text{P2 is faster than P1, by a factor of approximately } \mathbf{1.52\times}.}
$$

In other words, P2 executes application $A$ about **51.9% faster** than P1. Despite having a higher CPI (7.9 vs. 6.0), the doubling of the clock frequency on P2 more than compensates for the increased cycle counts per instruction, resulting in a net performance gain.
