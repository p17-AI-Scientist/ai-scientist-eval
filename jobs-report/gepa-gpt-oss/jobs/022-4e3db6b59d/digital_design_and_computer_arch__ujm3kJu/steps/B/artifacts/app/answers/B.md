# Answer to Question B (Performance Evaluation)

**Given**
- Processor **P1** latency (in cycles) per instruction type:
  - Load = 10 cycles
  - Store = 8 cycles
  - Arithmetic = 4 cycles
  - Branch = 4 cycles
- New processor **P2** doubles the clock frequency of P1 **and** each instruction latency increases by the amounts stated:
  - Load latency + 2 cycles → **12 cycles**
  - Store latency + 2 cycles → **10 cycles**
  - Arithmetic latency + 2 cycles → **6 cycles**
  - Branch latency + 1 cycle  → **5 cycles**
- The instruction mix for application **A** is unchanged:
  - Load = 20 % (0.20)
  - Store = 20 % (0.20)
  - Arithmetic = 50 % (0.50)
  - Branch = 10 % (0.10)

**Goal** – Compute the average **CPI (cycles per instruction)** for application A on processor P2.

### CPI formula
The CPI for a program is the weighted sum of the cycle counts of each instruction class, weighted by the fraction of total instructions belonging to that class:

$$\text{CPI}=\sum_i f_i \times C_i$$
where \(f_i\) is the instruction‑type fraction and \(C_i\) is the number of cycles required for that type on the target processor.

### Apply to P2
| Instruction type | Fraction \(f_i\) | New latency \(C_i\) (cycles) | Contribution \(f_i C_i\) |
|------------------|--------------------|--------------------------------|----------------------------|
| Load             | 0.20               | 12                             | 0.20 × 12 = **2.4**        |
| Store            | 0.20               | 10                             | 0.20 × 10 = **2.0**        |
| Arithmetic       | 0.50               | 6                              | 0.50 × 6  = **3.0**        |
| Branch           | 0.10               | 5                              | 0.10 × 5  = **0.5**        |

### Sum of contributions
$$\text{CPI}_{P2}=2.4 + 2.0 + 3.0 + 0.5 = 7.9$$

**Result** – The average cycles per instruction for application A on the new processor **P2** is **7.9 cycles/instruction**.

*Note*: The doubled clock frequency reduces the *execution time* (since time = CPI · instruction count / clock‑rate), but the CPI, being a count of cycles, is unaffected by the frequency change. The increase in instruction latencies dominates the CPI calculation.
