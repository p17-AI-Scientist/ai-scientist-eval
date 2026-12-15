# Answer to Question A

**Given:**
- Processor **P1** executes different instruction classes in a fixed number of cycles:
  - Load: **10 cycles**
  - Store: **8 cycles**
  - Arithmetic: **4 cycles**
  - Branch: **4 cycles**
- Application **A** has the following instruction mix (fractions of total instructions):
  - Load: **20 %** (0.20)
  - Store: **20 %** (0.20)
  - Arithmetic: **50 %** (0.50)
  - Branch: **10 %** (0.10)

**CPI (Cycles Per Instruction) calculation**

For a multi‑cycle processor where each instruction class always takes a fixed number of cycles, the average CPI is the weighted sum of the cycles per instruction for each class, weighted by the class’s frequency in the program:

\[ \text{CPI} = \sum_{i} \left( \text{fraction}_i \times \text{cycles}_i \right) \]

Plugging in the numbers for application **A**:

- Load:  \(0.20 \times 10 = 2.0\)
- Store: \(0.20 \times 8 = 1.6\)
- Arithmetic: \(0.50 \times 4 = 2.0\)
- Branch: \(0.10 \times 4 = 0.4\)

Adding the contributions:

\[ \text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = 5.0 \]

---

## Result
The **CPI of application A on processor P1 is 5.0 cycles per instruction**.

This value reflects the average number of clock cycles required for each instruction, taking into account both the execution latency of each instruction type and its prevalence in the program’s instruction mix.