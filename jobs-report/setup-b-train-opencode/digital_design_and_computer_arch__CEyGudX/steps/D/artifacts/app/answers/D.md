# Answer to Question D (Performance Evaluation)

## Baseline (processor P1)
- Load latency   : 10 cycles
- Store latency  : 8 cycles
- Arithmetic latency : 4 cycles
- Branch latency : 4 cycles

Instruction mix for application A (same as before):
- Load      : 20 % (0.20)
- Store     : 20 % (0.20)
- Arithmetic: 50 % (0.50)
- Branch    : 10 % (0.10)

## Option 1 – Faster branch execution unit
The branch latency is reduced **by a factor of 4**:
\[\text{Branch latency}_{new}=\frac{4}{4}=1\text{ cycle}\]
All other latencies stay unchanged.

CPI calculation:
\[
\begin{aligned}
\text{CPI}_{\text{branch}} &= 0.20\times10 \;+
                               0.20\times8 \;+
                               0.50\times4 \;+
                               0.10\times1 \\
                            &= 2.0 + 1.6 + 2.0 + 0.1 \\
                            &= **5.7**\text{ cycles/instruction}
\end{aligned}
\]

## Option 2 – Faster memory device
The memory device reduces the latency of **all memory operations** (load and store) **by a factor of 2**:
- Load latency: \(10 \rightarrow 5\) cycles
- Store latency: \(8 \rightarrow 4\) cycles
Branch and arithmetic latencies remain at 4 cycles.

CPI calculation:
\[
\begin{aligned}
\text{CPI}_{\text{mem}} &= 0.20\times5 \;+
                           0.20\times4 \;+
                           0.50\times4 \;+
                           0.10\times4 \\
                        &= 1.0 + 0.8 + 2.0 + 0.4 \\
                        &= **4.2**\text{ cycles/instruction}
\end{aligned}
\]

## Comparison and decision
- CPI with faster branch unit: **5.7**
- CPI with faster memory device: **4.2**

Because the processor runs at the same clock frequency in both designs, the execution time per instruction is proportional to CPI. The lower CPI of **4.2** therefore yields a faster processor.

### Choice
**Select the faster memory device** (Option 2). It reduces the overall CPI from 6.0 (baseline) to 4.2, a **30 % improvement** in cycles per instruction, whereas the branch‑only improvement only reduces CPI to 5.7 (≈ 5 % improvement).

---
**Result:** The design that adds the faster memory device is the superior choice for minimizing execution time of application A.
