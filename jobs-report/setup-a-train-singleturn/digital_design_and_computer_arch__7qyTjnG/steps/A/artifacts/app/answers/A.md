# Answer – Question A  

**Given data**

| Instruction type | Fraction of instructions | Cycles per instruction |
|------------------|--------------------------|------------------------|
| Load             | \(f_{\text{LD}} = 0.20\) | \(C_{\text{LD}} = 10\) |
| Store            | \(f_{\text{ST}} = 0.20\) | \(C_{\text{ST}} = 8\)  |
| Arithmetic       | \(f_{\text{AR}} = 0.50\) | \(C_{\text{AR}} = 4\)  |
| Branch           | \(f_{\text{BR}} = 0.10\) | \(C_{\text{BR}} = 4\)  |

The CPI (cycles per instruction) of an application on a given processor is the **weighted average** of the cycles required for each instruction class, where the weights are the fractions of each class in the instruction mix.

\[
\text{CPI} = 
\sum_{i} f_i \, C_i
\]

---

## Calculation

\[
\begin{aligned}
\text{CPI} &= 
f_{\text{LD}} \, C_{\text{LD}}
+ f_{\text{ST}} \, C_{\text{ST}}
+ f_{\text{AR}} \, C_{\text{AR}}
+ f_{\text{BR}} \, C_{\text{BR}} \\[4pt]
&= (0.20)(10) + (0.20)(8) + (0.50)(4) + (0.10)(4) \\[4pt]
&= 2.0 + 1.6 + 2.0 + 0.4 \\[4pt]
&= 6.0
\end{aligned}
\]

---

## Result

The **CPI of application A on processor P1 is 6.0 cycles per instruction**.

(If the clock period of P1 were known, the execution time for a program containing \(N\) instructions could be obtained as \(T = \text{CPI} \times \text{clock period} \times N\).)
