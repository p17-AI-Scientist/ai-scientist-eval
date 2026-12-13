# Performance Evaluation (II) — Solution to Question C

## Given (from Questions A and B)

| Processor | CPI | Clock Frequency | Clock Cycle Time |
|---|---|---|---|
| $P1$ | $6.00$ | $f$ | $\frac{1}{f}$ |
| $P2$ | $7.90$ | $2f$ | $\frac{1}{2f}$ |

Both processors execute the **same number of instructions** $N$ for program $A$.

## Reasoning

The execution time for an application on a processor is given by the **Performance Equation**:

$$T = \text{Instruction Count} \times \text{CPI} \times \text{Clock Cycle Time}$$

Since both processors execute the same instruction count $N$, we can compare execution times directly:

$$T_{P1} = N \times 6.00 \times \frac{1}{f} = \frac{6.00 \cdot N}{f}$$

$$T_{P2} = N \times 7.90 \times \frac{1}{2f} = \frac{7.90 \cdot N}{2f} = \frac{3.95 \cdot N}{f}$$

Comparing the two:

$$T_{P2} = \frac{3.95}{f} \cdot N \quad < \quad \frac{6.00}{f} \cdot N = T_{P1}$$

Thus **$P2$ is faster** (it takes less time).

## Speedup Calculation

The speedup of $P2$ over $P1$ is the ratio of their execution times:

$$\text{Speedup} = \frac{T_{P1}}{T_{P2}} = \frac{\frac{6.00 \cdot N}{f}}{\frac{3.95 \cdot N}{f}} = \frac{6.00}{3.95} = \frac{12.00}{7.90} \approx 1.519$$

More precisely:

$$\text{Speedup} = \frac{1200}{790} = \frac{120}{79} \approx 1.519$$

## Answer

**$P2$ is faster** than $P1$ by a factor of **$\displaystyle\frac{120}{79} \approx 1.52\times$**.

Intuitively, although $P2$ has a higher CPI (7.90 vs. 6.00) because its instructions take more cycles, the doubling of the clock frequency reduces the clock cycle time by half. The net effect is that the cycle-time reduction (factor of 2) more than compensates for the CPI increase (factor of 7.90/6.00 ≈ 1.317), yielding an overall speedup of about 1.52×.
