**Answer (B.md)**  

---

### Understanding the effect of the new design  

* **Clock frequency** – P2 runs at **twice** the clock frequency of P1.  
  *The clock frequency does **not** affect the CPI value; CPI measures the average **number of cycles** an instruction needs, independent of how long each cycle lasts.*

* **Instruction latencies** – Each class of instruction takes **more cycles** on P2:

| Instruction type | Cycles on P1 | Increase (cycles) | **Cycles on P2** |
|------------------|--------------|-------------------|-------------------|
| Load             | 10           | +2                | **12**            |
| Store            | 8            | +2                | **10**            |
| Arithmetic       | 4            | +2                | **6**             |
| Branch           | 4            | +1                | **5**             |

The compiler is unchanged, therefore the **instruction mix** for application A remains:

* Load  20 %  → \(f_{\text{load}} = 0.20\)  
* Store  20 %  → \(f_{\text{store}} = 0.20\)  
* Arithmetic 50 % → \(f_{\text{arith}} = 0.50\)  
* Branch  10 %  → \(f_{\text{branch}} = 0.10\)

---

### CPI computation for P2  

CPI is the weighted average of the cycles per instruction:

\[
\text{CPI}_{P2}
= \sum_{i} f_i \times C_i
\]

where \(f_i\) is the fraction of instruction type *i* in the program and \(C_i\) is the number of cycles that type takes on P2.

\[
\begin{aligned}
\text{CPI}_{P2} &=
0.20 \times 12   \;+\;
0.20 \times 10   \;+\;
0.50 \times 6    \;+\;
0.10 \times 5   \\[4pt]
&= 2.4 \;+\; 2.0 \;+\; 3.0 \;+\; 0.5 \\[4pt]
&= 7.9
\end{aligned}
\]

---

## Result  

\[
\boxed{\text{CPI of application }A\text{ on processor }P2 = 7.9}
\]

The CPI rises from 6.0 on P1 to 7.9 on P2 because every instruction type (except branches, which increase by only one cycle) incurs an extra two‑cycle latency, outweighing the benefit of the doubled clock frequency when measuring **cycles per instruction**.
