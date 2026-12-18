# Question C: Which Processor is Faster?

## Given

From Questions A and B:

| Processor | CPI   | Clock Frequency Relation |
|---|---|---|
| $P1$ | $6.0$ | Baseline: $f_1$, cycle time $T_1 = 1/f_1$ |
| $P2$ | $7.9$ | Doubled: $f_2 = 2f_1$, cycle time $T_2 = T_1/2$ |

The instruction count (IC) for program A is the same on both processors (same compiler).

## Execution Time Formula

$$\text{Execution Time} = \text{IC} \times \text{CPI} \times \text{Clock Cycle Time}$$

## Computation

Let $T_1$ be the clock cycle time of $P1$. Then $T_2 = \frac{T_1}{2}$ (since $P2$'s clock frequency is doubled).

$$\begin{aligned}
\text{Time}_{P1} &= \text{IC} \times \text{CPI}_{P1} \times T_1 = \text{IC} \times 6.0 \times T_1 \\[6pt]
\text{Time}_{P2} &= \text{IC} \times \text{CPI}_{P2} \times T_2 = \text{IC} \times 7.9 \times \frac{T_1}{2} = \text{IC} \times 3.95 \times T_1
\end{aligned}$$

## Comparison

$$\frac{\text{Time}_{P1}}{\text{Time}_{P2}} = \frac{\text{IC} \times 6.0 \times T_1}{\text{IC} \times 3.95 \times T_1} = \frac{6.0}{3.95} = \frac{120}{79} \approx 1.52$$

## Interpretation

$P2$ executes program A **faster** than $P1$.

$P2$ is faster by a factor of $\frac{120}{79} \approx \boxed{1.52\times}$ (or about **52% faster**).

Equivalently, the speedup of $P2$ over $P1$ is:

$$\text{Speedup} = \frac{\text{Time}_{P1}}{\text{Time}_{P2}} = \frac{120}{79} \approx 1.52$$

## Why $P2$ Wins Despite Higher CPI

Although $P2$ has a higher CPI (7.9 vs. 6.0) because instructions require more cycles, the doubled clock frequency (half the cycle time) more than compensates. The effective cost per instruction on $P2$ is $7.9 \times \frac{T_1}{2} = 3.95 \cdot T_1$, compared to $6.0 \cdot T_1$ on $P1$.
