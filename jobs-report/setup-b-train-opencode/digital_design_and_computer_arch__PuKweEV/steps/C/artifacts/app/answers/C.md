To determine which processor is faster, $P1$ or $P2$, we need to consider both the clock frequency and the CPI (Cycles Per Instruction) of each processor.

1. **Clock Frequency:**
   - Let the clock frequency of $P1$ be $f$.
   - The clock frequency of $P2$ is double that of $P1$, so it is $2f$.

2. **CPI (Cycles Per Instruction):**
   - From Question A, the CPI of $P1$ is 6.
   - From Question B, the CPI of $P2$ is 7.9.

3. **Execution Time:**
   - The execution time for a program is given by the formula:
     $$  \text{Execution Time} = \text{Instruction Count} \times \frac{\text{CPI}}{\text{Clock Frequency}}  $$
   - Let the instruction count be $I$.

   - For $P1$:
     $$  \text{Execution Time}_{P1} = I \times \frac{6}{f}  $$

   - For $P2$:
     $$  \text{Execution Time}_{P2} = I \times \frac{7.9}{2f}  $$

4. **Comparison:**
   - To compare the execution times, we can compute the ratio of $\text{Execution Time}_{P1}$ to $\text{Execution Time}_{P2}$:
     $$  \frac{\text{Execution Time}_{P1}}{\text{Execution Time}_{P2}} = \frac{I \times \frac{6}{f}}{I \times \frac{7.9}{2f}} = \frac{6}{f} \times \frac{2f}{7.9} = \frac{12}{7.9} \approx 1.519  $$

   - This means that $P1$ takes approximately 1.519 times longer to execute the same program compared to $P2$. In other words, $P2$ is faster than $P1$ by a factor of approximately 1.519.

So, processor $P2$ is faster than $P1$ by a factor of approximately 1.519.