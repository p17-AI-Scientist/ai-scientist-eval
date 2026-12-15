# Question B — Performance of ISA B Processor in MIPS

## Given

- **IPC** (Instructions Per Cycle) = 2
- **Clock frequency** $f$ = 600 MHz = $600 \times 10^6$ cycles / second

## Definition

The MIPS metric (Million Instructions Per Second) is defined as:

$$
\text{MIPS} = \frac{\text{Instruction Count}}{\text{Execution Time} \times 10^6}
$$

Since $\text{Execution Time} = \frac{\text{Clock Cycles}}{f} = \frac{\text{Instruction Count}}{\text{IPC}} \times \frac{1}{f}$, we can rewrite MIPS purely in terms of IPC and clock frequency:

$$
\text{MIPS} = \frac{\text{IPC} \times f}{10^6}
$$

When $f$ is expressed in MHz ($10^6$ Hz), the formula simplifies to:

$$
\text{MIPS} = \text{IPC} \times f_{\text{MHz}}
$$

## Calculation

Substituting the given values for the ISA B processor:

$$
\text{MIPS}_B = 2 \times 600 = 1200
$$

## Answer

The performance of the processor implementing ISA B is **1200 MIPS**.
