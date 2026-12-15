# Question C: Which Processor is Faster?

## Execution Time Formula

The execution time for an application on a processor is given by:

$$T = N_{\text{instructions}} \times \text{CPI} \times \text{Clock Cycle Time}$$

where Clock Cycle Time = $1 / \text{Clock Frequency}$.

Let $N$ be the total number of instructions executed by program $A$ (identical on both processors, as stated).

## Parameters for Each Processor

| | Processor $P1$ | Processor $P2$ |
|---|---|---|
| CPI | $6.0$ | $7.9$ |
| Clock Frequency | $f$ | $2f$ |
| Clock Cycle Time | $1/f$ | $1/(2f)$ |

## Execution Times

$$\begin{aligned}
T_{P1} &= N \times 6.0 \times \frac{1}{f} = \frac{6.0 \cdot N}{f} \\[6pt]
T_{P2} &= N \times 7.9 \times \frac{1}{2f} = \frac{7.9 \cdot N}{2f} = \frac{3.95 \cdot N}{f}
\end{aligned}$$

## Speedup

Speedup of $P2$ over $P1$ is the ratio of their execution times:

$$\text{Speedup} = \frac{T_{P1}}{T_{P2}} = \frac{6.0}{3.95} \approx 1.52$$

Equivalently, $P2$ is faster by a factor of $\frac{6.0}{3.95} = \frac{120}{79} \approx 1.52$.

## Result

**Processor $P2$ is faster.** It achieves approximately **1.52× speedup** over $P1$.

Even though $P2$ has a higher CPI (7.9 vs. 6.0), the doubling of the clock frequency more than compensates: $P2$'s cycle time is halved, and $7.9/2 = 3.95 < 6.0$, yielding a net gain.

$$\boxed{P2\ \text{is faster by a factor of}\ \frac{120}{79} \approx 1.52}$$
