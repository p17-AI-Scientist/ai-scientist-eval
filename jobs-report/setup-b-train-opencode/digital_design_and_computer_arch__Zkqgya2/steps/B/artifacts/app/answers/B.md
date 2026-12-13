# Answer B

**Given data**
- Instruction‑per‑cycle (IPC) for ISA B = \(2\) instructions per clock cycle.
- Clock frequency of the processor = \(600\) MHz (i.e., \(600{,}000{,}000\) cycles per second).

**Definition of MIPS**

MIPS (Millions of Instructions per Second) is defined as:
\[
\text{MIPS} = \frac{\text{Instructions executed per second}}{10^{6}}
\]
The number of instructions executed per second is the product of the IPC and the clock frequency (in Hz):
\[
\text{Instructions per second} = \text{IPC} \times \text{Clock frequency (Hz)}
\]
Since the clock is given in megahertz, we can directly compute MIPS by multiplying IPC by the clock frequency in MHz:
\[
\text{MIPS} = \text{IPC} \times \text{Clock (MHz)}
\]

**Calculation**
\[
\text{MIPS}_{B} = 2 \times 600 = 1200 \text{ MIPS}
\]
Therefore, the processor implementing ISA B achieves **1 200 MIPS**.

*Rigorous reasoning*: The IPC indicates how many instructions finish each clock cycle. Multiplying this by the number of cycles per second (the clock rate) yields the total instruction count per second. Converting to millions of instructions per second (division by \(10^{6}\)) gives the MIPS metric. Because the clock rate is already expressed in megahertz, the conversion is implicit, and the MIPS value is the product of IPC and the MHz value.
