# Answer A: CPI Calculation for Application A on Processor P1

**Given information**
- Processor P1 cycle counts per instruction type:
  - Load: **10 cycles**
  - Store: **8 cycles**
  - Arithmetic: **4 cycles**
  - Branch: **4 cycles**
- Instruction mix of application A (fraction of total instructions):
  - Load: **20 %** (0.20)
  - Store: **20 %** (0.20)
  - Arithmetic: **50 %** (0.50)
  - Branch: **10 %** (0.10)

---

### CPI formula for a mixed‑instruction workload
The average Cycles‑Per‑Instruction (CPI) for a program is the weighted sum of the cycles required for each instruction class:

\[
\text{CPI} = \sum_{i}\; f_i \times C_i
\]
where
- \(f_i\) is the fraction of instructions of class *i* in the program,
- \(C_i\) is the number of cycles needed by the processor to execute an instruction of class *i*.

---

### Substituting the data for application A on P1
\[
\begin{aligned}
\text{CPI} &= f_{\text{load}}\times C_{\text{load}}
            + f_{\text{store}}\times C_{\text{store}}
            + f_{\text{arith}}\times C_{\text{arith}}
            + f_{\text{branch}}\times C_{\text{branch}} \\
          &= (0.20)(10) + (0.20)(8) + (0.50)(4) + (0.10)(4) \\
          &= 2.0 + 1.6 + 2.0 + 0.4 \\
          &= **6.0** \text{ cycles per instruction}
\end{aligned}
\]

---

## Final answer
The **CPI of application A on processor P1 is 6.0**.

This result follows directly from the definition of CPI as the average number of cycles per instruction, weighted by the proportion of each instruction type in the program.
