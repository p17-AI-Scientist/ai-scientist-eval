The CPI (Cycles Per Instruction) is calculated by taking the weighted average of the cycles taken by each type of instruction, based on their frequency in the application.

Given:
- Load instructions: 20% of all instructions, taking 10 cycles each.
- Store instructions: 20% of all instructions, taking 8 cycles each.
- Arithmetic instructions: 50% of all instructions, taking 4 cycles each.
- Branch instructions: 10% of all instructions, taking 4 cycles each.

The CPI can be calculated as follows:

\[
\text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)
\]

\[
\text{CPI} = 2 + 1.6 + 2 + 0.4
\]

\[
\text{CPI} = 6
\]

So, the CPI of application \( A \) when executing on processor \( P1 \) is 6.
