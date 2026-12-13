# Question D: Faster Branch Unit vs. Faster Memory Device for P1

## Given

Baseline processor $P1$ (from Question A):

| Instruction type | Cycles per Instruction | Fraction |
|---|---|---|
| Load (memory) | 10 | 20% (0.20) |
| Store (memory) | 8 | 20% (0.20) |
| Arithmetic | 4 | 50% (0.50) |
| Branch | 4 | 10% (0.10) |

Baseline CPI: **6.0**

Two design options:

1. **Faster branch unit:** reduces branch instruction latency by a factor of **4**.
2. **Faster memory device:** reduces memory operation (load/store) latencies by a factor of **2**.

## Solution

We evaluate each option by computing the new CPI for application $A$ under the same instruction mix.

### Option 1: Faster Branch Unit

New branch latency: $4 / 4 = \mathbf{1}$ cycle.

$$
\begin{align}
\text{CPI}_{\text{branch}} &= (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 1) \\
&= 2.0 + 1.6 + 2.0 + 0.1 \\
&= \mathbf{5.7}
\end{align}
$$

Speedup over baseline: $\displaystyle\frac{6.0}{5.7} \approx \mathbf{1.053\times}$ (about 5.3% faster).

### Option 2: Faster Memory Device

New memory latencies: load = $10 / 2 = \mathbf{5}$ cycles, store = $8 / 2 = \mathbf{4}$ cycles.

$$
\begin{align}
\text{CPI}_{\text{memory}} &= (0.20 \times 5) + (0.20 \times 4) + (0.50 \times 4) + (0.10 \times 4) \\
&= 1.0 + 0.8 + 2.0 + 0.4 \\
&= \mathbf{4.2}
\end{align}
$$

Speedup over baseline: $\displaystyle\frac{6.0}{4.2} \approx \mathbf{1.429\times}$ (about 42.9% faster).

### Comparison

| Option | New CPI | Speedup over P1 |
|---|---|---|
| Baseline P1 | 6.0 | 1.000× |
| Faster branch unit | 5.7 | 1.053× |
| **Faster memory device** | **4.2** | **1.429×** |

## Answer

**Choose the faster memory device.** It yields a CPI of **4.2** versus **5.7** for the faster branch unit, making the processor approximately **1.43× faster** (42.9% improvement) compared to only **1.05× faster** (5.3% improvement) for the faster branch unit.

The reason is that load and store instructions together account for **40%** of all instructions and have significantly higher latencies (10 and 8 cycles, respectively) than branches (4 cycles, 10% of instructions). The faster memory device therefore provides a much larger overall reduction.
