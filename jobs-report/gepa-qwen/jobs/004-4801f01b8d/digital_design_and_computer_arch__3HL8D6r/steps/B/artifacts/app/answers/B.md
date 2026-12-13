# Question B: Performance of ISA B Processor in MIPS

## Given

- **Instructions Per Cycle (IPC)** for ISA B: $2$
- **Clock Rate** for ISA B: $600\ \text{MHz} = 600 \times 10^6\ \text{cycles/second}$

## Definition

**MIPS** stands for *Million Instructions Per Second*. It is computed as:

$$\text{MIPS} = \frac{\text{Instruction Rate (instructions/second)}}{10^6}$$

The instruction rate is the product of clock rate and IPC:

$$\text{Instruction Rate} = \text{Clock Rate} \times \text{IPC}$$

Combining these gives the compact formula (with clock rate expressed in MHz):

$$\text{MIPS} = \text{IPC} \times \text{Clock Rate (MHz)}$$

## Calculation

Substituting the values for ISA B:

$$\text{MIPS}_B = 2 \times 600 = 1{,}200$$

### Verification from First Principles

1. Clock rate $= 600\ \text{MHz} = 600{,}000{,}000\ \text{cycles/second}$
2. IPC $= 2\ \text{instructions/cycle}$
3. Instruction rate $= 600{,}000{,}000 \times 2 = 1{,}200{,}000{,}000\ \text{instructions/second}$
4. $\text{MIPS} = \dfrac{1{,}200{,}000{,}000}{1{,}000{,}000} = 1{,}200$

## Answer

The performance of the processor implementing ISA B is **1,200 MIPS**.
