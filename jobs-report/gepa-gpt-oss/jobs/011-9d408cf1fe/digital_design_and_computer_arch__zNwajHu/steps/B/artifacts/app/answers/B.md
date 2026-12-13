# Answer to Question B

**Problem statement**

- Processor **P1** cycles per instruction type:
  - Load: 10 cycles
  - Store: 8 cycles
  - Arithmetic: 4 cycles
  - Branch: 4 cycles
- Processor **P2** doubles the clock frequency of **P1**.  The compiler and instruction count remain unchanged.
- However, the latencies (in **cycles**) for each instruction type increase:
  - Load: +2 cycles → 12 cycles
  - Store: +2 cycles → 10 cycles
  - Arithmetic: +2 cycles → 6 cycles
  - Branch: +1 cycle → 5 cycles
- Application **A** has the same instruction mix as before:
  - Load: 20 % (0.20)
  - Store: 20 % (0.20)
  - Arithmetic: 50 % (0.50)
  - Branch: 10 % (0.10)

**CPI calculation**

The average cycles per instruction (CPI) is the weighted sum of the cycles for each class:

\[\text{CPI}=\sum_i f_i\,C_i\]

where \(f_i\) is the fraction of instructions of type *i* and \(C_i\) is the number of cycles for that type on **P2**.

\[
\begin{aligned}
\text{CPI} &= 0.20\times12 \;+\; 0.20\times10 \;+\; 0.50\times6 \;+\; 0.10\times5\\
           &= 2.4 \;+\; 2.0 \;+\; 3.0 \;+\; 0.5\\
           &= 7.9
\end{aligned}
\]

**Note on clock frequency**

CPI measures *cycles* per instruction, not time. Doubling the clock frequency halves the clock period, but it does **not** change the number of cycles required for each instruction. Therefore the frequency increase does not affect the CPI value.

**Result**

The CPI of application **A** on processor **P2** is **7.9 cycles per instruction**.
