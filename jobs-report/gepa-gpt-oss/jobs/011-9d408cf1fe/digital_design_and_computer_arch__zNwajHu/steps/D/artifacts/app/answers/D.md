# Answer to Question D

**Given:**
- Original processor **P1** instruction latencies (in cycles):
  - Load: 10
  - Store: 8
  - Arithmetic: 4
  - Branch: 4
- Application **A** instruction mix:
  - Load 20 % (0.20)
  - Store 20 % (0.20)
  - Arithmetic 50 % (0.50)
  - Branch 10 % (0.10)

We can add either:
1. **Faster branch unit** – branch latency reduced by a factor of 4.
2. **Faster memory device** – latency of *both* load and store instructions reduced by a factor of 2.

The decision is based on the resulting CPI for application **A**.

---
## 1. Design with Faster Branch Unit

Branch latency:
\[\text{Branch cycles}_{\text{new}} = \frac{4}{4}=1\text{ cycle}\]
All other latencies stay the same.

CPI calculation:
\[\begin{aligned}
\text{CPI}_{\text{branch}} &= 0.20\times10 \;+\; 0.20\times8 \;+\; 0.50\times4 \;+\; 0.10\times1\\
&= 2.0 \;+\; 1.6 \;+\; 2.0 \;+\; 0.1 \\
&= 5.7\text{ cycles/instruction}
\end{aligned}\]

---
## 2. Design with Faster Memory Device

Load and store latencies are halved:
\[\text{Load cycles}_{\text{new}} = \frac{10}{2}=5\]
\[\text{Store cycles}_{\text{new}} = \frac{8}{2}=4\]
Branch and arithmetic latencies remain at 4 cycles.

CPI calculation:
\[\begin{aligned}
\text{CPI}_{\text{memory}} &= 0.20\times5 \;+\; 0.20\times4 \;+\; 0.50\times4 \;+\; 0.10\times4\\
&= 1.0 \;+\; 0.8 \;+\; 2.0 \;+\; 0.4 \\
&= 4.2\text{ cycles/instruction}
\end{aligned}\]

---
## 3. Comparison & Decision

| Design                     | Resulting CPI |
|----------------------------|---------------|
| Faster branch unit         | 5.7           |
| Faster memory device       | 4.2           |

A lower CPI yields higher performance for the same clock frequency. The memory‑focused improvement gives a CPI of **4.2**, which is **significantly lower** than the 5.7 obtained with the branch improvement.

**Therefore, the better design choice is to incorporate the faster memory device.**
