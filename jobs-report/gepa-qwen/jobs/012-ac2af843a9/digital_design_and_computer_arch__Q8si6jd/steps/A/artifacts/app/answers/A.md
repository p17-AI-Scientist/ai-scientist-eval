# Question A: CPI of Application A on Processor P1

## Given

Processor **P1** instruction latencies:

| Instruction type | Cycles per instruction (CPI) |
|---|---|
| Load | 10 |
| Store | 8 |
| Arithmetic | 4 |
| Branch | 4 |

Instruction mix of application **A**:

| Instruction type | Fraction of total instructions |
|---|---|
| Load | 20% (0.20) |
| Store | 20% (0.20) |
| Arithmetic | 50% (0.50) |
| Branch | 10% (0.10) |

## Solution

The overall CPI (Cycles Per Instruction) for an application is the **weighted average** of the CPI of each instruction type, where the weights are the fractions of each instruction type in the program's dynamic instruction mix:

$$
\text{CPI} = \sum_{i} (\text{fraction}_i \times \text{CPI}_i)
$$

Substituting the given values:

$$
\text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)
$$

Computing each term individually:

- **Load:** $0.20 \times 10 = 2.0$
- **Store:** $0.20 \times 8 = 1.6$
- **Arithmetic:** $0.50 \times 4 = 2.0$
- **Branch:** $0.10 \times 4 = 0.4$

Summing these contributions:

$$
\text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = 6.0
$$

## Answer

The CPI of application $A$ on processor $P1$ is **6.0**.
