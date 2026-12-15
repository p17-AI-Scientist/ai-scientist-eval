To determine which processor is faster, we need to compare the execution times of application $A$ on both processors $P1$ and $P2$. The execution time of a program can be calculated using the formula:

$$\text{Execution Time} = \text{CPI} \times \text{Number of Instructions} \times \text{Cycle Time}$$}n

1. **Processor $P1$**:
   - CPI: 6
   - Cycle Time: Let's denote the cycle time of $P1$ as $T$.
   - Execution Time: $6 \times N \times T$

2. **Processor $P2$**:
   - CPI: 7.9
   - Cycle Time: Since the clock frequency of $P2$ is double that of $P1$, the cycle time of $P2$ is $T/2$.
   - Execution Time: $7.9 \times N \times (T/2)$

To compare the execution times, we can calculate the ratio of the execution time of $P2$ to that of $P1$:

$$\text{Ratio} = \frac{\text{Execution Time}_{P2}}{\text{Execution Time}_{P1}} = \frac{7.9 \times N \times (T/2)}{6 \times N \times T} = \frac{7.9}{12}$$\n$$\text{Ratio} = 0.6583$$\n
Since the ratio is less than 1, processor $P2$ is faster than processor $P1$ by a factor of approximately 1.52 (i.e., $1/0.6583$).

Therefore, processor $P2$ is faster than processor $P1$ by a factor of approximately 1.52.