# Problem C: Comparison of Processor P1 and P2

## Formula

The execution time of a processor is given by:

$$T = N \times \text{CPI} \times \text{Clock Period} = \frac{N \times \text{CPI}}{f}$$

where $N$ is the number of instructions, CPI is the cycles per instruction, and $f$ is the clock frequency.

## Execution Time of $P1$

From Problem A, the CPI of application $A$ on $P1$ is $6.0$. Let $f_1$ be the clock frequency of $P1$.

$$T_1 = \frac{N \times 6.0}{f_1}$$

## Execution Time of $P2$

From Problem B, the CPI of application $A$ on $P2$ is $7.9$. The clock frequency of $P2$ is doubled, so $f_2 = 2f_1$.

$$T_2 = \frac{N \times 7.9}{2f_1} = \frac{3.95 \times N}{f_1}$$

## Comparison

Since the same compiler is used, $N$ is identical for both processors. Comparing execution times:

$$\frac{T_1}{T_2} = \frac{6.0 / f_1}{3.95 / f_1} = \frac{6.0}{3.95} = \frac{600}{395} = \frac{120}{79} \approx 1.519$$

Equivalently, the speedup of $P2$ over $P1$ is:

$$\text{Speedup} = \frac{T_1}{T_2} = \boxed{\frac{120}{79} \approx 1.519\times}$$

## Answer

**$P2$ is faster than $P1$.**

- $P2$ achieves a speedup of $\frac{120}{79} \approx 1.519\times$ over $P1$.
- In other words, $P2$ completes the application about **51.9%** faster than $P1$.

**Intuition:** Although the CPI increased from 6.0 to 7.9 (a 31.7% increase in cycles per instruction), the clock frequency doubled (50% shorter clock period). The frequency doubling more than compensates for the longer latencies, making $P2$ the faster processor overall.
