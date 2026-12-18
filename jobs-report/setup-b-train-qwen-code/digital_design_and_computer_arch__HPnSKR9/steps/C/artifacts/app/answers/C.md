To determine which processor is faster, we need to compare the execution times of application $A$ on both processors $P1$ and $P2$. The execution time can be calculated using the formula:

$$  \text{Execution Time} = \text{CPI} \times \text{Clock Cycle Time} \times \text{Number of Instructions}  $$

Given that the clock frequency of $P2$ is double that of $P1$, the clock cycle time of $P2$ is half that of $P1$.

Let's denote:
- $f_1$ as the clock frequency of $P1$.
- $f_2$ as the clock frequency of $P2$, which is $2f_1$.
- $\text{CCT}_1$ as the clock cycle time of $P1$, which is $\frac{1}{f_1}$.
- $\text{CCT}_2$ as the clock cycle time of $P2$, which is $\frac{1}{f_2} = \frac{1}{2f_1}$.

From the previous calculations:
- CPI of $P1$ is 6.
- CPI of $P2$ is 11.6.

Let $N$ be the total number of instructions in application $A$.

**Execution Time on $P1$:**

$$  \text{Execution Time}_{P1} = \text{CPI}_{P1} \times \text{CCT}_1 \times N = 6 \times \frac{1}{f_1} \times N = \frac{6N}{f_1}  $$

**Execution Time on $P2$:**

$$  \text{Execution Time}_{P2} = \text{CPI}_{P2} \times \text{CCT}_2 \times N = 11.6 \times \frac{1}{2f_1} \times N = \frac{11.6N}{2f_1} = \frac{5.8N}{f_1}  $$

Now, compare the execution times:

$$  \frac{\text{Execution Time}_{P1}}{\text{Execution Time}_{P2}} = \frac{\frac{6N}{f_1}}{\frac{5.8N}{f_1}} = \frac{6}{5.8} \approx 1.034  $$

This means that $P2$ is approximately 1.034 times faster than $P1$, or $P1$ is about 3.4% slower than $P2$.