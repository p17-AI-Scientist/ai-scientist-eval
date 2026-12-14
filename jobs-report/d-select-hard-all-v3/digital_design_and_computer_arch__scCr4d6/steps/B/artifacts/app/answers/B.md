# Answer to Question B (Performance Evaluation)

**Processor P2 description**
- The clock frequency is doubled compared to P1 (this does **not** affect CPI, which counts cycles per instruction).
- Instruction latencies increase as follows:
  - Load: `10 + 2 = 12` cycles
  - Store: `8 + 2 = 10` cycles
  - Arithmetic: `4 + 2 = 6` cycles
  - Branch: `4 + 1 = 5` cycles

**Application A instruction mix** (same as in part A)
- Load: 20 % (`0.20`)
- Store: 20 % (`0.20`)
- Arithmetic: 50 % (`0.50`)
- Branch: 10 % (`0.10`)

**CPI calculation**
The average cycles per instruction (CPI) is the weighted sum of the cycle counts for each instruction type:

\[\text{CPI} = \sum_i f_i \times C_i\]

where \(f_i\) is the fraction of instructions of type \(i\) and \(C_i\) is the latency (in cycles) of that instruction on P2.

Using the values above:

- Load: `0.20 × 12 = 2.4`
- Store: `0.20 × 10 = 2.0`
- Arithmetic: `0.50 × 6 = 3.0`
- Branch: `0.10 × 5 = 0.5`

Summing the contributions:

\[\text{CPI}_{P2} = 2.4 + 2.0 + 3.0 + 0.5 = 8.0\]

**Result**
The CPI of application A when executing on processor **P2** is **8.0 cycles per instruction**.

*All arithmetic was performed using Python 3 to avoid manual errors.*