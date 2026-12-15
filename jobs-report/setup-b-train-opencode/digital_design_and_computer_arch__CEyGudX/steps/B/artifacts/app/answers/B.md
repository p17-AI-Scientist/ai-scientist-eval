# Answer to Question B (Performance Evaluation)

## Given changes from P1 to P2
- Clock frequency is **doubled**.  Clock‑frequency changes affect *time* per cycle, but **CPI (cycles per instruction) is measured in cycles**, so the frequency change does **not** directly modify the CPI value.
- Instruction latencies (in cycles) increase as follows:
  - Load latency: `10 + 2 = 12` cycles
  - Store latency: `8 + 2 = 10` cycles
  - Arithmetic latency: `4 + 2 = 6` cycles
  - Branch latency: `4 + 1 = 5` cycles

The compiler generates the same instruction mix for application A (identical to that used for P1):
- Load : 20 % (0.20)
- Store: 20 % (0.20)
- Arithmetic: 50 % (0.50)
- Branch: 10 % (0.10)

## CPI calculation for processor P2
CPI is the weighted average of the cycles required for each class of instruction:

\[\text{CPI}_{A,P2}=\sum_i f_i \times C_i\]
where \(f_i\) is the fraction of instructions of class \(i\) and \(C_i\) is the new cycle count for that class.

Compute each term:
- Load: \(0.20 \times 12 = 2.4\)
- Store: \(0.20 \times 10 = 2.0\)
- Arithmetic: \(0.50 \times 6 = 3.0\)
- Branch: \(0.10 \times 5 = 0.5\)

Add the contributions:

\[\text{CPI}_{A,P2}=2.4 + 2.0 + 3.0 + 0.5 = 7.9\]

---
**Result:** The CPI of application **A** on the new processor **P2** is **7.9 cycles per instruction**.

The calculation respects the definition of CPI and uses the supplied instruction‑type frequencies and the updated latency numbers.
