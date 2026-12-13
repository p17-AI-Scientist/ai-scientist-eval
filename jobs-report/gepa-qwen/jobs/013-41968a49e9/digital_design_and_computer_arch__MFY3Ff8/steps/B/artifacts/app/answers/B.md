# Performance Evaluation (II) — Question B

## Solution

### Problem Statement

Processor $P2$ is a new design based on $P1$ with the following changes:

1. **Clock frequency is doubled** compared to $P1$.
2. **Instruction latencies increase** on $P2$ relative to $P1$:
   - Load: +2 cycles
   - Store: +2 cycles
   - Arithmetic: +2 cycles
   - Branch: +1 cycle
3. The compiler is unchanged, so program $A$ generates the **same number of instructions** on both processors.

We are asked to compute the **CPI** of application $A$ on processor $P2$.

---

### Key Insight

**CPI is measured in cycles per instruction, not in time.** Therefore, the doubling of clock frequency does **not** directly affect the CPI. The only factor that changes CPI is the change in per-instruction cycle counts. The instruction mix (fractions) remains the same because the compiler produces the same instruction sequence.

---

### Step 1: Determine per-instruction latencies on $P2$

Starting from $P1$'s latencies:

| Instruction Type | $P1$ Latency (cycles) | Increase | $P2$ Latency (cycles) |
|---|---|---|---|
| Load | 10 | +2 | **12** |
| Store | 8 | +2 | **10** |
| Arithmetic | 4 | +2 | **6** |
| Branch | 4 | +1 | **5** |

---

### Step 2: Compute CPI for $P2$ using the same instruction mix

The instruction fractions are unchanged:

- $f_{\text{load}} = 0.20$
- $f_{\text{store}} = 0.20$
- $f_{\text{arithmetic}} = 0.50$
- $f_{\text{branch}} = 0.10$

The CPI is the weighted average:

$$
\begin{align*}
\text{CPI}_{P2} &= f_{\text{load}} \cdot \text{CPI}_{\text{load},P2} + f_{\text{store}} \cdot \text{CPI}_{\text{store},P2} + f_{\text{arithmetic}} \cdot \text{CPI}_{\text{arithmetic},P2} + f_{\text{branch}} \cdot \text{CPI}_{\text{branch},P2} \\
&= 0.20 \times 12 + 0.20 \times 10 + 0.50 \times 6 + 0.10 \times 5 \\
&= 2.4 + 2.0 + 3.0 + 0.5 \\
&= \boxed{7.9}
\end{align*}
$$

---

### Verification

| Instruction Type | Fraction ($f_i$) | $P2$ CPI per type | Contribution ($f_i \cdot \text{CPI}_i$) |
|---|---|---|---|
| Load | 0.20 | 12 | $0.20 \times 12 = 2.4$ |
| Store | 0.20 | 10 | $0.20 \times 10 = 2.0$ |
| Arithmetic | 0.50 | 6 | $0.50 \times 6 = 3.0$ |
| Branch | 0.10 | 5 | $0.10 \times 5 = 0.5$ |
| **Total** | **1.00** | | **7.9** |

Note: The clock frequency doubling would affect the **execution time** (since each cycle is half as long), but not the CPI itself, which is a count of cycles per instruction. The CPI only depends on the architecture's per-instruction latency and the instruction mix.

---

### Answer

The CPI of application $A$ on processor $P2$ is **7.9 cycles per instruction**.
