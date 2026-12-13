# Question C: Which Processor is Faster, and by How Much?

## Given

From Questions A and B:

| Property | Processor $P1$ | Processor $P2$ |
|---|---|---|
| Clock frequency | $f$ | $2f$ (doubled) |
| CPI (for application $A$) | 6.0 | 7.9 |
| Instruction count | $IC$ | $IC$ (same compiler) |

## Solution

Execution time is given by the fundamental performance equation:

$$
\text{Execution Time} = \frac{\text{Instruction Count} \times \text{CPI}}{\text{Clock Rate}}
$$

For **$P1$**:

$$
T_1 = \frac{IC \times 6.0}{f}
$$

For **$P2$** (with clock rate $2f$ and CPI = 7.9):

$$
T_2 = \frac{IC \times 7.9}{2f}
$$

The **speedup** of $P2$ over $P1$ is:

$$
\text{Speedup} = \frac{T_1}{T_2} = \frac{\displaystyle \frac{IC \times 6.0}{f}}{\displaystyle \frac{IC \times 7.9}{2f}} = \frac{6.0 \times 2}{7.9} = \frac{12.0}{7.9} \approx 1.52
$$

Since the speedup is greater than 1, **$P2$ is faster**.

To express the magnitude:

$$
\text{Speedup} = \frac{12.0}{7.9} \approx 1.519
$$

Equivalently, $P2$ takes $\frac{7.9}{12.0} \approx 0.658$ (or **65.8%**) of the execution time of $P1$, meaning $P2$ is approximately **34.2% faster** than $P1$.

## Answer

**$P2$ is faster** than $P1$, by a speedup factor of $\displaystyle\frac{12.0}{7.9} \approx$ **1.52×**.
