# Answer to Question B

**Given data**
- Instructions per cycle (IPC) for ISA $B$ processor: $2$ IPC
- Clock frequency of the ISA $B$ processor: $600\ \text{MHz}$ (i.e., $600\times10^{6}$ cycles per second)

**Performance formula**
MIPS is calculated by multiplying the IPC by the clock frequency expressed in megahertz:

$$\text{MIPS}=\text{IPC}\times\text{Clock (MHz)}$$

**Calculation**
\[
\text{MIPS}=2 \times 600 = 1\,200\ \text{MIPS}
\]

Thus the processor implementing ISA $B$ can execute **1 200 MIPS** (i.e., $1.2\times10^{9}$ instructions per second).

---
*Reasoning:* 1 MHz = $10^{6}$ cycles per second. An IPC of 2 means 2 instructions per cycle. Therefore, $2\times600\times10^{6}=1.2\times10^{9}$ instructions per second, which is $1,200$ MIPS.
