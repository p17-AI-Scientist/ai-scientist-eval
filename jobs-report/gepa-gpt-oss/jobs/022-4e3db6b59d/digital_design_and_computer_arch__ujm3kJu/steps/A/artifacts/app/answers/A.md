# Answer to Question A (Performance Evaluation)

**Given data**
- Processor **P1** cycle counts per instruction type:
  - Load: **10** cycles
  - Store: **8** cycles
  - Arithmetic: **4** cycles
  - Branch: **4** cycles
- Application **A** instruction mix (fraction of total instructions):
  - Load: **20 %** (0.20)
  - Store: **20 %** (0.20)
  - Arithmetic: **50 %** (0.50)
  - Branch: **10 %** (0.10)

**Goal** – Compute the average **CPI (cycles per instruction)** for application A on processor P1.

### Step‑by‑step calculation
The CPI for a program is the weighted average of the cycle counts of each instruction class, weighted by the fraction of instructions belonging to that class:

$$\text{CPI} = \sum_i \left( f_i \times C_i \right)$$
where:
- \(f_i\) = fraction of instructions of type *i*
- \(C_i\) = number of cycles required for a single instruction of type *i* on the given processor.

Applying the formula to the four instruction types:

1. **Load**
   \[ f_{\text{load}} = 0.20, \quad C_{\text{load}} = 10 \]
   Contribution: \(0.20 \times 10 = 2.0\) cycles

2. **Store**
   \[ f_{\text{store}} = 0.20, \quad C_{\text{store}} = 8 \]
   Contribution: \(0.20 \times 8 = 1.6\) cycles

3. **Arithmetic**
   \[ f_{\text{arith}} = 0.50, \quad C_{\text{arith}} = 4 \]
   Contribution: \(0.50 \times 4 = 2.0\) cycles

4. **Branch**
   \[ f_{\text{branch}} = 0.10, \quad C_{\text{branch}} = 4 \]
   Contribution: \(0.10 \times 4 = 0.4\) cycles

### Sum of contributions

$$\text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = 6.0$$

Thus, the **average cycles per instruction (CPI) for application A on processor P1 is 6.0**.

---
*All calculations are straightforward multiplications and addition; no rounding is required because the given percentages sum to 1.0 and the cycle counts are integers.*