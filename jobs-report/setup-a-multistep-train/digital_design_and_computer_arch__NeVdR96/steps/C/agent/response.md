

# Question C

To determine which processor is faster and by how much, we must compare the execution time of application $A$ on processors $P1$ and $P2$.

The execution time ($T_{exe}$) of a program is calculated using the performance equation:
$$
T_{exe} = IC \times CPI \times T_{clk}
$$
where:
- $IC$ is the Instruction Count.
- $CPI$ is the Cycles Per Instruction.
- $T_{clk}$ is the Clock Cycle Time.

**1. Parameters for Processor P1**
From Question A, the CPI for application $A$ on $P1$ is:
$$CPI_{P1} = 6.0$$
Let $T_{clk}$ be the clock cycle time of $P1$. The execution time for $P1$ is:
$$T_{exe, P1} = IC_A \times 6.0 \times T_{clk}$$

**2. Parameters for Processor P2**
From Question B, the CPI for application $A$ on $P2$ is:
$$CPI_{P2} = 7.9$$
The problem states that the clock frequency of $P2$ is double that of $P1$. Since frequency ($f_{clk}$) is the reciprocal of cycle time ($T_{clk}$), doubling the frequency halves the cycle time:
$$T_{clk, P2} = \frac{1}{2} T_{clk}$$
The execution time for $P2$ is:
$$
\begin{aligned}
T_{exe, P2} &= IC_A \times CPI_{P2} \times T_{clk, P2} \\
&= IC_A \times 7.9 \times (0.5 \times T_{clk}) \\
&= IC_A \times 3.95 \times T_{clk}
\end{aligned}
$$

**3. Comparison and Speedup**
We compare the execution times to determine the speedup. The speedup is defined as the ratio of the old execution time (P1) to the new execution time (P2).

$$
\begin{aligned}
\text{Speedup} &= \frac{T_{exe, P1}}{T_{exe, P2}} \\
&= \frac{IC_A \times 6.0 \times T_{clk}}{IC_A \times 3.95 \times T_{clk}} \\
&= \frac{6.0}{3.95}
\end{aligned}
$$

Performing the division:
$$
\frac{6.0}{3.95} \approx 1.52
$$

**Conclusion**
Processor **$P2$** is faster. It executes application $A$ approximately **1.52 times faster** than processor $P1$.