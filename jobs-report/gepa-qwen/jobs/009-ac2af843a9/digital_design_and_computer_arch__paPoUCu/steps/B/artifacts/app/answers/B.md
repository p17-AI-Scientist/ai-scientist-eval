# Performance Evaluation (I) — Question B

## Given

| Parameter | ISA B |
|---|---|
| IPC (Instructions Per Cycle) | 2 |
| Clock rate | 600 MHz |

## Goal

Compute the performance of the processor implementing ISA B in **MIPS** (Millions of Instructions Per Second).

## Solution

The relationship among clock rate, IPC, and instruction throughput is:

$$\text{Instruction Rate (instructions/sec)} = \text{IPC} \times \text{Clock Rate (cycles/sec)}$$

The clock rate of 600 MHz means:

$$\text{Clock Rate} = 600~\text{MHz} = 600 \times 10^6~\text{cycles/second}$$

Substituting the given values:

$$\text{Instruction Rate} = 2 \times (600 \times 10^6) = 1\,200 \times 10^6~\text{instructions/second}$$

MIPS is defined as millions of instructions per second:

$$\text{MIPS} = \frac{\text{Instructions Per Second}}{10^6} = \frac{1\,200 \times 10^6}{10^6} = 1\,200$$

## Answer

$$\boxed{1\,200~\text{MIPS}}$$
