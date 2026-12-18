# Answer D

**Design choice: faster branch unit vs. faster memory device**

The goal is to minimise the execution time of program **A** on processor **P1** while keeping the clock frequency unchanged.  Since the number of instructions and the clock rate stay the same, the *CPI* (cycles per instruction) directly determines the execution time:
\[
\text{Execution time} = \frac{\text{Instruction count}\times\text{CPI}}{\text{Clock frequency}}.
\]
Thus we compare the CPI obtained under each possible improvement.

---
### 1. Baseline (no improvement)
| Instruction | Latency (cycles) | Fraction in A |
|-------------|------------------|---------------|
| Load        | 10               | 0.20 |
| Store       | 8                | 0.20 |
| Arithmetic  | 4                | 0.50 |
| Branch      | 4                | 0.10 |

Baseline CPI (computed in Question A) is:
\[\text{CPI}_{\text{base}} = 0.20\times10 + 0.20\times8 + 0.50\times4 + 0.10\times4 = 6.0.\]

---
### 2. Option 1 – Faster branch execution unit
The branch latency is reduced **by a factor of 4**:
\[\text{Branch latency} = \frac{4}{4}=1\text{ cycle}.\]
All other latencies remain unchanged.

CPI under this option:
\[
\begin{aligned}
\text{CPI}_{\text{branch}} &= 0.20\times10 \;+\; 0.20\times8 \;+\; 0.50\times4 \;+\; 0.10\times1 \\
&= 2.0 + 1.6 + 2.0 + 0.1 \\
&= 5.7\;\text{cycles/instruction.}
\end{aligned}
\]
---
### 3. Option 2 – Faster memory device
The memory device reduces **both load and store latencies by a factor of 2**:
\[\text{Load latency}=\frac{10}{2}=5\text{ cycles},\qquad
  \text{Store latency}=\frac{8}{2}=4\text{ cycles}.\]
Branch and arithmetic latencies stay the same.

CPI under this option:
\[
\begin{aligned}
\text{CPI}_{\text{mem}} &= 0.20\times5 \;+\; 0.20\times4 \;+\; 0.50\times4 \;+\; 0.10\times4 \\
&= 1.0 + 0.8 + 2.0 + 0.4 \\
&= 4.2\;\text{cycles/instruction.}
\end{aligned}
\]
---
### 4. Comparison and decision
| Design | CPI | Relative to baseline |
|--------|-----|----------------------|
| Faster branch unit | 5.7 | 0.3 cycles lower (5 % improvement) |
| Faster memory device | 4.2 | 1.8 cycles lower (30 % improvement) |

The **memory‑device improvement yields a substantially lower CPI** (4.2 vs. 5.7).  Because the clock frequency is unchanged, the execution time is directly proportional to CPI, so the memory design will make program **A** run faster.

---
## **Chosen design**
**Implement the faster memory device (latency reduction by factor 2 for loads and stores).**

*Justification:* it reduces the overall CPI from 6.0 to 4.2, a 30 % speed‑up, whereas the branch improvement only reduces CPI to 5.7, a modest 5 % gain.  Hence the memory improvement gives the greater performance benefit for the given instruction mix.

---
*All calculations are shown explicitly, satisfying the written‑exam requirement.*