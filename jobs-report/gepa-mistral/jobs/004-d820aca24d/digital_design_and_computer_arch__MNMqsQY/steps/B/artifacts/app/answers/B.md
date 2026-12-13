To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P2$, we need to consider the changes in clock frequency and instruction latencies.

Given:
- The clock frequency of $P2$ is double that of $P1$.
- The latencies of the load, store, and arithmetic instructions increase by 2 cycles each.
- The latency of the branch instructions increases by 1 cycle.
- The compiler produces the same number of instructions for program $A$ on $P2$ as it does on $P1$.

First, let's determine the new latencies for each type of instruction on $P2$:
- Load instructions: $10 + 2 = 12$ cycles
- Store instructions: $8 + 2 = 10$ cycles
- Arithmetic instructions: $4 + 2 = 6$ cycles
- Branch instructions: $4 + 1 = 5$ cycles

Since the clock frequency is doubled, the effective cycles for each instruction are halved. Therefore, the effective cycles for each type of instruction on $P2$ are:
- Load instructions: $12 / 2 = 6$ cycles
- Store instructions: $10 / 2 = 5$ cycles
- Arithmetic instructions: $6 / 2 = 3$ cycles
- Branch instructions: $5 / 2 = 2.5$ cycles

Now, we calculate the CPI for application $A$ on $P2$ using the same distribution of instructions as before:
- Load instructions: 20% of all instructions, 6 cycles each
- Store instructions: 20% of all instructions, 5 cycles each
- Arithmetic instructions: 50% of all instructions, 3 cycles each
- Branch instructions: 10% of all instructions, 2.5 cycles each

The CPI is calculated as the weighted average of the effective cycles per instruction for each type of instruction. The formula for CPI is:

$$  \text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{Effective Cycles for Instruction Type})  $$

Substituting the given values:

$$  \text{CPI} = (0.20 \times 6) + (0.20 \times 5) + (0.50 \times 3) + (0.10 \times 2.5)  $$

Calculating each term:

$$  0.20 \times 6 = 1.2  $$
$$  0.20 \times 5 = 1  $$
$$  0.50 \times 3 = 1.5  $$
$$  0.10 \times 2.5 = 0.25  $$

Adding these together:

$$  \text{CPI} = 1.2 + 1 + 1.5 + 0.25 = 3.95  $$

Therefore, the CPI of application $A$ when executing on processor $P2$ is 3.95.