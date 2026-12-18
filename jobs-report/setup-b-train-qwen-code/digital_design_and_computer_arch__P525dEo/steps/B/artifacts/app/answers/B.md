# Performance Evaluation (I) — Question B

## Given Data

For the processor implementing ISA $B$:

- Instructions per cycle: $\text{IPC} = 2$
- Clock frequency: $f = 600~\text{MHz} = 600 \times 10^6~\text{cycles/s}$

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
\text{Instruction Rate} = \text{Clock Rate} \times \text{IPC}
$$

## Calculation

$$
\text{Instruction Rate}_B = \text{IPC}_B \times f_B = 2 \times (600 \times 10^6~\text{cycles/s}) = 1200 \times 10^6~\text{instructions/s}
$$

$$
\text{MIPS}_B = \frac{1200 \times 10^6}{10^6} = 1200
$$

## Answer

$$
\boxed{1200~\text{MIPS}}
$$
