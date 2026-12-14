

# Question D

To determine which design yields better performance, we calculate the new Cycles Per Instruction ($CPI$) for processor $P1$ under each modification. Since the instruction count ($IC$) and clock frequency remain unchanged compared to the original $P1$, the processor with the lower $CPI$ will execute application $A$ faster (performance is inversely proportional to $CPI$).

### Original CPI for P1
As established in Question A:
$$
CPI_{P1} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4) = 6.0
$$

### Design 1: Faster Branch Execution Unit
The faster branch unit reduces the latency of branch instructions by a factor of 4.
- New branch cycle count: $CPI_{B, new} = \frac{4}{4} = 1$ cycle.
- Cycle counts for load, store, and arithmetic remain unchanged.

$$
\begin{aligned}
CPI_{P1}^{\text{branch}} &= (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 1) \\
&= 2.0 + 1.6 + 2.0 + 0.1 \\
&= 5.7
\end{aligned}
$$

### Design 2: Faster Memory Device
The faster memory device reduces the latency of memory operations (load and store instructions) by a factor of 2.
- New load cycle count: $CPI_{L, new} = \frac{10}{2} = 5$ cycles.
- New store cycle count: $CPI_{S, new} = \frac{8}{2} = 4$ cycles.
- Cycle counts for arithmetic and branch remain unchanged.

$$
\begin{aligned}
CPI_{P1}^{\text{memory}} &= (0.20 \times 5) + (0.20 \times 4) + (0.50 \times 4) + (0.10 \times 4) \\
&= 1.0 + 0.8 + 2.0 + 0.4 \\
&= 4.2
\end{aligned}
$$

### Comparison and Conclusion
Comparing the two resulting CPIs:
- $CPI_{P1}^{\text{branch}} = 5.7$
- $CPI_{P1}^{\text{memory}} = 4.2$

Since $4.2 < 5.7$, the faster memory device produces a significantly lower $CPI$. In terms of execution time reduction, the faster memory design provides a speedup of $\frac{6.0}{4.2} \approx 1.43\times$, while the faster branch design only provides a speedup of $\frac{6.0}{5.7} \approx 1.05\times$.

**Therefore, I choose the faster memory device.**