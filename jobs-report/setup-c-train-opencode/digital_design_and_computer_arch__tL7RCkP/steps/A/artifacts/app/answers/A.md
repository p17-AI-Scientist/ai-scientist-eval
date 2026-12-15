# Problem A: CPI of Application A on Processor P1

## Given

The multi-cycle processor $P1$ has the following cycle counts per instruction type:

| Instruction Type | Cycles per Instruction |
|---|---|
| Load | 10 |
| Store | 8 |
| Arithmetic | 4 |
| Branch | 4 |

The instruction mix of application $A$ is:

| Instruction Type | Fraction of All Instructions |
|---|---|
| Load | 20% ($0.20$) |
| Store | 20% ($0.20$) |
| Arithmetic | 50% ($0.50$) |
| Branch | 10% ($0.10$) |

## Solution

The **CPI (Cycles Per Instruction)** of a program on a processor is defined as the total number of clock cycles required to execute the program divided by the total number of instructions executed. For a processor with different cycle counts for each instruction type, the overall CPI is the **weighted average** of the per-instruction-type CPIs, where the weights are the fractions of each instruction type in the program's dynamic instruction mix.

Mathematically:

$$\text{CPI} = \sum_{i} \left( \text{fraction}_i \times \text{CPI}_i \right)$$

Applying this formula to application $A$ on processor $P1$:

$$\text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)$$

Computing each term:

- Load contribution: $0.20 \times 10 = 2.0$
- Store contribution: $0.20 \times 8 = 1.6$
- Arithmetic contribution: $0.50 \times 4 = 2.0$
- Branch contribution: $0.10 \times 4 = 0.4$

Summing all contributions:

$$\text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = 6.0$$

## Answer

$$\boxed{\text{CPI} = 6.0}$$
