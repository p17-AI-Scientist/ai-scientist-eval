To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P2$, we need to consider the new latencies of the instructions and the doubled clock frequency.

Given:
- The clock frequency of $P2$ is double that of $P1$.
- The latencies of the instructions on $P2$ are:
  - Load instructions: 20% of all instructions, taking $10 \times 2 = 20$ cycles each.
  - Store instructions: 20% of all instructions, taking $8 \times 2 = 16$ cycles each.
  - Arithmetic instructions: 50% of all instructions, taking $4 \times 2 = 8$ cycles each.
  - Branch instructions: 10% of all instructions, taking $4 \times 1 = 4$ cycles each.

The formula for CPI is:

$$  \text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{Cycles for Instruction Type})  $$

Let's calculate it step by step:

1. **Load Instructions:**
   $$  0.20 \times 20 = 4  $$

2. **Store Instructions:**
   $$  0.20 \times 16 = 3.2  $$

3. **Arithmetic Instructions:**
   $$  0.50 \times 8 = 4  $$

4. **Branch Instructions:**
   $$  0.10 \times 4 = 0.4  $$

Now, sum these values to get the CPI:

$$  \text{CPI} = 4 + 3.2 + 4 + 0.4 = 11.6  $$

So, the CPI of application $A$ when executing on processor $P2$ is 11.6.