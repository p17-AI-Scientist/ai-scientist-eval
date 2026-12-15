To determine which processor is faster, we need to calculate the execution time for application $A$ on both processors $P1$ and $P2$. The execution time is given by the formula:

$$\n\text{Execution Time} = \text{CPI} \times \text{Instruction Count} \times \frac{1}{\text{Clock Frequency}}\n$$

However, since the clock frequency of $P2$ is double that of $P1$, we need to adjust the CPI values accordingly.

1. **Execution Time for $P1$:**

   Given:
   - CPI for $P1$: 6
   - Clock Frequency for $P1$: $f$
   - Instruction Count: $I$

   $$\n   \text{Execution Time}_{P1} = 6 \times I \times \frac{1}{f}\n   $$

2. **Execution Time for $P2$:**

   Given:
   - CPI for $P2$: 11.6
   - Clock Frequency for $P2$: $2f$
   - Instruction Count: $I$

   $$\n   \text{Execution Time}_{P2} = 11.6 \times I \times \frac{1}{2f}\n   $$

   Simplifying:

   $$\n   \text{Execution Time}_{P2} = 11.6 \times I \times \frac{1}{2f} = 5.8 \times I \times \frac{1}{f}\n   $$

3. **Comparison:**

   $$\n   \text{Execution Time}_{P1} = 6 \times I \times \frac{1}{f}\n   $$

   $$\n   \text{Execution Time}_{P2} = 5.8 \times I \times \frac{1}{f}\n   $$

   Since $5.8 < 6$, $P2$ is faster than $P1$.

4. **By How Much:**

   To find out by how much $P2$ is faster, we calculate the ratio of the execution times:

   $$\n   \text{Ratio} = \frac{\text{Execution Time}_{P1}}{\text{Execution Time}_{P2}} = \frac{6}{5.8} \approx 1.034\n   $$

   This means $P2$ is approximately 1.034 times faster than $P1$.

So, processor $P2$ is faster than $P1$ by approximately 1.034 times.