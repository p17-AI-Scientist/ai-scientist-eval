# Solution to Question C — Which Processor is Faster?

## Given Data

From parts A and B:

- **P1 CPI:** $6.00$
- **P2 CPI:** $7.90$
- **Instruction Count (IC):** Same for both processors (identical compiler)
- **Clock frequency of P2:** $f_2 = 2f_1$ (double that of P1)
- **Cycle time of P2:** $T_2 = \dfrac{1}{2f_1} = \dfrac{T_1}{2}$ (half that of P1)

## Method

The **execution time** for a program is given by:

$$\text{Execution Time} = \text{IC} \times \text{CPI} \times \text{Cycle Time} = \frac{\text{IC} \times \text{CPI}}{\text{Frequency}}$$

Since the instruction count is identical for both processors, we compare the quantities $\text{CPI} \times \text{Cycle Time}$ (or equivalently, $\text{CPI} / \text{Frequency}$).

## Computation

Let $T_1$ denote the cycle time of $P1$. Then:

$$
\begin{aligned}
\text{Execution Time}_{P1} &= \text{IC} \times 6.00 \times T_1 = 6.00 \cdot \text{IC} \cdot T_1 \\[6pt]
\text{Execution Time}_{P2} &= \text{IC} \times 7.90 \times \frac{T_1}{2} = 3.95 \cdot \text{IC} \cdot T_1
\end{aligned}
$$

Comparing the two:

$$
\frac{\text{Execution Time}_{P1}}{\text{Execution Time}_{P2}} = \frac{6.00 \cdot \text{IC} \cdot T_1}{3.95 \cdot \text{IC} \cdot T_1} = \frac{6.00}{3.95} = \frac{12.00}{7.90} \approx \boxed{1.519}
$$

Equivalently, using frequencies directly:

$$
\begin{aligned}
\text{Speedup}_{P2/P1} &= \frac{\text{Execution Time}_{P1}}{\text{Execution Time}_{P2}} = \frac{\text{CPI}_{P1} / f_1}{\text{CPI}_{P2} / f_2} \\
&= \frac{\text{CPI}_{P1} / f_1}{\text{CPI}_{P2} / (2f_1)} = \frac{2 \times \text{CPI}_{P1}}{\text{CPI}_{P2}} = \frac{2 \times 6.00}{7.90} = \frac{12.00}{7.90} \approx \boxed{1.519}
\end{aligned}
$$

## Answer

**$P2$ is faster** than $P1$.

$P2$ is approximately **1.519× faster** than $P1$ (or about a **51.9% improvement** in execution time).

Even though $P2$ has a higher CPI (7.90 vs 6.00), the doubling of the clock frequency more than compensates for the increased cycle count, resulting in a faster overall execution.
