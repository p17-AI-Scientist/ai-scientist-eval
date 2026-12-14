**Answer (C.md)**  

---

## Comparing execution times of P1 and P2  

The execution time of a program is  

\[
\text{Execution Time}= \text{(Number of instructions)} \times \text{CPI} \times \text{Clock‑cycle time}.
\]

For the same program **A** the instruction count \(I\) is identical on both processors, and the compiler generates the same instruction mix.  
Let  

* \(f_{1}\) = clock frequency of **P1** (Hz)  
* \(T_{1}=1/f_{1}\) = clock‑cycle time of **P1**  

P2 runs at **twice** the frequency, so  

\[
f_{2}=2f_{1},\qquad 
T_{2}= \frac{1}{f_{2}} = \frac{1}{2f_{1}} = \frac{T_{1}}{2}.
\]

From the previous parts we have  

* \(\text{CPI}_{P1}=6.0\)  
* \(\text{CPI}_{P2}=7.9\)

### Execution time expressions  

\[
\begin{aligned}
\text{Time}_{P1} &= I \times \text{CPI}_{P1} \times T_{1},\\
\text{Time}_{P2} &= I \times \text{CPI}_{P2} \times T_{2} 
                  = I \times \text{CPI}_{P2} \times \frac{T_{1}}{2}.
\end{aligned}
\]

### Ratio (speedup)  

\[
\frac{\text{Time}_{P2}}{\text{Time}_{P1}}
   = \frac{\displaystyle I\,\text{CPI}_{P2}\,\frac{T_{1}}{2}}
          {\displaystyle I\,\text{CPI}_{P1}\,T_{1}}
   = \frac{\text{CPI}_{P2}/2}{\text{CPI}_{P1}}
   = \frac{7.9/2}{6.0}
   = \frac{3.95}{6.0}
   \approx 0.658.
\]

Thus the execution time of P2 is **≈ 65.8 %** of the time taken by P1.

The conventional speed‑up factor (how many times faster P2 is) is the reciprocal:

\[
\text{Speedup}= \frac{\text{Time}_{P1}}{\text{Time}_{P2}}
              = \frac{1}{0.658}
              \approx 1.52.
\]

---

## Conclusion  

* **Processor P2** is the faster machine.  
* It executes application **A** about **1.52 ×** faster than P1, i.e., roughly **52 %** reduction in execution time.

---  