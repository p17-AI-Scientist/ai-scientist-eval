To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P2$, we need to consider the changes in the clock frequency and the latencies of the instructions.

1. **Identify the new latencies of each instruction type on processor $P2$:**
   - Load instructions: $10 \times 2 = 20$ cycles
   - Store instructions: $8 \times 2 = 16$ cycles
   - Arithmetic instructions: $4 \times 2 = 8$ cycles
   - Branch instructions: $4 \times 1 = 4$ cycles

2. **Identify the percentage of each instruction type in application $A$:**
   - Load instructions: 20% (0.20)
   - Store instructions: 20% (0.20)
   - Arithmetic instructions: 50% (0.50)
   - Branch instructions: 10% (0.10)

3. **Calculate the weighted average CPI:**

   $$\n   \text{CPI} = (\text{Cycles for Load} \times \text{Percentage of Load}) + (\text{Cycles for Store} \times \text{Percentage of Store}) + (\text{Cycles for Arithmetic} \times \text{Percentage of Arithmetic}) + (\text{Cycles for Branch} \times \text{Percentage of Branch})\n   $$

   Substituting the values:

   $$\n   \text{CPI} = (20 \times 0.20) + (16 \times 0.20) + (8 \times 0.50) + (4 \times 0.10)\n   $$

   $$\n   \text{CPI} = 4 + 3.2 + 4 + 0.4\n   $$

   $$\n   \text{CPI} = 11.6\n   $$

So, the CPI of application $A$ when executing on processor $P2$ is 11.6.