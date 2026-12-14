# Question D — Faster Branch Execution Unit vs. Faster Memory Device (10 points)

## Solution

### Given (from Problem Context)

| Instruction type | Cycle count ($\text{CPI}_i$) | Fraction ($f_i$) |
|---|---|---|
| Load               | 10                   | 20% = 0.20 |
| Store              | 8                    | 20% = 0.20 |
| Arithmetic         | 4                    | 50% = 0.50 |
| Branch             | 4                    | 10% = 0.10 |

Original CPI of $P1$: $\text{CPI}_{\text{orig}} = 6.0$.

The performance of a processor (for a fixed clock cycle and fixed instruction count) is inversely proportional to CPI. Lower CPI means higher performance. We evaluate both design options by computing the resulting CPI.

---

### Option 1: Faster Branch Execution Unit

The branch execution latency is reduced by a factor of 4:

$$
\text{CPI}_{\text{branch, new}} = \frac{4}{4} = 1 \text{ cycle}
$$

All other instruction latencies remain unchanged.

$$
\begin{align*}
\text{CPI}_{\text{branch opt}}
&= f_{\text{load}} \cdot \text{CPI}_{\text{load}}
 + f_{\text{store}} \cdot \text{CPI}_{\text{store}}
 + f_{\text{arith}} \cdot \text{CPI}_{\text{arith}}
 + f_{\text{branch}} \cdot \text{CPI}_{\text{branch, new}} \\[6pt]
&= 0.20 \times 10 \;+\; 0.20 \times 8 \;+\; 0.50 \times 4 \;+\; 0.10 \times 1 \\[6pt]
&= 2.00 \;+\; 1.60 \;+\; 2.00 \;+\; 0.10 \\[6pt]
&= 5.70
\end{align*}
$$

Speedup relative to $P1$:

$$
\text{Speedup}_{\text{branch}} = \frac{6.0}{5.70} \approx 1.053
$$

**Interpretation:** The branch unit improvement yields only a ~5.3% speedup because branch instructions constitute only 10% of the instruction mix. The benefit of a large per-branch improvement is largely diluted.

---

### Option 2: Faster Memory Device

Memory operations (both load and store) have their latency reduced by a factor of 2:

$$
\text{CPI}_{\text{load, new}} = \frac{10}{2} = 5 \text{ cycles}, \qquad
\text{CPI}_{\text{store, new}} = \frac{8}{2} = 4 \text{ cycles}
$$

Arithmetic and branch latencies remain unchanged.

$$
\begin{align*}
\text{CPI}_{\text{mem opt}}
&= f_{\text{load}} \cdot \text{CPI}_{\text{load, new}}
 + f_{\text{store}} \cdot \text{CPI}_{\text{store, new}}
 + f_{\text{arith}} \cdot \text{CPI}_{\text{arith}}
 + f_{\text{branch}} \cdot \text{CPI}_{\text{branch}} \\[6pt]
&= 0.20 \times 5 \;+\; 0.20 \times 4 \;+\; 0.50 \times 4 \;+\; 0.10 \times 4 \\[6pt]
&= 1.00 \;+\; 0.80 \;+\; 2.00 \;+\; 0.40 \\[6pt]
&= 4.20
\end{align*}
$$

Speedup relative to $P1$:

$$
\text{Speedup}_{\text{mem}} = \frac{6.0}{4.20} \approx 1.429
$$

**Interpretation:** The memory device improvement yields a ~42.9% speedup. This is because both loads and stores together account for 40% of all instructions, and both are affected simultaneously by the improvement.

---

### Comparison and Decision

| Design option | New CPI | Speedup vs. $P1$ |
|---|---|---|
| Faster branch unit | 5.70 | 1.053$\times$ |
| Faster memory device | 4.20 | 1.429$\times$ |

**Choice: Faster memory device.**

It produces a lower CPI (4.20 vs. 5.70) and a larger speedup (1.429$\times$ vs. 1.053$\times$).

**Key insight:** The memory device option benefits 40% of instructions (loads and stores), while the branch unit option benefits only 10% of instructions. Even though the per-instruction improvement is larger for the branch unit (a factor of 4 vs. a factor of 2), the much larger instruction footprint of memory operations makes the memory device improvement far more impactful overall. This illustrates a general principle in performance optimization: improvements applied to frequently-executed instruction types tend to have greater impact than larger improvements applied to infrequently-executed types.

$$
\boxed{\text{Choose the faster memory device}}
$$
