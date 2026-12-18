# Performance Evaluation (I) — Question A

## Given Data

For the processor implementing ISA $A$:

- Instructions per cycle: $\text{IPC} = 10$
- Clock frequency: $f = 500~\text{MHz} = 500 \times 10^6~\text{cycles/s}$

## Definition

MIPS (Million Instructions Per Second) is defined as:

$$
\text{MIPS} = \frac{\text{Instruction Rate}}{10^6}
$$

where the instruction rate (instructions executed per second) is:

$$
\text{Instruction Rate} = \text{IPC} \times f
$$

This follows from the fundamental performance relationship:

$$
\text{Instruction Rate} = \frac{\text{Total Instructions}}{\text{Execution Time}} = \frac{C}{\text{Execution Time}} \times \frac{\text{Total Instructions}}{C} = \text{Clock Rate} \times \text{IPC}
$$

where $C$ is the total number of clock cycles and $\text{IPC} = \frac{\text{Total Instructions}}{C}$.

## Calculation

$$
\text{Instruction Rate}_A = \text{IPC}_A \times f_A = 10 \times (500 \times 10^6~\text{cycles/s}) = 5000 \times 10^6~\text{instructions/s}
$$

$$
\text{MIPS}_A = \frac{5000 \times 10^6}{10^6} = 5000
$$

## Answer

$$
\boxed{5000~\text{MIPS}}
$$
