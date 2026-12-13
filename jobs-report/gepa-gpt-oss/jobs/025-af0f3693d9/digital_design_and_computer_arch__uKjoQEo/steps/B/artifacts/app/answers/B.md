# Question B – Performance Evaluation

**Given data**
- Instruction‑level parallelism (IPC) for ISA B: \(2\) instructions per cycle
- Clock frequency of the processor implementing ISA B: \(600\) MHz \(= 600\times10^{6}\) cycles per second

**MIPS definition**
\[
\text{MIPS} = \frac{\text{instructions executed per second}}{10^{6}}
\]
The instruction throughput is:
\[
\text{Instructions per second} = \text{IPC} \times \text{Clock frequency}
\]
Substituting the values:
\[
\begin{aligned}
\text{Instructions per second} &= 2 \times 600\,\text{MHz} \\
&= 2 \times 600\times10^{6} \\
&= 1.2\times10^{9}\ \text{instructions/s}
\end{aligned}
\]
Converting to millions of instructions per second (MIPS):
\[
\text{MIPS} = \frac{1.2\times10^{9}}{10^{6}} = 1.2\times10^{3} = \mathbf{1200\ MIPS}
\]

**Answer**: The processor implementing ISA B achieves **1200 MIPS**.
