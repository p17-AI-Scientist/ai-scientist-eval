To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P1$, we need to consider the weighted average of the cycles taken by each type of instruction based on their frequency in the application.

Here's the step-by-step calculation:

1. **Identify the cycles taken by each instruction type on processor $P1$:**
   - Load instructions: 10 cycles
   - Store instructions: 8 cycles
   - Arithmetic instructions: 4 cycles
   - Branch instructions: 4 cycles

2. **Identify the percentage of each instruction type in application $A$:**
   - Load instructions: 20% (0.20)
   - Store instructions: 20% (0.20)
   - Arithmetic instructions: 50% (0.50)
   - Branch instructions: 10% (0.10)

3. **Calculate the weighted average CPI:**

   $$\n   \text{CPI} = (\text{Cycles for Load} \times \text{Percentage of Load}) + (\text{Cycles for Store} \times \text{Percentage of Store}) + (\text{Cycles for Arithmetic} \times \text{Percentage of Arithmetic}) + (\text{Cycles for Branch} \times \text{Percentage of Branch})\n   $$

   Substituting the values:

   $$\n   \text{CPI} = (10 \times 0.20) + (8 \times 0.20) + (4 \times 0.50) + (4 \times 0.10)\n   $$

   $$\n   \text{CPI} = 2 + 1.6 + 2 + 0.4\n   $$

   $$\n   \text{CPI} = 6\n   $$

So, the CPI of application $A$ when executing on processor $P1$ is 6.