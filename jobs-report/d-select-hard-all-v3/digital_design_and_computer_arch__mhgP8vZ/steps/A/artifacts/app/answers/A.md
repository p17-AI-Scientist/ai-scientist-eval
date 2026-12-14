The CPI (Cycles Per Instruction) is calculated as the weighted average of the cycles taken by each type of instruction, weighted by the frequency of each instruction type in the application.

Given:
- Load instructions: 20% of all instructions, 10 cycles each
- Store instructions: 20% of all instructions, 8 cycles each
- Arithmetic instructions: 50% of all instructions, 4 cycles each
- Branch instructions: 10% of all instructions, 4 cycles each

The CPI is calculated as follows:

CPI = (Percentage of Load Instructions × Cycles for Load) + (Percentage of Store Instructions × Cycles for Store) + (Percentage of Arithmetic Instructions × Cycles for Arithmetic) + (Percentage of Branch Instructions × Cycles for Branch)

Substituting the given values:

CPI = (0.20 × 10) + (0.20 × 8) + (0.50 × 4) + (0.10 × 4)

Calculating each term:

CPI = 2 + 1.6 + 2 + 0.4

Adding these values together:

CPI = 6

Therefore, the CPI of application A when executing on processor P1 is 6.