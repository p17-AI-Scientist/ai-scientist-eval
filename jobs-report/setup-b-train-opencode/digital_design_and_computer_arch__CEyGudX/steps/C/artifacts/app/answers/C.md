# Answer to Question C (Performance Evaluation)

## Data from previous parts
- **Processor P1**:
  - CPI \(C_{1}\) = 6.0 cycles/instruction (from Question A)
  - Clock frequency \(f_{1}\) (arbitrary reference value)
- **Processor P2**:
  - CPI \(C_{2}\) = 7.9 cycles/instruction (from Question B)
  - Clock frequency is **doubled**: \(f_{2}=2 f_{1}\)

## Execution‑time per instruction
The execution time for one instruction is:
\[
T = \frac{\text{CPI}}{f}
\]
where \(f\) is the clock frequency.

- For **P1**:
  \[T_{1}=\frac{C_{1}}{f_{1}} = \frac{6.0}{f_{1}}\]
- For **P2** (frequency doubled):
  \[T_{2}=\frac{C_{2}}{f_{2}} = \frac{7.9}{2 f_{1}} = \frac{7.9}{2}\cdot\frac{1}{f_{1}} = 3.95\,\frac{1}{f_{1}}\]

Thus, compared on the same base frequency \(f_{1}\):
\[
T_{2}=3.95\,\frac{1}{f_{1}} < T_{1}=6.0\,\frac{1}{f_{1}}
\]
so **P2 executes each instruction faster**.

## Speedup factor
The speedup of P2 over P1 is:
\[
\text{Speedup}=\frac{T_{1}}{T_{2}} = \frac{6.0/f_{1}}{3.95/f_{1}} = \frac{6.0}{3.95} = \frac{2\,C_{1}}{C_{2}}\approx 1.52
\]
Rounded to two decimal places, the speedup is **1.52×**.

## Percentage improvement
A speedup of 1.52 corresponds to a **~52 % reduction in execution time**:
\[
\frac{\text{Speedup} - 1}{1}\times 100\% \approx (1.52-1)\times100\% \approx 52\%.
\]

---
**Conclusion:** Processor **P2** is faster than P1. It completes the same program about **1.5 times faster** (≈ 52 % faster) because the higher clock frequency more than compensates for the increased CPI.
