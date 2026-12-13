# Performance Evaluation (II) — Question D

## Solution

### Problem Statement

Processor $P1$ has extra chip area for one improvement:

- **Option A (Faster Branch Unit):** Reduces branch instruction latency by a factor of 4
- **Option B (Faster Memory Device):** Reduces load and store (memory) instruction latencies by a factor of 2

We must choose the option that yields the **lowest CPI** for application $A$.

---

### Baseline: $P1$ CPI

From Question A, the baseline CPI of $P1$ is:

$$
\text{CPI}_{P1} = 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 4 = 6.0
$$

---

### Option A: Faster Branch Execution Unit

The branch latency is reduced by a factor of 4:

$$
\text{CPI}_{\text{branch},\text{optA}} = \frac{4}{4} = 1 \text{ cycle}
$$

All other instruction latencies remain unchanged.

$$
\begin{align*}
\text{CPI}_{\text{optA}} &= f_{\text{load}} \cdot 10 + f_{\text{store}} \cdot 8 + f_{\text{arithmetic}} \cdot 4 + f_{\text{branch}} \cdot 1 \\
&= 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 1 \\
&= 2.0 + 1.6 + 2.0 + 0.1 \\
&= \boxed{5.7}
\end{align*}
$$

**CPI reduction:** $6.0 - 5.7 = 0.3$

---

### Option B: Faster Memory Device

The memory operation latencies are reduced by a factor of 2:

$$
\text{CPI}_{\text{load},\text{optB}} = \frac{10}{2} = 5 \text{ cycles}, \quad
\text{CPI}_{\text{store},\text{optB}} = \frac{8}{2} = 4 \text{ cycles}
$$

All other instruction latencies remain unchanged.

$$
\begin{align*}
\text{CPI}_{\text{optB}} &= f_{\text{load}} \cdot 5 + f_{\text{store}} \cdot 4 + f_{\text{arithmetic}} \cdot 4 + f_{\text{branch}} \cdot 4 \\
&= 0.20 \times 5 + 0.20 \times 4 + 0.50 \times 4 + 0.10 \times 4 \\
&= 1.0 + 0.8 + 2.0 + 0.4 \\
&= \boxed{4.2}
\end{align*}
$$

**CPI reduction:** $6.0 - 4.2 = 1.8$

---

### Comparison

| Option | New CPI | CPI Reduction | % Improvement |
|---|---|---|---|
| Baseline ($P1$) | 6.0 | — | — |
| Option A: Faster Branch | 5.7 | 0.3 | 5.0% |
| Option B: Faster Memory | 4.2 | 1.8 | 30.0% |

**Option B (Faster Memory Device) is the better choice**, reducing the CPI from 6.0 to 4.2 — a 1.8-cycle improvement — compared to only a 0.3-cycle improvement from the faster branch unit.

### Why?

The faster memory device provides a significantly greater improvement because:
1. **Memory operations account for 40% of the instruction mix** (load: 20%, store: 20%), versus only 10% for branches.
2. **The absolute latency savings are larger**: each load saves 5 cycles and each store saves 4 cycles, while each branch saves only 3 cycles.
3. Combined, the memory option saves $0.20 \times 5 + 0.20 \times 4 = 1.8$ CPI, while the branch option saves only $0.10 \times 3 = 0.3$ CPI.

---

### Final Answer

Choose the **faster memory device**, which reduces the CPI from 6.0 to **4.2**, a 1.8-cycle improvement (30% reduction).
