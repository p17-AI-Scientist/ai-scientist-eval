# Question B: Performance of Processor Implementing ISA B

## Given Parameters

- **Clock frequency** ($f$) = 600 MHz = $600 \times 10^6$ Hz (cycles per second)
- **Instructions per Cycle** (IPC) = 2 instructions/cycle

## Definition

MIPS (Millions of Instructions Per Second) is defined as:

$$\text{MIPS} = \frac{\text{Instructions per Second}}{10^6}$$

Equivalently, in terms of clock frequency and IPC:

$$\text{MIPS} = \frac{f \times \text{IPC}}{10^6}$$

## Derivation

The number of instructions executed per second is the product of the clock frequency (cycles per second) and the IPC (instructions per cycle):

$$\text{Instructions per Second} = f \times \text{IPC}$$

Substituting the given values:

$$\text{Instructions per Second} = (600 \times 10^6) \times 2 = 1{,}200 \times 10^6$$

Converting to MIPS by dividing by $10^6$:

$$\text{MIPS} = \frac{1{,}200 \times 10^6}{10^6} = 1{,}200$$

## Answer

$$\boxed{\text{MIPS}_B = 1200}$$

The processor implementing ISA B achieves **1,200 MIPS**.
