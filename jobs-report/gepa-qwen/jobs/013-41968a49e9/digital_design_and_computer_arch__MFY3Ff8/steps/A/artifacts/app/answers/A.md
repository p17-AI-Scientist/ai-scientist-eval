# Performance Evaluation (II) — Question A

## Solution

### Problem Statement

Processor $P1$ executes instructions with the following cycle counts:

- Load: 10 cycles
- Store: 8 cycles
- Arithmetic: 4 cycles
- Branch: 4 cycles

Application $A$ has the following instruction mix:

- Load: 20% of all instructions
- Store: 20% of all instructions
- Arithmetic: 50% of all instructions
- Branch: 10% of all instructions

We are asked to compute the **CPI** (Cycles Per Instruction) of application $A$ on processor $P1$.

---

### Key Concept

The **CPI** is the average number of cycles each instruction takes to execute. For a processor with different latencies per instruction type, the CPI is the **weighted average** of the per-instruction-type latencies, where the weights are the fractions of each instruction type in the program:

$$
\text{CPI} = \sum_{i} f_i \cdot \text{CPI}_i
$$

where $f_i$ is the fraction of instructions of type $i$ in the program, and $\text{CPI}_i$ is the cycle count for instruction type $i$ (the time to execute one instance of that instruction on $P1$).

---

### Calculation

Let us verify that the instruction fractions sum to 1.0:

$$
f_{\text{load}} + f_{\text{store}} + f_{\text{arithmetic}} + f_{\text{branch}} = 0.20 + 0.20 + 0.50 + 0.10 = 1.00
$$

The fractions are valid and cover all instruction types.

Now we compute the weighted sum:

| Instruction Type | Fraction ($f_i$) | CPI per type ($\text{CPI}_i$) | Contribution ($f_i \cdot \text{CPI}_i$) |
|---|---|---|---|
| Load | 0.20 | 10 | $0.20 \times 10 = 2.0$ |
| Store | 0.20 | 8 | $0.20 \times 8 = 1.6$ |
| Arithmetic | 0.50 | 4 | $0.50 \times 4 = 2.0$ |
| Branch | 0.10 | 4 | $0.10 \times 4 = 0.4$ |
| **Total** | **1.00** | | **6.0** |

$$
\begin{align*}
\text{CPI} &= f_{\text{load}} \cdot \text{CPI}_{\text{load}} + f_{\text{store}} \cdot \text{CPI}_{\text{store}} + f_{\text{arithmetic}} \cdot \text{CPI}_{\text{arithmetic}} + f_{\text{branch}} \cdot \text{CPI}_{\text{branch}} \\
&= 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 4 \\
&= 2.0 + 1.6 + 2.0 + 0.4 \\
&= \boxed{6.0}
\end{align*}
$$

---

### Answer

The CPI of application $A$ on processor $P1$ is **6.0 cycles per instruction**.

This means that, on average, each instruction in application $A$ consumes 6 cycles when executed on processor $P1$. This value is consistent with expectations: arithmetic and branch instructions are fast (4 cycles) and they dominate the instruction mix (60% combined), while the more expensive load and store instructions pull the average up, yielding 6.0 cycles per instruction.
