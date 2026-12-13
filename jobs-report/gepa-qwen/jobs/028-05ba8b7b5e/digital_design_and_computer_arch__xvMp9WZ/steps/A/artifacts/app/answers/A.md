# Performance Evaluation (I) — Question A

## Given Data

- Processor implementing ISA A:
  - **IPC** (Instructions Per Cycle) = 10
  - **Clock frequency** ($f$) = 500 MHz = $500 \times 10^6$ Hz

## Definition

MIPS (Millions of Instructions Per Second) is defined as:

$$\text{MIPS} = \frac{\text{Instruction Count}}{\text{Execution Time} \times 10^6}$$

## Derivation

The relationship between clock rate, IPC, and instruction throughput is:

1. Number of clock cycles per second = $f = 500 \times 10^6$ cycles/s
2. Instructions executed per second = $f \times \text{IPC}$

Therefore:

$$\text{Instructions per second} = f \times \text{IPC} = 500 \times 10^6 \times 10 = 5\,000 \times 10^6 = 5 \times 10^9$$

Converting to millions:

$$\text{MIPS} = \frac{5 \times 10^9}{10^6} = 5000$$

Alternatively, using the compact formula:

$$\text{MIPS} = \frac{\text{Clock Rate (MHz)} \times \text{IPC}}{1} = 500 \times 10 = \boxed{5000}$$

## Answer

**5000 MIPS**
