# Answer B

The MIPS (Millions of Instructions per Second) metric is derived from two fundamental processor characteristics:

1. **IPC (Instructions Per Cycle)** – the average number of instructions that retire in a single clock cycle.
2. **Clock frequency** – the number of clock cycles that occur each second.

The relationship is  

\[
\text{MIPS}= \frac{\text{IPC}\times \text{Clock frequency (Hz)}}{10^{6}} .
\]

---

### Given data for ISA \(B\)

* IPC = **2** instructions per cycle  
* Clock frequency = **600 MHz**  

First convert the clock frequency to hertz:

\[
600\;\text{MHz}=600\times10^{6}\;\text{cycles/s}.
\]

---

### Compute the instruction throughput

\[
\begin{aligned}
\text{Instructions per second}
&= \text{IPC}\times\text{Clock frequency} \\
&= 2 \times 600\times10^{6} \\
&= 1.20\times10^{9}\;\text{instructions/s}.
\end{aligned}
\]

---

### Convert to MIPS

\[
\text{MIPS}= \frac{1.20\times10^{9}}{10^{6}} = 1.20\times10^{3}= \mathbf{1200\;MIPS}.
\]

---

## Result

The processor implementing ISA \(B\) achieves **1200 MIPS**.
