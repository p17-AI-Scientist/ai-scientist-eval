# Answer to Question B

**Problem statement**

- Processor **P1** (baseline) has the following cycle counts per instruction type:
  - Load: 10 cycles
  - Store: 8 cycles
  - Arithmetic: 4 cycles
  - Branch: 4 cycles
- Application **A** has the instruction mix:
  - Load: 20 % (0.20)
  - Store: 20 % (0.20)
  - Arithmetic: 50 % (0.50)
  - Branch: 10 % (0.10)
- Processor **P2** is a redesign of **P1** that **doubles the clock frequency**.  At the same time the per‑instruction latencies change:
  - Load latency + 2 cycles → **12 cycles**
  - Store latency + 2 cycles → **10 cycles**
  - Arithmetic latency + 2 cycles → **6 cycles**
  - Branch latency + 1 cycle  → **5 cycles**
- The compiler produces the same instruction count for program **A** on both processors, so the instruction mix stays unchanged.

**CPI (Cycles‑Per‑Instruction) definition**

CPI is the average number of clock cycles required to execute a single instruction, **independent of the clock frequency**.  It is obtained by weighting each instruction’s cycle count by its frequency in the program:

$$\text{CPI}=\sum_i f_i\, C_i$$

where \(f_i\) is the fraction of instructions of type *i* and \(C_i\) is the number of cycles that type takes on the processor under consideration.

**Applying the data for P2**

| Instruction type | Fraction \(f_i\) | Cycles on P2 \(C_i\) | Contribution \(f_i C_i\) |
|------------------|-------------------|----------------------|-----------------------------|
| Load             | 0.20              | 12                   | 0.20 × 12 = **2.4** |
| Store            | 0.20              | 10                   | 0.20 × 10 = **2.0** |
| Arithmetic       | 0.50              | 6                    | 0.50 × 6  = **3.0** |
| Branch           | 0.10              | 5                    | 0.10 × 5  = **0.5** |

Summing the contributions:

$$\text{CPI}_{P2}=2.4+2.0+3.0+0.5=7.9$$

**Result**

The CPI of application **A** when executed on processor **P2** is **7.9 cycles per instruction**.

---

*The higher CPI reflects the longer per‑instruction latencies of P2, despite its doubled clock frequency.  Since CPI is a count of cycles, the frequency change does not enter the calculation.*