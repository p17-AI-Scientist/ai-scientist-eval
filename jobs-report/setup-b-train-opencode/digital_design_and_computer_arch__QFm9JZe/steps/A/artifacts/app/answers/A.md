### Question A (10 points)

To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P1$, we need to consider the distribution of different types of instructions and their respective execution times.

#### Given:
- **Load instructions**: 20% of all instructions, take 10 cycles each.
- **Store instructions**: 20% of all instructions, take 8 cycles each.
- **Arithmetic instructions**: 50% of all instructions, take 4 cycles each.
- **Branch instructions**: 10% of all instructions, take 4 cycles each.

#### Calculation:
The CPI is calculated as the weighted average of the cycles per instruction for each type of instruction. The formula for CPI is:

$$\n\text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{Cycles for Instruction Type})\n$$

Substituting the given values:

$$\n\text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)\n$$

Let's break it down step by step:

1. **Load instructions**:\n   $$\n0.20 \times 10 = 2\n$$

2. **Store instructions**:\n   $$\n0.20 \times 8 = 1.6\n$$

3. **Arithmetic instructions**:\n   $$\n0.50 \times 4 = 2\n$$

4. **Branch instructions**:\n   $$\n0.10 \times 4 = 0.4\n$$

Now, sum these values to get the CPI:

$$\n\text{CPI} = 2 + 1.6 + 2 + 0.4 = 6\n$$

#### Final Answer:\nThe CPI of application $A$ when executing on processor $P1$ is $6$.