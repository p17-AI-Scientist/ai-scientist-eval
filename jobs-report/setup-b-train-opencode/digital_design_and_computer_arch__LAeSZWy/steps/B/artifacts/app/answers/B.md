# Answer to Question B

**Processor P2 characteristics**
- The clock frequency is **doubled** compared to P1.  (Clock‑frequency change does **not** affect the CPI; CPI is measured in cycles, not time.)
- Instruction latencies increase:
  - Load: 10 cycles + 2 cycles = **12 cycles**
  - Store: 8 cycles + 2 cycles = **10 cycles**
  - Arithmetic: 4 cycles + 2 cycles = **6 cycles**
  - Branch: 4 cycles + 1 cycle  = **5 cycles**

**Application A instruction mix** (same as for P1)
- Load: 20 % → 0.20
- Store: 20 % → 0.20
- Arithmetic: 50 % → 0.50
- Branch: 10 % → 0.10

**CPI calculation**
For a fixed‑latency multi‑cycle processor, the average CPI is the weighted sum of the cycles per instruction for each class:
\[
\text{CPI}=\sum_i \bigl(\text{fraction}_i \times \text{cycles}_i\bigr)
\]
Plugging the numbers for P2:
- Load:      \(0.20 \times 12 = 2.4\)
- Store:     \(0.20 \times 10 = 2.0\)
- Arithmetic:\(0.50 \times 6  = 3.0\)
- Branch:    \(0.10 \times 5  = 0.5\)

Summing the contributions:
\[
\text{CPI}=2.4 + 2.0 + 3.0 + 0.5 = 7.9
\]

---

## Result
The **CPI of application A on processor P2 is 7.9 cycles per instruction**.

The clock‑frequency increase does not change this CPI value; it would affect the **execution time** (seconds) but not the number of cycles per instruction.
