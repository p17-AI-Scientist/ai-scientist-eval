# Answer to Question C (Performance Evaluation II)

**Given**
- CPI on *P1*: **6.0 cycles/instruction**
- CPI on *P2*: **7.9 cycles/instruction**
- *P2* runs at **twice the clock frequency** of *P1*.

**Execution time per instruction**
The time taken for one instruction is:
\[
T = \frac{\text{CPI}}{\text{clock frequency}}
\]
Let the clock frequency of *P1* be \(f\). Then *P2* runs at \(2f\).

- *P1*: \(T_{P1}=\frac{6.0}{f}\)
- *P2*: \(T_{P2}=\frac{7.9}{2f}=\frac{3.95}{f}\)

Since \(3.95 < 6.0\), *P2* executes each instruction faster.

**Speedup of *P2* over *P1***
\[
\text{Speedup}=\frac{T_{P1}}{T_{P2}} = \frac{6.0/f}{3.95/f}=\frac{6.0}{3.95}=\frac{2\times 6.0}{7.9}\approx 1.52
\]
Thus *P2* is about **1.52 × faster** (≈ 52 % faster) than *P1* for the given application.

**Conclusion**
- The faster processor for application A is **P2**.
- The performance improvement (speedup) is **≈ 1.52** times, i.e., *P2* executes the program roughly **52 % faster** than *P1**.