# Question B: Performance of ISA B Processor in MIPS

## Given

- **Clock rate** of the ISA B processor: 600 MHz = 600 × 10⁶ cycles/s
- **Instructions per cycle (IPC)**: 2 instructions/cycle

## Definition

MIPS stands for *Millions of Instructions Per Second*. It is computed as:

$$\text{MIPS} = \frac{\text{Instruction Count}}{\text{Execution Time} \times 10^6}$$

Equivalently, using the relationship between clock rate, IPC, and instruction throughput:

$$\text{MIPS} = \frac{\text{Clock Rate (cycles/s)} \times \text{IPC}}{10^6}$$

## Calculation

Substituting the given values for the ISA B processor:

1. Clock rate = 600 MHz = 600 × 10⁶ cycles/s
2. IPC = 2 instructions/cycle

$$\text{MIPS}_B = \frac{600 \times 10^6 \text{ cycles/s} \times 2 \text{ instructions/cycle}}{10^6}$$

$$\text{MIPS}_B = \frac{1200 \times 10^6 \text{ instructions/s}}{10^6}$$

$$\text{MIPS}_B = 1200$$

## Answer

**The performance of the ISA B processor is 1200 MIPS.**
