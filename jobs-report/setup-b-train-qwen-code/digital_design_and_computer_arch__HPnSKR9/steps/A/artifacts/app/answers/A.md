To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P1$, we need to consider the weighted average of the cycles taken by each type of instruction based on their distribution in the application.

Given:
- Load instructions: 20% of all instructions, taking 10 cycles each.
- Store instructions: 20% of all instructions, taking 8 cycles each.
- Arithmetic instructions: 50% of all instructions, taking 4 cycles each.
- Branch instructions: 10% of all instructions, taking 4 cycles each.

The formula for CPI is:

$$  \text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{Cycles for Instruction Type})  $$

Let's calculate it step by step:

1. **Load Instructions:**
   $$  0.20 \times 10 = 2  $$

2. **Store Instructions:**
   $$  0.20 \times 8 = 1.6  $$

3. **Arithmetic Instructions:**
   $$  0.50 \times 4 = 2  $$

4. **Branch Instructions:**
   $$  0.10 \times 4 = 0.4  $$

Now, sum these values to get the CPI:

$$  \text{CPI} = 2 + 1.6 + 2 + 0.4 = 6  $$

So, the CPI of application $A$ when executing on processor $P1$ is 6.