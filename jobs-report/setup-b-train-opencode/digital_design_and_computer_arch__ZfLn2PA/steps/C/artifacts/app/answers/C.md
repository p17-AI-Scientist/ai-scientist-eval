# Solution to Question C: Comparing $P1$ and $P2$

## Execution Time Formula

The execution time for an application is given by:

$$T = \text{CPI} \times \text{IC} \times T_{\text{clock}}$$

where:
- **CPI** — average cycles per instruction.
- **IC** — total instruction count (same for $P1$ and $P2$, since the compiler is unchanged).
- $T_{\text{clock}}$ — clock cycle time (the period; the reciprocal of the clock frequency).

## Execution Time for $P1$

From Questions A and B:

- $\text{CPI}_{P1} = 6.0$
- Let $T_1$ denote the clock cycle time of $P1$.

$$T_{P1} = 6.0 \times \text{IC} \times T_1$$

## Execution Time for $P2$

From Questions B and the problem statement:

- $\text{CPI}_{P2} = 7.9$
- $P2$ has **double** the clock frequency of $P1$, so the clock cycle time is halved: $T_{P2} = \dfrac{T_1}{2}$.

$$T_{P2} = 7.9 \times \text{IC} \times \frac{T_1}{2} = 3.95 \times \text{IC} \times T_1$$

## Comparison

The ratio of execution times:

$$\frac{T_{P2}}{T_{P1}} = \frac{3.95 \times \text{IC} \times T_1}{6.0 \times \text{IC} \times T_1} = \frac{3.95}{6.0} = \frac{7.9}{12.0} \approx 0.6583$$

Since $T_{P2} < T_{P1}$, **$P2$ is faster**.

The speedup of $P2$ over $P1$:

$$\text{Speedup} = \frac{T_{P1}}{T_{P2}} = \frac{12.0}{7.9} \approx \boxed{1.52\times}$$

## Conclusion

**Processor $P2$ is faster than $P1$ by a factor of approximately 1.52×** (or equivalently, $P2$ executes application $A$ in about 65.8% of the time that $P1$ requires).

Although $P2$ incurs a higher CPI (7.9 vs. 6.0) due to the increased instruction latencies, its doubled clock frequency more than compensates, resulting in net performance improvement.
