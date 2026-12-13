# Solution to Question B — CPI of Application A on Processor P2

## Given Data

**P1 instruction-type CPIs:**

| Instruction Type | P1 CPI | Cycle Increase for P2 | P2 CPI |
|:---:|:---:|:---:|:---:|
| Load  | 10  | +2 | **12** |
| Store | 8   | +2 | **10** |
| Arithmetic | 4 | +2 | **6** |
| Branch | 4   | +1 | **5** |

**Instruction mix for application $A$ (unchanged):**

| Instruction Type | Fraction |
|:---:|:---:|
| Load  | 0.20 |
| Store | 0.20 |
| Arithmetic | 0.50 |
| Branch | 0.10 |

*Note:* The doubled clock frequency of $P2$ does **not** affect CPI. CPI is measured in cycles per instruction, not in time. The frequency change would only impact execution time (measured in seconds), not the number of cycles per instruction.

## Method

The average CPI is the weighted sum of each instruction type's CPI, using the instruction mix fractions as weights:

$$\text{CPI}_{\text{avg}} = \sum_{i} f_i \cdot \text{CPI}_i^{\,(P2)}$$

## Computation

$$
\begin{aligned}
\text{CPI}_{\text{avg}} &= f_{\text{load}} \cdot \text{CPI}_{\text{load}}^{(P2)} + f_{\text{store}} \cdot \text{CPI}_{\text{store}}^{(P2)} + f_{\text{arith}} \cdot \text{CPI}_{\text{arith}}^{(P2)} + f_{\text{branch}} \cdot \text{CPI}_{\text{branch}}^{(P2)} \\
&= 0.20 \times 12 + 0.20 \times 10 + 0.50 \times 6 + 0.10 \times 5 \\
&= 2.40 + 2.00 + 3.00 + 0.50 \\
&= \boxed{7.90}
\end{aligned}
$$

## Alternative Verification

The CPI increase is the weighted average of the per-instruction-type cycle increases:

$$
\begin{aligned}
\Delta \text{CPI} &= 0.20 \times 2 + 0.20 \times 2 + 0.50 \times 2 + 0.10 \times 1 \\
&= 0.40 + 0.40 + 1.00 + 0.10 \\
&= 1.90
\end{aligned}
$$

Since $\text{CPI}_{P1} = 6.00$, we have $\text{CPI}_{P2} = 6.00 + 1.90 = \boxed{7.90}$. ✓

## Answer

The CPI of application $A$ on processor $P2$ is **7.9** (or equivalently, **7.90**).
