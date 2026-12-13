# Performance Evaluation (I) — Question B

## Given Data

- Processor implementing ISA B:
  - **IPC** (Instructions Per Cycle) = 2
  - **Clock frequency** ($f$) = 600 MHz = $600 \times 10^6$ Hz

## Definition

MIPS (Millions of Instructions Per Second) is defined as:

$$\text{MIPS} = \frac{\text{Instruction Count}}{\text{Execution Time} \times 10^6}$$

## Derivation

The relationship between clock rate, IPC, and instruction throughput is:

1. Number of clock cycles per second = $f = 600 \times 10^6$ cycles/s
2. Instructions executed per second = $f \times \text{IPC}$

Therefore:

$$\text{Instructions per second} = f \times \text{IPC} = 600 \times 10^6 \times 2 = 1\,200 \times 10^6 = 1.2 \times 10^9$$

Converting to millions:

$$\text{MIPS} = \frac{1.2 \times 10^9}{10^6} = 1200$$

Alternatively, using the compact formula:

$$\text{MIPS} = \text{Clock Rate (MHz)} \times \text{IPC} = 600 \times 2 = \boxed{1200}$$

## Answer

**1200 MIPS**
