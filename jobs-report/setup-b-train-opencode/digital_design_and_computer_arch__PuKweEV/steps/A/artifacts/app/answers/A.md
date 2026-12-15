To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P1$, we need to consider the distribution of different types of instructions and their respective execution times.

The formula for CPI is given by:

$$  \text{CPI} = \sum (\text{Instruction Type Percentage} \times \text{Cycles for Instruction Type})  $$

Given the distribution of instructions in application $A$:

- Load instructions: 20% of all instructions, taking 10 cycles each
- Store instructions: 20% of all instructions, taking 8 cycles each
- Arithmetic instructions: 50% of all instructions, taking 4 cycles each
- Branch instructions: 10% of all instructions, taking 4 cycles each

We can calculate the CPI as follows:

$$  \text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)  $$

Let's break it down step by step:

1. Calculate the contribution of load instructions:
   $$  0.20 \times 10 = 2  $$

2. Calculate the contribution of store instructions:
   $$  0.20 \times 8 = 1.6  $$

3. Calculate the contribution of arithmetic instructions:
   $$  0.50 \times 4 = 2  $$

4. Calculate the contribution of branch instructions:
   $$  0.10 \times 4 = 0.4  $$

Now, sum these contributions to get the CPI:

$$  \text{CPI} = 2 + 1.6 + 2 + 0.4 = 6  $$

So, the CPI of application $A$ when executing on processor $P1$ is 6.