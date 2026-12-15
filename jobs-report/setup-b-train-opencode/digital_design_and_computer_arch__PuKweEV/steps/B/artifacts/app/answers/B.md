To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P2$, we need to consider the changes in clock frequency and instruction latencies.

Given:
- The clock frequency of $P2$ is double that of $P1$.
- The latencies of the instructions on $P2$ are increased as follows:
  - Load instructions: 10 cycles on $P1$ → 10 + 2 = 12 cycles on $P2$
  - Store instructions: 8 cycles on $P1$ → 8 + 2 = 10 cycles on $P2$
  - Arithmetic instructions: 4 cycles on $P1$ → 4 + 2 = 6 cycles on $P2$
  - Branch instructions: 4 cycles on $P1$ → 4 + 1 = 5 cycles on $P2$

The distribution of instructions in application $A$ remains the same:
- Load instructions: 20% of all instructions
- Store instructions: 20% of all instructions
- Arithmetic instructions: 50% of all instructions
- Branch instructions: 10% of all instructions

We can calculate the CPI for $P2$ as follows:

$$  \text{CPI} = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5)  $$

Let's break it down step by step:

1. Calculate the contribution of load instructions:
   $$  0.20 \times 12 = 2.4  $$

2. Calculate the contribution of store instructions:
   $$  0.20 \times 10 = 2  $$

3. Calculate the contribution of arithmetic instructions:
   $$  0.50 \times 6 = 3  $$

4. Calculate the contribution of branch instructions:
   $$  0.10 \times 5 = 0.5  $$

Now, sum these contributions to get the CPI:

$$  \text{CPI} = 2.4 + 2 + 3 + 0.5 = 7.9  $$

So, the CPI of application $A$ when executing on processor $P2$ is 7.9.