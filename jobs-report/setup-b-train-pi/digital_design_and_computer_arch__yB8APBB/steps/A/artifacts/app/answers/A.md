To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P1$, we use the weighted average of the cycles taken by each type of instruction. The formula for CPI is given by:

$$CPI = \sum (\text{Instruction Type Weight} \times \text{Cycles for Instruction Type})$$}```markdown```

Given the following data:

- Load instructions: 20% of all instructions, 10 cycles each
- Store instructions: 20% of all instructions, 8 cycles each
- Arithmetic instructions: 50% of all instructions, 4 cycles each
- Branch instructions: 10% of all instructions, 4 cycles each

We can calculate the CPI as follows:

$$CPI = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)$$\n$$CPI = 2 + 1.6 + 2 + 0.4$$\n$$CPI = 6$$\n
Therefore, the CPI of application $A$ when executing on processor $P1$ is 6.