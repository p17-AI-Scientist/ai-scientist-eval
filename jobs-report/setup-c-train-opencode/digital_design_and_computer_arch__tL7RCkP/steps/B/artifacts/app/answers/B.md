# Problem B: CPI of Application A on Processor P2

## Given

Processor $P2$ is derived from $P1$ with two changes:

1. The clock frequency is doubled (which halves the clock period). This affects **execution time** but **not** the CPI, since CPI counts cycles per instruction, not time.
2. The cycle latencies for each instruction type increase as follows:

| Instruction Type | $P1$ Cycles | Increase | $P2$ Cycles |
|---|---|---|---|
| Load | 10 | +2 | 12 |
| Store | 8 | +2 | 10 |
| Arithmetic | 4 | +2 | 6 |
| Branch | 4 | +1 | 5 |

The compiler produces the **same number and mix** of instructions for application $A$ as it did for $P1$:

| Instruction Type | Fraction of All Instructions |
|---|---|
| Load | 20% ($0.20$) |
| Store | 20% ($0.20$) |
| Arithmetic | 50% ($0.50$) |
| Branch | 10% ($0.10$) |

## Solution

The CPI is the weighted average of the per-instruction-type cycle counts:

$$\text{CPI} = \sum_{i} \left( \text{fraction}_i \times \text{CPI}_i \right)$$

Using the $P2$ cycle counts:

$$\text{CPI} = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5)$$

Computing each term:

- Load contribution: $0.20 \times 12 = 2.4$
- Store contribution: $0.20 \times 10 = 2.0$
- Arithmetic contribution: $0.50 \times 6 = 3.0$
- Branch contribution: $0.10 \times 5 = 0.5$

Summing all contributions:

$$\text{CPI} = 2.4 + 2.0 + 3.0 + 0.5 = 7.9$$

## Answer

$$\boxed{\text{CPI} = 7.9}$$
