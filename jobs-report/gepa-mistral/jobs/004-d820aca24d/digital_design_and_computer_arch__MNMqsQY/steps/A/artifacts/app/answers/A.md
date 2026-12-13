To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P1$, we need to consider the distribution of different types of instructions and their respective execution times.

Given:
- Load instructions: 20% of all instructions, 10 cycles each
- Store instructions: 20% of all instructions, 8 cycles each
- Arithmetic instructions: 50% of all instructions, 4 cycles each
- Branch instructions: 10% of all instructions, 4 cycles each

The CPI is calculated as the weighted average of the cycles per instruction for each type of instruction. The formula for CPI is:

$$  \text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{Cycles for Instruction Type})  $$

Substituting the given values:

$$  \text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)  $$

Calculating each term:

$$  0.20 \times 10 = 2  $$
$$  0.20 \times 8 = 1.6  $$
$$  0.50 \times 4 = 2  $$
$$  0.10 \times 4 = 0.4  $$

Adding these together:

$$  \text{CPI} = 2 + 1.6 + 2 + 0.4 = 6  $$

Therefore, the CPI of application $A$ when executing on processor $P1$ is 6.