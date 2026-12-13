# Answer to Question B (Performance in MIPS for ISA B)

**Given data**
- Clock frequency of the processor implementing ISA B: **600 MHz**
- Instructions per cycle (IPC) achieved by the best compiled code for the benchmark: **2 IPC**

**Definition**
- *MIPS* (Millions of Instructions per Second) is defined as:
  $$\text{MIPS}=\frac{\text{Instructions per second}}{10^{6}}$$
- The instruction execution rate is the product of the clock frequency and the IPC:
  $$\text{Instructions per second}=\text{IPC}\times\text{Clock frequency}\; .$$

**Calculation**
1. Convert the clock frequency to cycles per second:
   $$600\,\text{MHz}=600\times10^{6}\;\text{cycles/s}.$$ 
2. Multiply by the IPC to obtain the instruction throughput:
   $$\text{Instructions per second}=2\;\text{IPC}\times 600\times10^{6}\;\text{cycles/s}=1.2\times10^{9}\;\text{instructions/s}.$$ 
3. Convert to millions of instructions per second:
   $$\text{MIPS}=\frac{1.2\times10^{9}}{10^{6}}=1.2\times10^{3}=\mathbf{1200\;MIPS}.$$ 

**Result**
- The processor implementing ISA B achieves **1200 MIPS** on the benchmark.

---
*The derivation follows directly from the definitions of IPC, clock frequency, and MIPS, providing a clear and rigorous answer appropriate for a university exam.*