# Answer D

**Goal:** Decide whether to invest the extra chip area in a faster branch execution unit or a faster memory device for processor **$P_{1}$**.

### Baseline (processor $P_{1}$)
| Instruction type | Fraction $f_i$ | Latency (cycles) $C_i$ |
|------------------|----------------|------------------------|
| Load             | $0.20$         | $10$                   |
| Store            | $0.20$         | $8$                    |
| Arithmetic       | $0.50$         | $4$                    |
| Branch           | $0.10$         | $4$                    |

The baseline CPI (computed in Question A) is:
$$\text{CPI}_{\text{base}} = 0.20\times10 + 0.20\times8 + 0.50\times4 + 0.10\times4 = 6.0\text{ cycles/instruction}.$$ 

### Option 1 – Faster branch execution unit
The branch latency is reduced **by a factor of 4**.
$$C_{\text{branch}}' = \frac{4}{4}=1\text{ cycle}.$$
All other latencies stay the same.

CPI with this improvement:
\begin{aligned}
\text{CPI}_{\text{branch}} &= 0.20\times10 \;+\; 0.20\times8 \;+\; 0.50\times4 \;+\; 0.10\times1 \\
&= 2.0 \;+\; 1.6 \;+\; 2.0 \;+\; 0.1 \\
&= **5.7**\text{ cycles/instruction}.
\end{aligned}

### Option 2 – Faster memory device
The memory device halves the latency of **both** load and store operations (factor of 2).
$$C_{\text{load}}' = \frac{10}{2}=5\text{ cycles},\qquad C_{\text{store}}' = \frac{8}{2}=4\text{ cycles}.$$
Branch and arithmetic latencies remain unchanged.

CPI with the memory improvement:
\begin{aligned}
\text{CPI}_{\text{mem}} &= 0.20\times5 \;+\; 0.20\times4 \;+\; 0.50\times4 \;+\; 0.10\times4 \\
&= 1.0 \;+\; 0.8 \;+\; 2.0 \;+\; 0.4 \\
&= **4.2**\text{ cycles/instruction}.
\end{aligned}

### Comparison and decision
| Design                    | CPI | Speed‑up vs. baseline ($6.0 / \text{CPI}$) |
|---------------------------|-----|-------------------------------------------|
| Faster branch unit (×4)  | 5.7 | $6.0 / 5.7 \approx 1.05$ (≈ 5 % faster) |
| Faster memory device (×2) | 4.2 | $6.0 / 4.2 \approx 1.43$ (≈ 43 % faster) |

The memory‑centric improvement yields a **much lower CPI (4.2 vs. 5.7)** and a **greater overall speed‑up (~1.43×)** compared with the baseline.  The branch‑only improvement provides only a modest gain because branches constitute only 10 % of the instruction mix.

### Choice
**We choose to add the faster memory device.** It reduces the CPI from 6.0 to 4.2, giving roughly a 43 % reduction in execution time for the same program, whereas the branch improvement would reduce execution time by only about 5 %.

---
*All calculations are shown step‑by‑step as required for a written exam.*