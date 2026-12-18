**Answer to Question C**

---

### 1.  Recap of the data  

| Instruction type | % of instructions | P1 cycles / instr. | P2 cycles / instr. |
|------------------|-------------------|--------------------|--------------------|
| Load             | 20 %               | 10                 | 12  (=10+2) |
| Store            | 20 %               | 8                  | 10  (=8+2) |
| Arithmetic       | 50 %               | 4                  | 6   (=4+2) |
| Branch           | 10 %               | 4                  | 5   (=4+1) |

The clock frequency of **P2** is **twice** that of **P1**:

\[
f_{2}=2f_{1}\qquad\Longrightarrow\qquad T_{clk,2}= \frac{1}{f_{2}} =\frac{1}{2f_{1}} =\frac{T_{clk,1}}{2}
\]

The number of instructions executed for program \(A\) is identical on the two processors.

---

### 2.  CPI of the two processors (already obtained)

\[
\begin{aligned}
\text{CPI}_{1}&=0.2(10)+0.2(8)+0.5(4)+0.1(4)=6.0\\[4pt]
\text{CPI}_{2}&=0.2(12)+0.2(10)+0.5(6)+0.1(5)=7.9
\end{aligned}
\]

---

### 3.  Execution‑time comparison  

For a program with \(I\) instructions

\[
\begin{aligned}
T_{1} &= I \times \text{CPI}_{1}\times T_{clk,1}\\[4pt]
T_{2} &= I \times \text{CPI}_{2}\times T_{clk,2}
       = I \times \text{CPI}_{2}\times \frac{T_{clk,1}}{2}
\end{aligned}
\]

The ratio of the two execution times is therefore

\[
\frac{T_{2}}{T_{1}} = 
\frac{\text{CPI}_{2}}{\text{CPI}_{1}} \times \frac{1}{2}
= \frac{7.9}{6.0}\times\frac{1}{2}
=0.6583\; .
\]

Hence the **speedup** of P2 over P1 is

\[
\text{Speedup}= \frac{T_{1}}{T_{2}}=
\frac{1}{0.6583}\approx 1.52 .
\]

---

### 4.  Conclusion  

- **Processor P2 is faster** than processor P1.  
- It executes the same program about **1.5 × (≈ 1.52 ×) faster** than P1.

The improvement stems from the doubled clock frequency, which more than compensates for the increase in average cycles per instruction.
