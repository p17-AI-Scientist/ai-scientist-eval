# Answer to Question A (Performance Evaluation)

**Given processor timing (cycles per instruction type)**
- Load : 10 cycles
- Store: 8 cycles
- Arithmetic: 4 cycles
- Branch: 4 cycles

**Instruction mix for application A**
- Load : 20 % (0.20)
- Store: 20 % (0.20)
- Arithmetic: 50 % (0.50)
- Branch: 10 % (0.10)

The CPI (cycles per instruction) for the application is the weighted average of the CPI of each instruction class:

\[
\text{CPI}_A = \sum_i f_i \times C_i
\]
where \(f_i\) is the fraction of instructions of class *i* and \(C_i\) is the number of cycles required for that class on processor P1.

Compute each term:
- Load: \(0.20 \times 10 = 2.0\)
- Store: \(0.20 \times 8 = 1.6\)
- Arithmetic: \(0.50 \times 4 = 2.0\)
- Branch: \(0.10 \times 4 = 0.4\)

Add the contributions:

\[
\text{CPI}_A = 2.0 + 1.6 + 2.0 + 0.4 = 6.0\]

---
**Result:** The CPI of application **A** on processor **P1** is **6.0 cycles per instruction**.

The calculation follows directly from the definition of CPI as the average number of cycles per executed instruction, weighted by the instruction‑type frequencies specified in the problem statement.
