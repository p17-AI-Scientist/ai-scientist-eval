**Answer (D.md)**  

---

## 1.  Baseline – processor P1  

| Instruction type | Frequency in A | Latency on P1 (cycles) |
|------------------|----------------|------------------------|
| Load             | 0.20           | 10                     |
| Store            | 0.20           | 8                      |
| Arithmetic       | 0.50           | 4                      |
| Branch           | 0.10           | 4                      |

Baseline CPI (computed in part A):  

\[
\text{CPI}_{\text{P1}} = 0.20\!\times\!10 + 0.20\!\times\!8 + 0.50\!\times\!4 + 0.10\!\times\!4 = 6.0 .
\]

The clock frequency is unchanged for any modification of P1, therefore a **lower CPI directly translates into a faster execution time**.

---

## 2.  Two possible enhancements  

Only **one** of the following can be added (the extra area permits either a faster branch unit **or** a faster memory device).

### 2.1  Faster branch execution unit  

*Reduction factor*: 4 → branch latency becomes  

\[
C_{\text{branch}}^{\prime}= \frac{4}{4}=1\;\text{cycle}.
\]

All other instruction latencies stay the same.

\[
\begin{aligned}
\text{CPI}_{\text{P1+branch}} &=
0.20\!\times\!10 \;+\; 0.20\!\times\!8 \;+\; 0.50\!\times\!4 \;+\; 0.10\!\times\!1  \\[2pt]
&= 2.0 + 1.6 + 2.0 + 0.1 = \mathbf{5.7}.
\end{aligned}
\]

### 2.2  Faster memory device  

*Reduction factor*: 2 for **both** load and store operations  

\[
\begin{aligned}
C_{\text{load}}^{\prime}  &= \frac{10}{2}=5\;\text{cycles},\\
C_{\text{store}}^{\prime} &= \frac{8}{2}=4\;\text{cycles}.
\end{aligned}
\]

Branch and arithmetic latencies remain unchanged.

\[
\begin{aligned}
\text{CPI}_{\text{P1+mem}} &=
0.20\!\times\!5 \;+\; 0.20\!\times\!4 \;+\; 0.50\!\times\!4 \;+\; 0.10\!\times\!4 \\[2pt]
&= 1.0 + 0.8 + 2.0 + 0.4 = \mathbf{4.2}.
\end{aligned}
\]

---

## 3.  Comparison  

| Design                     | CPI | Improvement over baseline |
|----------------------------|-----|---------------------------|
| P1 (no change)             | 6.0 | –                         |
| P1 + faster branch unit    | 5.7 | \( \displaystyle \frac{6.0-5.7}{6.0}=5\% \) reduction |
| P1 + faster memory device  | 4.2 | \( \displaystyle \frac{6.0-4.2}{6.0}=30\% \) reduction |

Because the clock frequency is identical for all three variants, the **execution time is proportional to the CPI**.  
The memory‑device option yields a **30 % lower CPI** (and therefore 30 % faster execution) compared with the original processor, whereas the branch‑unit improvement gives only a 5 % reduction.

---

## 4.  Decision  

**Choose the faster memory device** (load/store latency halved).  

*Rationale*:  

* It gives the greatest reduction in the average number of cycles per instruction (CPI = 4.2 versus 5.7).  
* The program’s instruction mix is dominated by arithmetic (50 %) and memory operations (20 % loads + 20 % stores = 40 %). Reducing the cost of the larger 40 % portion yields a larger overall benefit than reducing the relatively small 10 % branch fraction.  

Hence, the design that adds a faster memory subsystem provides the best performance improvement for application A on processor P1.  