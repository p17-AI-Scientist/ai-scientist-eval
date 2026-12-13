# Question B: CPI of Application A on Processor P2

## Given

Processor **P1** latencies (from Question A):

| Instruction type | P1 Cycles per Instruction |
|---|---|
| Load | 10 |
| Store | 8 |
| Arithmetic | 4 |
| Branch | 4 |

**P2 changes** relative to P1:

- Clock frequency is **doubled**.
- Instruction latencies increase by:
  - Load: +2 cycles → **12 cycles**
  - Store: +2 cycles → **10 cycles**
  - Arithmetic: +2 cycles → **6 cycles**
  - Branch: +1 cycle → **5 cycles**

The compiler is unchanged, so the **instruction mix** (dynamic instruction counts) for application $A$ is the same:

| Instruction type | Fraction |
|---|---|
| Load | 20% (0.20) |
| Store | 20% (0.20) |
| Arithmetic | 50% (0.50) |
| Branch | 10% (0.10) |

## Solution

**Important distinction:** Doubling the clock frequency does **not** change the CPI. CPI (Cycles Per Instruction) is a count of clock **cycles** per instruction, independent of how long each cycle takes in wall-clock time. Clock frequency affects execution time in seconds, but not the CPI.

The CPI of application $A$ on $P2$ is therefore computed as the **weighted average** of the new per-instruction cycle counts using the same instruction mix:

$$
\text{CPI}_{P2} = \sum_{i} (\text{fraction}_i \times \text{CPI}_{P2,i})
$$

Substituting the values:

$$
\text{CPI}_{P2} = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5)
$$

Computing each term:

- **Load:** $0.20 \times 12 = 2.4$
- **Store:** $0.20 \times 10 = 2.0$
- **Arithmetic:** $0.50 \times 6 = 3.0$
- **Branch:** $0.10 \times 5 = 0.5$

Summing:

$$
\text{CPI}_{P2} = 2.4 + 2.0 + 3.0 + 0.5 = 7.9
$$

## Answer

The CPI of application $A$ on processor $P2$ is **7.9**.
