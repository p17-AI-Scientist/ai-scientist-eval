To determine which processor is faster, we need to calculate the **Execution Time** for each processor. The execution time is given by:

\[
\text{Execution Time} = \text{CPI} \times \text{Number of Instructions} \times \frac{1}{\text{Clock Frequency}}
\]

Let \( N \) be the total number of instructions and \( f_1 \) be the clock frequency of \( P1 \). The clock frequency of \( P2 \) is \( 2f_1 \).

For processor \( P1 \):

\[
\text{Execution Time}_{P1} = \text{CPI}_{P1} \times N \times \frac{1}{f_1} = 6 \times N \times \frac{1}{f_1} = \frac{6N}{f_1}
\]

For processor \( P2 \):

\[
\text{Execution Time}_{P2} = \text{CPI}_{P2} \times N \times \frac{1}{2f_1} = 7.9 \times N \times \frac{1}{2f_1} = \frac{7.9N}{2f_1}
\]

To compare the execution times, we can compute the ratio:

\[
\frac{\text{Execution Time}_{P1}}{\text{Execution Time}_{P2}} = \frac{\frac{6N}{f_1}}{\frac{7.9N}{2f_1}} = \frac{6}{7.9} \times 2 = \frac{12}{7.9} \approx 1.52
\]

This means that \( P2 \) is approximately 1.52 times faster than \( P1 \).

Therefore, processor \( P2 \) is faster than \( P1 \) by a factor of approximately:

\[
\boxed{1.52}
\]
