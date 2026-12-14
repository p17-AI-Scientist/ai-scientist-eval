The **CPI** (Cycles Per Instruction) is calculated by taking the weighted average of the cycles required for each type of instruction, based on their frequency in the application.

Given:
- Load instructions: 20% of all instructions, 10 cycles each
- Store instructions: 20% of all instructions, 8 cycles each
- Arithmetic instructions: 50% of all instructions, 4 cycles each
- Branch instructions: 10% of all instructions, 4 cycles each

The formula for CPI is:

\[
\text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{Cycles for Instruction Type})
\]

Substituting the given values:

\[
\text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)
\]

Calculating each term:

\[
\text{CPI} = 2 + 1.6 + 2 + 0.4
\]

Adding them together:

\[
\text{CPI} = 6
\]

Therefore, the CPI of application \( A \) when executing on processor \( P1 \) is:

\[
\boxed{6}
\]
