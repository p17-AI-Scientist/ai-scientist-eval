# Question D – Choosing the Extra Hardware  

The original multi‑cycle processor **P1** has the following instruction latencies  

| Instruction type | Latency (cycles) |
|------------------|------------------|
| Load             | 10               |
| Store            | 8                |
| Arithmetic       | 4                |
| Branch           | 4                |

The instruction mix of application **A** is  

* Load  20 %  
* Store  20 %  
* Arithmetic 50 %  
* Branch  10 %  

The CPI of the unmodified P1 (computed in Question A) is  

\[
\begin{aligned}
\text{CPI}_{P1}
&=0.2\cdot10 + 0.2\cdot8 + 0.5\cdot4 + 0.1\cdot4 \\[2mm]
&=2.0 + 1.6 + 2.0 + 0.4 \\[2mm]
&=6.0\;\text{cycles/instruction}.
\end{aligned}
\]

---

## Option 1 – Faster Branch Execution Unit  

The branch unit latency is reduced **by a factor of 4**.  

\[
\text{Branch latency}_{\text{new}} = \frac{4}{4}=1\;\text{cycle}.
\]

All other latencies stay the same. The resulting CPI is  

\[
\begin{aligned}
\text{CPI}_{\text{branch}} &=
0.2\cdot10 + 0.2\cdot8 + 0.5\cdot4 + 0.1\cdot1 \\[2mm]
&=2.0 + 1.6 + 2.0 + 0.1 \\[2mm]
&=5.7\;\text{cycles/instruction}.
\end{aligned}
\]

---

## Option 2 – Faster Memory Device  

The memory device halves the latency of **both** load and store instructions.  

\[
\begin{aligned}
\text{Load latency}_{\text{new}} &= \frac{10}{2}=5\;\text{cycles},\\
\text{Store latency}_{\text{new}}&= \frac{8}{2}=4\;\text{cycles}.
\end{aligned}
\]

Branch latency remains 4 cycles. The CPI becomes  

\[
\begin{aligned}
\text{CPI}_{\text{memory}} &=
0.2\cdot5 + 0.2\cdot4 + 0.5\cdot4 + 0.1\cdot4 \\[2mm]
&=1.0 + 0.8 + 2.0 + 0.4 \\[2mm]
&=4.2\;\text{cycles/instruction}.
\end{aligned}
\]

---

## Comparison and Decision  

| Design                           | CPI | Speed‑up vs. original P1 |
|----------------------------------|-----|--------------------------|
| Original P1                      | 6.0 | 1.00× (baseline) |
| Faster branch unit (Option 1)   | 5.7 | \( \frac{6.0}{5.7}\approx 1.05 \) (≈ 5 % faster) |
| Faster memory device (Option 2) | 4.2 | \( \frac{6.0}{4.2}\approx 1.43 \) (≈ 43 % faster) |

The memory‑focused improvement reduces the CPI from 6.0 to **4.2**, a **30 % reduction** in average cycles per instruction, whereas the branch‑focused improvement only reduces CPI to 5.7 (≈ 5 % reduction). Because execution time (for a given clock frequency) is directly proportional to CPI, the design that speeds up memory operations yields the **greater overall performance gain**.

### Choice  

**Implement the faster memory device** that halves the latency of load and store instructions. This design gives a CPI of 4.2, i.e., roughly **1.4 × faster** than the original processor, which is substantially better than the modest 1.05 × speed‑up provided by the faster branch unit.  

---  

*All calculations assume the same clock frequency as the original P1 and that the instruction count remains unchanged.*
