

To determine which processor is faster, we compare their execution times for application $A$. The execution time $T$ for a processor is given by:

$$T = IC \times CPI \times T_{cycle}$$

where:
- $IC$ is the total instruction count (given as identical for both $P1$ and $P2$),
- $CPI$ is the average cycles per instruction,
- $T_{cycle}$ is the clock cycle time.

**1. Determine CPI values**
From the calculations in the earlier parts:
- $CPI_{P1} = 6.0$
- $CPI_{P2} = 7.9$

**2. Relate cycle times**
We are given that processor $P2$ doubles the clock frequency of $P1$ ($f_{P2} = 2 f_{P1}$). Since cycle time is the inverse of frequency ($T_{cycle} = 1/f$), the cycle time of $P2$ is half that of $P1$:
$$T_{cycle, P2} = \frac{1}{2} T_{cycle, P1}$$

**3. Calculate execution times**
Let $IC$ be the instruction count and $t_1$ be the cycle time of $P1$.
- For $P1$:
  $$T_{P1} = IC \times CPI_{P1} \times t_1 = IC \times 6.0 \times t_1$$
- For $P2$:
  $$T_{P2} = IC \times CPI_{P2} \times T_{cycle, P2} = IC \times 7.9 \times \left(\frac{t_1}{2}\right) = IC \times 3.95 \times t_1$$

**4. Compare and compute speedup**
Comparing the execution times:
$$T_{P2} = 3.95 \times IC \times t_1 \quad \text{vs.} \quad T_{P1} = 6.0 \times IC \times t_1$$
Since $3.95 < 6.0$, $T_{P2} < T_{P1}$, meaning **$P2$ is faster**.

To quantify the improvement, we calculate the speedup factor ($T_{old} / T_{new}$):
$$\text{Speedup} = \frac{T_{P1}}{T_{P2}} = \frac{6.0}{3.95} = \frac{600}{395} = \frac{120}{79} \approx 1.519$$

**Answer:** Processor $P2$ is faster than $P1$ by a factor of approximately **1.52×** (or exactly $120/79$).