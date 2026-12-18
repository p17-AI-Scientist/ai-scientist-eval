# Answer C

**Which processor is faster?**

To decide which processor executes program **A** more quickly we must consider both the *CPI* (cycles per instruction) and the *clock frequency* of each processor.

### 1. Gather the required numbers
| Processor | CPI (from previous calculations) | Clock frequency relative to \(P1\) |
|-----------|----------------------------------|---------------------------------------|
| \(P_1\)  | \(\text{CPI}_{1}=6.0\)        | \(f_{1}\) (baseline)                 |
| \(P_2\)  | \(\text{CPI}_{2}=7.9\)        | \(f_{2}=2\,f_{1}\) (twice as fast) |

### 2. Compute the *time per instruction* (TPI)
The execution time for a single instruction is:
\[
\text{TPI}=\frac{\text{CPI}}{\text{clock frequency}}\;\text{seconds}.
\]
- For \(P_1\):
  \[\text{TPI}_1 = \frac{6.0}{f_{1}}.\]
- For \(P_2\):
  \[\text{TPI}_2 = \frac{7.9}{2\,f_{1}} = \frac{3.95}{f_{1}}.\]

### 3. Compare the two TPIs
\[
\text{TPI}_2 = \frac{3.95}{f_{1}} \;<\; \frac{6.0}{f_{1}} = \text{TPI}_1.
\]
Since a smaller time per instruction means the processor completes each instruction faster, **\(P_2\) is the faster processor**.

### 4. Quantify the speedup
The speedup of \(P_2\) over \(P_1\) is the ratio of their instruction times:
\[
\text{Speedup} = \frac{\text{TPI}_1}{\text{TPI}_2}
               = \frac{6.0/f_{1}}{3.95/f_{1}}
               = \frac{6.0}{3.95}
               \approx 1.52.
\]
Thus \(P_2\) executes program **A** about **1.5× faster** (roughly a 52 % improvement) than \(P_1\).

---
*All steps are shown explicitly, as required for a written exam.*