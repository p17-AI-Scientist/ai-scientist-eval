To determine the CPI (Cycles Per Instruction) of application \( A \) when executing on processor \( P2 \), we follow these steps:

1. **Determine the new latencies for each instruction type on \( P2 \):**
   - **Load instructions:** Original latency = 10 cycles, increased by 2 cycles → New latency = 12 cycles
   - **Store instructions:** Original latency = 8 cycles, increased by 2 cycles → New latency = 10 cycles
   - **Arithmetic instructions:** Original latency = 4 cycles, increased by 2 cycles → New latency = 6 cycles
   - **Branch instructions:** Original latency = 4 cycles, increased by 1 cycle → New latency = 5 cycles

2. **Calculate the weighted average of the new latencies based on the instruction mix:**
   - **Load instructions:** 20% of all instructions → Contribution to CPI = \( 0.20 \times 12 = 2.4 \)
   - **Store instructions:** 20% of all instructions → Contribution to CPI = \( 0.20 \times 10 = 2.0 \)
   - **Arithmetic instructions:** 50% of all instructions → Contribution to CPI = \( 0.50 \times 6 = 3.0 \)
   - **Branch instructions:** 10% of all instructions → Contribution to CPI = \( 0.10 \times 5 = 0.5 \)

3. **Sum the contributions to get the CPI for \( P2 \):**
   \[
   \text{CPI}_{P2} = 2.4 + 2.0 + 3.0 + 0.5 = 7.9
   \]

Therefore, the CPI of application \( A \) when executing on processor \( P2 \) is:

\[
\boxed{7.9}
\]
