# Solution to Question A — CPI of Application A on Processor P1

## Given Data

**Instruction-type CPIs for processor $P1$:**

| Instruction Type | CPI |
|:---:|:---:|
| Load  | 10  |
| Store | 8   |
| Arithmetic | 4 |
| Branch | 4   |

**Instruction mix for application $A$:**

| Instruction Type | Fraction |
|:---:|:---:|
| Load  | 20 %  ($0.20$) |
| Store | 20 %  ($0.20$) |
| Arithmetic | 50 % ($0.50$) |
| Branch | 10 %  ($0.10$) |

*Verification:* $0.20 + 0.20 + 0.50 + 0.10 = 1.00$ ✓ — the fractions cover the entire instruction set.

## Method

The **average CPI** (cycles per instruction) for an application on a processor is the **weighted sum** of each instruction type's CPI, where the weights are the fractional frequencies of those instructions in the application's dynamic instruction mix:

$$\text{CPI}_{\text{avg}} = \sum_{i} f_i \cdot \text{CPI}_i$$

where $f_i$ is the fraction of instructions of type $i$, and $\text{CPI}_i$ is the CPI for that instruction type.

## Computation

$$
\begin{aligned}
\text{CPI}_{\text{avg}} &= f_{\text{load}} \cdot \text{CPI}_{\text{load}} + f_{\text{store}} \cdot \text{CPI}_{\text{store}} + f_{\text{arith}} \cdot \text{CPI}_{\text{arith}} + f_{\text{branch}} \cdot \text{CPI}_{\text{branch}} \\
&= 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 4 \\
&= 2.00 + 1.60 + 2.00 + 0.40 \\
&= \boxed{6.00}
\end{aligned}
$$

## Answer

The CPI of application $A$ on processor $P1$ is **6.0** (or equivalently, **6.00**).

This means that, on average, each instruction executed by application $A$ on processor $P1$ takes 6 clock cycles to complete.
