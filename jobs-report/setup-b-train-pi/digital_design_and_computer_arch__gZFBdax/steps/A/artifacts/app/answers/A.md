# Question A: Performance of Processor A in MIPS

## Given

- Processor implements ISA $A$.
- IPC (Instructions Per Cycle) = $10$.
- Clock frequency $f = 500$ MHz $= 500 \times 10^6$ Hz.

## Definition

The **MIPS** (Million Instructions Per Second) metric is defined as:

$$\text{MIPS} = \frac{\text{Instruction Count}}{\text{Execution Time} \times 10^6}$$

By definition, IPC and CPI (Cycles Per Instruction) are reciprocals:

$$\text{IPC} = \frac{1}{\text{CPI}}$$

We can rewrite MIPS in terms of the clock rate and CPI using the relationship:

$$\text{Execution Time} = \frac{\text{Total Clock Cycles}}{f} = \frac{\text{Instruction Count} \times \text{CPI}}{f}$$

Substituting into the MIPS formula:

$$\text{MIPS} = \frac{\text{Instruction Count}}{\left(\dfrac{\text{Instruction Count} \times \text{CPI}}{f}\right) \times 10^6}
= \frac{f}{\text{CPI} \times 10^6}$$

Since $\text{CPI} = \dfrac{1}{\text{IPC}}$, this becomes:

$$\text{MIPS} = \frac{f \times \text{IPC}}{10^6}$$

## Calculation

Substituting the given values:

$$\text{MIPS}_A = \frac{(500 \times 10^6) \times 10}{10^6}
= 500 \times 10
= 5000$$

## Answer

The performance of the processor implementing ISA $A$ is **5000 MIPS**.
