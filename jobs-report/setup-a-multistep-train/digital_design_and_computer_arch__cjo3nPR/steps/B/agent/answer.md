The **CPI** (Cycles Per Instruction) for processor \( P2 \) is calculated by taking the weighted average of the new cycles required for each type of instruction, based on their frequency in the application.

Given:
- Load instructions: 20% of all instructions, 10 + 2 = 12 cycles each
- Store instructions: 20% of all instructions, 8 + 2 = 10 cycles each
- Arithmetic instructions: 50% of all instructions, 4 + 2 = 6 cycles each
- Branch instructions: 10% of all instructions, 4 + 1 = 5 cycles each

The formula for CPI is:

\[
\text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{Cycles for Instruction Type})
\]

Substituting the given values:

\[
\text{CPI} = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5)
\]

Calculating each term:

\[
\text{CPI} = 2.4 + 2 + 3 + 0.5
\]

Adding them together:

\[
\text{CPI} = 7.9
\]

Therefore, the CPI of application \( A \) when executing on processor \( P2 \) is:

\[
\boxed{7.9}
\]
