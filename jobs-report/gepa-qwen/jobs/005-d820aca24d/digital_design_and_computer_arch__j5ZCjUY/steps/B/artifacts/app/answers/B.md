# Performance Evaluation (II) — Solution to Question B

## Problem Statement (Recap)

Processor $P2$ is derived from $P1$ with the following changes:

1. **Clock frequency is doubled.** This halves the clock cycle time. However, CPI measures *cycles per instruction*, not time, so the clock frequency is **irrelevant** for computing CPI.
2. **Instruction latencies increase** as follows:

   | Instruction Type | CPI on $P1$ | Cycle Increase | CPI on $P2$ |
   |---|---|---|---|
   | Load               | 10            | +2              | 12         |
   | Store              | 8             | +2              | 10         |
   | Arithmetic         | 4             | +2              | 6          |
   | Branch             | 4             | +1              | 5          |

3. The **instruction mix is unchanged**: 20 % load, 20 % store, 50 % arithmetic, 10 % branch.
4. The **total number of instructions is the same** (the compiler has not been changed).

## Reasoning

CPI depends only on the instruction mix and the per-instruction cycle counts. The clock frequency affects the *execution time* (through $\text{Time} = \text{Instruction Count} \times \text{CPI} \times \text{Clock Cycle Time}$), but it does **not** affect the CPI itself.

The CPI of application $A$ on processor $P2$ is therefore the same weighted-average formula as before, but with the updated cycle counts:

$$
\text{CPI}_{P2} = \sum_i f_i \cdot C_{i,P2}
$$

## Calculation

$$
\begin{align*}
\text{CPI}_{P2} &= f_{\text{load}} \cdot C_{\text{load},P2} + f_{\text{store}} \cdot C_{\text{store},P2} + f_{\text{arithmetic}} \cdot C_{\text{arithmetic},P2} + f_{\text{branch}} \cdot C_{\text{branch},P2} \\
&= 0.20 \times 12 + 0.20 \times 10 + 0.50 \times 6 + 0.10 \times 5 \\
&= 2.40 + 2.00 + 3.00 + 0.50 \\
&= 7.90
\end{align*}
$$

## Answer

The CPI of application $A$ on processor $P2$ is **7.90**.
