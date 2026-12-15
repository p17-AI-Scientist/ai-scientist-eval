# Answer to Question C

## Which processor is faster?
Processor **P2** is faster than **P1** for executing application A.

## Reasoning
The execution time of a program can be expressed as:

\[\text{Execution\ Time}=\text{Instruction\ Count}\times\text{CPI}\times\text{Clock\ Period}\]

Both processors execute the same number of instructions for application A (the compiler does not change the instruction count).  Therefore, the relative speed depends only on the product **CPI × Clock Period**.

* **P1**
  * CPI₁ = 5.0 (from Question A)
  * Clock period = 1 / f₁ (let the base clock frequency be *f₁*)

* **P2**
  * CPI₂ = 7.9 (from Question B)
  * Clock frequency is doubled: f₂ = 2 f₁ ⇒ Clock period = 1 / f₂ = ½ · (1 / f₁)

Thus the execution‑time ratio (speedup of P2 over P1) is:

\[
\frac{T_{\text{P1}}}{T_{\text{P2}}}
= \frac{\text{CPI}_1 \times \text{Period}_1}{\text{CPI}_2 \times \text{Period}_2}
= \frac{\text{CPI}_1}{\text{CPI}_2}\times \frac{\text{Period}_1}{\tfrac{1}{2}\text{Period}_1}
= \frac{\text{CPI}_1 \times 2}{\text{CPI}_2}
\]

Plugging the numbers:

\[
\frac{T_{\text{P1}}}{T_{\text{P2}}}=\frac{5.0\times 2}{7.9}=\frac{10.0}{7.9}\approx 1.27
\]

## Result
* **P2** executes the program about **1.27 × faster** than P1 (approximately a **27 % speed‑up**).
* Conversely, P1 would take about **1.27 × longer** than P2 for the same workload.

The calculation assumes identical instruction counts and that CPI values are measured in cycles, independent of clock frequency.
