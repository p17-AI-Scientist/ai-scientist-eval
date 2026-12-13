# Answer to Question A

**Problem statement**

A multi‑cycle processor **P1** executes different instruction types in a fixed number of cycles:

| Instruction type | Cycles per instruction |
|------------------|------------------------|
| Load             | 10                     |
| Store            | 8                      |
| Arithmetic       | 4                      |
| Branch           | 4                      |

The application **A** has the following instruction mix:

- Load: 20 % of instructions
- Store: 20 % of instructions
- Arithmetic: 50 % of instructions
- Branch: 10 % of instructions

**CPI calculation**

The average cycles per instruction (CPI) is the weighted sum of the cycles for each class, using the fraction of instructions of that class as the weight:

\[\text{CPI}=\sum_i f_i\,C_i\]

where \(f_i\) is the fraction of instructions of type *i* and \(C_i\) is the number of cycles for that type.

\[
\begin{aligned}
\text{CPI} &= 0.20\times10 \;+\; 0.20\times8 \;+\; 0.50\times4 \;+\; 0.10\times4\\
           &= 2.0 \;+\; 1.6 \;+\; 2.0 \;+\; 0.4\\
           &= 6.0
\end{aligned}
\]

**Result**

The CPI of application **A** on processor **P1** is **6.0 cycles per instruction**.
