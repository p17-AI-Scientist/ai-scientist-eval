# Question B: Performance of Processor B in MIPS

## Given

- Processor implements ISA $B$.
- IPC (Instructions Per Cycle) = $2$.
- Clock frequency $f = 600$ MHz $= 600 \times 10^6$ Hz.

## Definition

The **MIPS** (Million Instructions Per Second) metric is defined as:

$$\text{MIPS} = \frac{\text{Instruction Count}}{\text{Execution Time} \times 10^6}$$

We derive a formula in terms of clock rate, IPC, and MIPS. First, note:

$$\text{Execution Time} = \frac{\text{Total Clock Cycles}}{f} = \frac{\text{Instruction Count} \times \text{CPI}}{f}$$

where CPI (Cycles Per Instruction) is the reciprocal of IPC:

$$\text{CPI} = \frac{1}{\text{IPC}}$$

Substituting into the MIPS formula:

$$\text{MIPS} = \frac{\text{Instruction Count}}{\left(\dfrac{\text{Instruction Count} \times \text{CPI}}{f}\right) \times 10^6}
= \frac{f}{\text{CPI} \times 10^6}$$

Since $\text{CPI} = \dfrac{1}{\text{IPC}}$, we obtain:

$$\text{MIPS} = \frac{f \times \text{IPC}}{10^6}$$

## Calculation

Substituting the given values for processor $B$:

$$\text{MIPS}_B = \frac{(600 \times 10^6) \times 2}{10^6}
= 600 \times 2
= 1200$$

## Answer

The performance of the processor implementing ISA $B$ is **1200 MIPS**.
