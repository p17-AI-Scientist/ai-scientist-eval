

# Question B

To determine the Cycles Per Instruction ($CPI$) for application $A$ on processor $P2$, we calculate the weighted average of the cycles required for each instruction type, using the instruction mix of application $A$.

The problem states that the compiler used for $P2$ is the same as for $P1$, which implies that the instruction count and the instruction mix (the fraction of each instruction type) remain identical to those of application $A$ on $P1$. The increase in clock frequency affects the execution time (by reducing clock cycle time), but it does not directly change the number of cycles required per instruction (the CPI). Therefore, we only need to determine the new cycle counts for each instruction type on $P2$ and apply the existing instruction mix.

**1. Instruction Mix Fractions ($f_i$):**
These are the same as for processor $P1$:
*   Load: $f_L = 0.20$
*   Store: $f_S = 0.20$
*   Arithmetic: $f_A = 0.50$
*   Branch: $f_B = 0.10$

**2. Cycle Counts per Instruction for $P2$ ($CPI_i'$):**
The problem specifies the increases in latencies (cycles) for each instruction type compared to $P1$:
*   **Load:** Increases by 2 cycles.
    $$CPI_{L, P2} = 10 + 2 = 12 \text{ cycles}$$
*   **Store:** Increases by 2 cycles.
    $$CPI_{S, P2} = 8 + 2 = 10 \text{ cycles}$$
*   **Arithmetic:** Increases by 2 cycles.
    $$CPI_{A, P2} = 4 + 2 = 6 \text{ cycles}$$
*   **Branch:** Increases by 1 cycle.
    $$CPI_{B, P2} = 4 + 1 = 5 \text{ cycles}$$

**3. Calculation of $CPI$ for $P2$:**
Using the formula for weighted average CPI:
$$
CPI_{P2} = \sum (f_i \times CPI_{i, P2})
$$

Substituting the values:
$$
\begin{aligned}
CPI_{P2} &= (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5) \\
&= 2.4 + 2.0 + 3.0 + 0.5 \\
&= 7.9
\end{aligned}
$$

The $CPI$ of application $A$ when executing on processor $P2$ is **7.9**.