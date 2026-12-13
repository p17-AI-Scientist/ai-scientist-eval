# Question D — Design Choice: Faster Branch Unit vs. Faster Memory Device

## Given

Processor **P1** baseline characteristics:

| Instruction type | Latency (cycles) | Fraction |
|------------------|-----------------:|---------:|
| Load             | 10               | 20 %     |
| Store            | 8                | 20 %     |
| Arithmetic       | 4                | 50 %     |
| Branch           | 4                | 10 %     |

Baseline CPI of P1: **6.0**.

Two mutually exclusive hardware improvements:

1. **Faster branch unit**: reduces branch latency by a factor of 4 → branch goes from 4 to **1** cycle.
2. **Faster memory device**: reduces memory operation latency (load and store) by a factor of 2 → load goes from 10 to **5** cycles, store goes from 8 to **4** cycles.

## Evaluation of Each Option

### Option 1: Faster Branch Unit

Only branch latency changes (4 → 1 cycle):

$$\begin{aligned}
\text{CPI}_{\text{Option 1}} &= 0.20 \times 10 \;+\; 0.20 \times 8 \;+\; 0.50 \times 4 \;+\; 0.10 \times 1 \\
&= 2.0 \;+\; 1.6 \;+\; 2.0 \;+\; 0.1 \\
&= 5.7
\end{aligned}$$

CPI reduction: $6.0 - 5.7 = 0.3$

### Option 2: Faster Memory Device

Load and store latencies are halved:

$$\begin{aligned}
\text{CPI}_{\text{Option 2}} &= 0.20 \times 5 \;+\; 0.20 \times 4 \;+\; 0.50 \times 4 \;+\; 0.10 \times 4 \\
&= 1.0 \;+\; 0.8 \;+\; 2.0 \;+\; 0.4 \\
&= 4.2
\end{aligned}$$

CPI reduction: $6.0 - 4.2 = 1.8$

## Comparison

| Design | New CPI | CPI Reduction | Speedup |
|--------|---------:|--------------:|--------:|
| Baseline P1 | 6.00 | — | — |
| Faster branch | 5.70 | 0.30 | $6.0/5.7 \approx 1.053\times$ |
| Faster memory | 4.20 | 1.80 | $6.0/4.2 \approx 1.429\times$ |

## Decision

**Choose Option 2: the faster memory device.**

It reduces CPI by **1.8** (from 6.0 to 4.2), yielding a speedup of approximately **1.43×**, compared to only **0.3** CPI reduction (1.05× speedup) from the faster branch unit.

### Reasoning

The faster memory device has a far greater impact because **memory operations (load + store) account for 40 % of all instructions**, and their individual latencies (10 and 8 cycles) are the largest in the instruction set. Halving these high-latency, frequently-executed instructions yields a much larger overall benefit than improving the low-frequency, low-latency branch instruction.

$$\boxed{\text{Choose the faster memory device}}$$
