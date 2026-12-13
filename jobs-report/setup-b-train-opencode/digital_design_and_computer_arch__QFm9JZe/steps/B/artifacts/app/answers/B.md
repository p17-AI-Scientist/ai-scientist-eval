### Question B (10 points)

To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P2$, we need to consider the changes in clock frequency and instruction latencies.

#### Given:
- **Clock frequency**: Doubles, so the new clock frequency is $2 \times$ the original.
- **Instruction latencies**:\n  - **Load instructions**: Increase by 2 cycles (originally 10 cycles, now $10 + 2 = 12$ cycles).
  - **Store instructions**: Increase by 2 cycles (originally 8 cycles, now $8 + 2 = 10$ cycles).
  - **Arithmetic instructions**: Increase by 2 cycles (originally 4 cycles, now $4 + 2 = 6$ cycles).
  - **Branch instructions**: Increase by 1 cycle (originally 4 cycles, now $4 + 1 = 5$ cycles).
- **Instruction distribution**: Same as for $P1$: 
  - **Load instructions**: 20% of all instructions.
  - **Store instructions**: 20% of all instructions.
  - **Arithmetic instructions**: 50% of all instructions.
  - **Branch instructions**: 10% of all instructions.

#### Calculation:
The CPI is calculated as the weighted average of the cycles per instruction for each type of instruction. The formula for CPI is:

$$\n\text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{Cycles for Instruction Type})\n$$

Substituting the given values:

$$\n\text{CPI} = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5)\n$$

Let's break it down step by step:

1. **Load instructions**:\n   $$\n0.20 \times 12 = 2.4\n$$

2. **Store instructions**:\n   $$\n0.20 \times 10 = 2\n$$

3. **Arithmetic instructions**:\n   $$\n0.50 \times 6 = 3\n$$

4. **Branch instructions**:\n   $$\n0.10 \times 5 = 0.5\n$$

Now, sum these values to get the CPI:

$$\n\text{CPI} = 2.4 + 2 + 3 + 0.5 = 7.9\n$$

#### Final Answer:\nThe CPI of application $A$ when executing on processor $P2$ is $7.9$.