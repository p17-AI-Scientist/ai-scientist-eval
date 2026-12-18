To determine which processor is faster, we need to calculate the execution time for application \( A \) on both processors \( P1 \) and \( P2 \).

### Execution Time for \( P1 \)

The CPI (Cycles Per Instruction) for \( P1 \) is calculated as follows:

\[
\text{CPI}_{P1} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4) = 2 + 1.6 + 2 + 0.4 = 6
\]

Assuming the clock cycle time for \( P1 \) is \( T \), the execution time \( \text{Time}_{P1} \) for \( N \) instructions is:

\[
\text{Time}_{P1} = N \times \text{CPI}_{P1} \times T = N \times 6 \times T
\]

### Execution Time for \( P2 \)

The CPI for \( P2 \) is calculated as follows:

\[
\text{CPI}_{P2} = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5) = 2.4 + 2 + 3 + 0.5 = 7.9
\]

The clock frequency of \( P2 \) is doubled, so the clock cycle time for \( P2 \) is \( \frac{T}{2} \). The execution time \( \text{Time}_{P2} \) for \( N \) instructions is:

\[
\text{Time}_{P2} = N \times \text{CPI}_{P2} \times \frac{T}{2} = N \times 7.9 \times \frac{T}{2} = N \times 3.95 \times T
\]

### Comparison

To determine which processor is faster, we compare the execution times:

\[
\text{Time}_{P1} = N \times 6 \times T
\]
\[
\text{Time}_{P2} = N \times 3.95 \times T
\]

Since \( 3.95 \times T < 6 \times T \), \( P2 \) is faster than \( P1 \).

### Speedup

The speedup \( S \) of \( P2 \) over \( P1 \) is given by:

\[
S = \frac{\text{Time}_{P1}}{\text{Time}_{P2}} = \frac{N \times 6 \times T}{N \times 3.95 \times T} = \frac{6}{3.95} \approx 1.52
\]

Thus, \( P2 \) is approximately 1.52 times faster than \( P1 \).

### Final Answer

\[
\boxed{P2 \text{ is faster than } P1 \text{ by a factor of approximately } 1.52}
\]
