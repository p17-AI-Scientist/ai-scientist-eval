**Answer to Question B**

The CPI (cycles per instruction) of an application is the weighted average of the instruction latencies, where the weights are the fractions of each instruction type in the program.

---

### 1.  Determine the new latencies on **P2**

| Instruction type | Latency on **P1** (cycles) | Increase (cycles) | Latency on **P2** (cycles) |
|------------------|----------------------------|-------------------|----------------------------|
| Load             | 10                         | +2                | **12**                     |
| Store            | 8                          | +2                | **10**                     |
| Arithmetic       | 4                          | +2                | **6**                      |
| Branch           | 4                          | +1                | **5**                      |

The clock frequency of **P2** is twice that of **P1**, but CPI is defined **in cycles**, not in time, so the frequency change does **not** affect the CPI calculation.

---

### 2.  Instruction mix for application **A**

- Load : 20 %  → 0.20  
- Store: 20 %  → 0.20  
- Arithmetic: 50 % → 0.50  
- Branch: 10 % → 0.10  

(The fractions sum to 1.)

---

### 3.  Compute the average CPI

\[
\begin{aligned}
\text{CPI}_{\text{P2}} &=
0.20 \times 12 \;+\;
0.20 \times 10 \;+\;
0.50 \times 6 \;+\;
0.10 \times 5 \\[4pt]
&= 2.4 \;+\; 2.0 \;+\; 3.0 \;+\; 0.5 \\[4pt]
&= \boxed{7.9\ \text{cycles per instruction}}
\end{aligned}
\]

---

**Explanation:**  
Each instruction type contributes its latency multiplied by its occurrence probability. Summing these contributions yields the average number of cycles required to execute one instruction of program **A** on **P2**. The doubled clock frequency influences execution *time* (through a halved clock period) but does **not** change the CPI itself.
