# Question B: Performance of ISA B Processor in MIPS

## Given
- Clock rate of ISA $B$ processor: $f = 600\text{ MHz} = 600 \times 10^6\text{ cycles/s}$
- Instruction throughput of compiled benchmark code: $\text{IPC} = 2\text{ instructions/cycle}$

## Definitions
- **CPI** (Cycles Per Instruction) is the reciprocal of IPC:
  $$\text{CPI} = \frac{1}{\text{IPC}}$$
- **MIPS** (Millions of Instructions Per Second) is defined as:
  $$\text{MIPS} = \frac{\text{Instruction Rate}}{10^6} = \frac{\text{Clock Rate (Hz)}}{\text{CPI} \times 10^6}$$

## Solution
1. Compute CPI:
   $$\text{CPI} = \frac{1}{2} = 0.5\text{ cycles/instruction}$$

2. Compute the instruction rate:
   $$\text{Instruction Rate} = \frac{\text{Clock Rate}}{\text{CPI}} = \frac{600 \times 10^6}{0.5} = 1200 \times 10^6\text{ instructions/s}$$

3. Convert to MIPS:
   $$\text{MIPS} = \frac{1200 \times 10^6}{10^6} = 1200$$

   Equivalently, since $\text{MIPS} = \text{Clock Rate (MHz)} \times \text{IPC}$:
   $$\text{MIPS} = 600 \times 2 = 1200$$

## Answer
$$\boxed{1200\text{ MIPS}}$$
