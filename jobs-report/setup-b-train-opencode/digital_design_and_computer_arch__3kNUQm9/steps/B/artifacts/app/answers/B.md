# Answer B: CPI Calculation for Application A on Processor P2

**Given information**
- Processor P1 cycle counts per instruction type (original):
  - Load: **10 cycles**
  - Store: **8 cycles**
  - Arithmetic: **4 cycles**
  - Branch: **4 cycles**
- Processor P2 is a modified version of P1 with:
  - Clock frequency **doubled** (does **not** affect CPI, which is measured in cycles per instruction).
  - Instruction latencies **increase**:
    - Load latency **+2 cycles** → **12 cycles**
    - Store latency **+2 cycles** → **10 cycles**
    - Arithmetic latency **+2 cycles** → **6 cycles**
    - Branch latency **+1 cycle**  → **5 cycles**
- The instruction mix of application A (same as before):
  - Load: **20 %** (0.20)
  - Store: **20 %** (0.20)
  - Arithmetic: **50 %** (0.50)
  - Branch: **10 %** (0.10)

---

### CPI formula for a mixed‑instruction workload
The average CPI for a program is the weighted sum of the cycles required for each instruction class:

\[
\text{CPI} = \sum_{i} f_i \times C_i
\]
where
- \(f_i\) = fraction of instructions of class *i*,
- \(C_i\) = number of cycles the processor needs for an instruction of class *i*.

---

### Substituting the data for P2
\[
\begin{aligned}
\text{CPI}_{P2} &= f_{\text{load}}\times C_{\text{load}}^{P2}
                + f_{\text{store}}\times C_{\text{store}}^{P2}
                + f_{\text{arith}}\times C_{\text{arith}}^{P2}
                + f_{\text{branch}}\times C_{\text{branch}}^{P2} \\
                &= (0.20)(12) + (0.20)(10) + (0.50)(6) + (0.10)(5) \\
                &= 2.4 + 2.0 + 3.0 + 0.5 \\
                &= **7.9** \text{ cycles per instruction}
\end{aligned}
\]

---

## Final answer
The **CPI of application A on processor P2 is 7.9** cycles per instruction.

The doubling of the clock frequency does not enter the CPI calculation; it would affect the overall execution time (through the clock period), but CPI remains a count of cycles per instruction, determined solely by the per‑instruction latencies and the program’s instruction mix.
