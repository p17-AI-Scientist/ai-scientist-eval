# Answer to Question B: Performance in MIPS for ISA B

## Given

- Processor implementing ISA B:
  - Clock rate = 600 MHz = $600 \times 10^6$ Hz
  - IPC (Instructions Per Cycle) = 2

## Solution

The performance metric **MIPS** (Millions of Instructions Per Second) is defined as:

$$\text{MIPS} = \frac{\text{Instruction Rate}}{10^6}$$

where the **Instruction Rate** is the number of instructions executed per second.

The instruction rate relates to the clock rate and the IPC as follows:

$$\text{Instruction Rate} = \text{IPC} \times \text{Clock Rate}$$

Alternatively, using CPI (Cycles Per Instruction), where $\text{CPI} = \frac{1}{\text{IPC}}$, the standard MIPS formula is:

$$\text{MIPS} = \frac{\text{Clock Rate}}{\text{CPI} \times 10^6}$$

Substituting $\text{CPI} = \frac{1}{\text{IPC}}$ gives:

$$\text{MIPS} = \text{IPC} \times \frac{\text{Clock Rate}}{10^6}$$

Since the clock rate is already given in MHz ($600 \times 10^6$ Hz), dividing by $10^6$ yields the clock rate in MHz:

$$\text{MIPS} = \text{IPC} \times \text{Clock Rate (in MHz)}$$

Plugging in the values for ISA B:

$$\text{MIPS}_B = 2 \times 600 = 1200$$

## Verification via first principles

1. Instructions executed per second = IPC $\times$ Clock Rate = $2 \times 600 \times 10^6$ = $1.2 \times 10^9$ instructions/s
2. MIPS = $\dfrac{1.2 \times 10^9}{10^6} = 1200$ MIPS

## Answer

The performance of the processor implementing ISA B is **1200 MIPS**.
