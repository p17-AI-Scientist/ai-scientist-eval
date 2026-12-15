To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P2$, we need to consider the changes in clock frequency and instruction latencies.

1. **Clock Frequency**: The clock frequency of $P2$ is double that of $P1$. This means that each cycle of $P2$ is half the duration of each cycle of $P1$. However, the CPI is a measure of cycles per instruction, and it does not directly account for the clock frequency. Therefore, the change in clock frequency does not affect the CPI calculation.

2. **Instruction Latencies**: The latencies of the instructions on $P2$ are as follows:
   - Load instructions: 10 cycles + 2 cycles = 12 cycles
   - Store instructions: 8 cycles + 2 cycles = 10 cycles
   - Arithmetic instructions: 4 cycles + 2 cycles = 6 cycles
   - Branch instructions: 4 cycles + 1 cycle = 5 cycles

Given the following data:

- Load instructions: 20% of all instructions, 12 cycles each
- Store instructions: 20% of all instructions, 10 cycles each
- Arithmetic instructions: 50% of all instructions, 6 cycles each
- Branch instructions: 10% of all instructions, 5 cycles each

We can calculate the CPI as follows:

$$CPI = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5)$$\n$$CPI = 2.4 + 2 + 3 + 0.5$$\n$$CPI = 7.9$$\n
Therefore, the CPI of application $A$ when executing on processor $P2$ is 7.9.