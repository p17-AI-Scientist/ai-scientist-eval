# Performance Evaluation (I) — Question A

## Given

| Parameter | ISA A |
|---|---|
| IPC (Instructions Per Cycle) | 10 |
| Clock rate | 500 MHz |

## Goal

Compute the performance of the processor implementing ISA A in **MIPS** (Millions of Instructions Per Second).

## Solution

The relationship among clock rate, IPC, and instruction throughput is:

$$\text{Instruction Rate (instructions/sec)} = \text{IPC} \times \text{Clock Rate (cycles/sec)}$$

The clock rate of 500 MHz means:

$$\text{Clock Rate} = 500~\text{MHz} = 500 \times 10^6~\text{cycles/second}$$

Substituting the given values:

$$\text{Instruction Rate} = 10 \times (500 \times 10^6) = 5\,000 \times 10^6~\text{instructions/second}$$

MIPS is defined as millions of instructions per second:

$$\text{MIPS} = \frac{\text{Instructions Per Second}}{10^6} = \frac{5\,000 \times 10^6}{10^6} = 5\,000$$

## Answer

$$\boxed{5\,000~\text{MIPS}}$$
