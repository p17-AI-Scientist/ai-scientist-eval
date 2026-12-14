

# Question A

The Cycles Per Instruction ($CPI$) for an application executing on a processor is calculated as the weighted average of the cycles required for each instruction type, where the weights correspond to the fraction of each instruction type in the program's instruction mix.

Mathematically, this is expressed as:
$$
CPI = \sum_{i} (f_i \times CPI_i)
$$
where:
- $f_i$ is the fraction of instruction type $i$ in the program,
- $CPI_i$ is the number of cycles required to execute instruction type $i$.

Given the instruction mix and cycle counts for processor $P1$:
- Load instructions: $f_L = 0.20$, $CPI_L = 10$ cycles
- Store instructions: $f_S = 0.20$, $CPI_S = 8$ cycles
- Arithmetic instructions: $f_A = 0.50$, $CPI_A = 4$ cycles
- Branch instructions: $f_B = 0.10$, $CPI_B = 4$ cycles

Note that the instruction frequencies sum to $0.20 + 0.20 + 0.50 + 0.10 = 1.00$, confirming a complete instruction mix.

Substituting these values into the formula:
$$
\begin{aligned}
CPI &= (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4) \\
&= 2.0 + 1.6 + 2.0 + 0.4 \\
&= 6.0
\end{aligned}
$$

Therefore, the $CPI$ of application $A$ when executing on processor $P1$ is **6.0**.