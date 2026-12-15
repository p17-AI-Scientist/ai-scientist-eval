# Question B: CPI of Application A on Processor P2

## Understanding the Design Change

Processor $P2$ doubles the clock frequency of $P1$. However, **CPI is measured in cycles per instruction**, not in time. Doubling the clock frequency alone does not change the CPI. What matters for CPI is the *number of cycles* each instruction class requires — and those latencies have increased.

The instruction mix fractions remain unchanged because the compiler produces the same number of instructions of each class for program $A$.

## Updated Cycle Counts for $P2$

Compared to $P1$, the latencies increase as follows:

| Instruction Class | $P1$ Cycles ($\text{CPI}_{i}^{(1)}$) | Increase | $P2$ Cycles ($\text{CPI}_{i}^{(2)}$) |
|---|---|---|---|
| Load | $10$ | $+2$ | $12$ |
| Store | $8$ | $+2$ | $10$ |
| Arithmetic | $4$ | $+2$ | $6$ |
| Branch | $4$ | $+1$ | $5$ |

The instruction mix fractions $f_i$ are identical to those in Question A:

$$f_{\text{load}} = 0.20,\quad f_{\text{store}} = 0.20,\quad f_{\text{arithmetic}} = 0.50,\quad f_{\text{branch}} = 0.10$$

## Calculation

$$\begin{aligned}
\text{CPI}^{(2)} &= f_{\text{load}} \cdot \text{CPI}_{\text{load}}^{(2)} + f_{\text{store}} \cdot \text{CPI}_{\text{store}}^{(2)} + f_{\text{arithmetic}} \cdot \text{CPI}_{\text{arithmetic}}^{(2)} + f_{\text{branch}} \cdot \text{CPI}_{\text{branch}}^{(2)} \\[6pt]
&= 0.20 \times 12 + 0.20 \times 10 + 0.50 \times 6 + 0.10 \times 5 \\[6pt]
&= 2.4 + 2.0 + 3.0 + 0.5 \\[6pt]
&= 7.9
\end{aligned}$$

## Result

$$\boxed{\text{CPI} = 7.9}$$
