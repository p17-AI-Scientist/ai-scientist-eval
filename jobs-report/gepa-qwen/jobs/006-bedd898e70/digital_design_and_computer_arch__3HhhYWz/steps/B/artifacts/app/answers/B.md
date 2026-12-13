# Question B: CPI of Application A on Processor P2

## Given

Processor **P1** parameters (from Question A):

| Instruction Type | Cycles per Execution (P1) |
|---|---|
| Load               | 10                         |
| Store              | 8                          |
| Arithmetic         | 4                          |
| Branch             | 4                          |

Processor **P2** changes relative to P1:

- Clock frequency is **doubled** (but CPI is measured in cycles, not time, so frequency does not affect the cycle count per instruction).
- Cycle latencies increase by:

| Instruction Type | Additional Cycles | New Cycles (P2) |
|---|---|---|
| Load               | +2                  | 10 + 2 = 12  |
| Store              | +2                  | 8 + 2 = 10   |
| Arithmetic         | +2                  | 4 + 2 = 6    |
| Branch             | +1                  | 4 + 1 = 5    |

The **instruction mix** (same fraction of each instruction type) remains unchanged because the compiler and application A are identical:

| Instruction Type | Fraction of Total Instructions |
|---|---|
| Load               | 0.20                     |
| Store              | 0.20                     |
| Arithmetic         | 0.50                     |
| Branch             | 0.10                     |

## Reasoning

CPI depends only on the **number of cycles per instruction**, not on the clock frequency. Doubling the clock frequency halves the **execution time per cycle**, but it does not change the CPI (cycles per instruction).

CPI is the weighted average:

$$\text{CPI} = \sum_i f_i \cdot c_i$$

## Calculation

$$\begin{aligned}
\text{CPI}_{P2} &= (f_{\text{load}} \cdot c_{\text{load}}) + (f_{\text{store}} \cdot c_{\text{store}}) + (f_{\text{arith}} \cdot c_{\text{arith}}) + (f_{\text{branch}} \cdot c_{\text{branch}}) \\
&= (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5) \\
&= 2.4 + 2.0 + 3.0 + 0.5 \\
&= 7.9
\end{aligned}$$

## Answer

The CPI of application A when executing on processor P2 is **7.9**.

## Note on Clock Frequency

Doubling the clock frequency does **not** change the CPI, since CPI measures cycles per instruction, not time. However, the **execution time** per instruction increases because each cycle takes longer in terms of the number of cycles required. (Note: while the clock frequency is higher, the increase in cycles per instruction outweighs the frequency benefit for total execution time, but the question only asks for CPI.)
