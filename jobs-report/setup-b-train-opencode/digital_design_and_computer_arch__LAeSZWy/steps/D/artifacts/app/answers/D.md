# Answer to Question D

## Goal
Select the hardware addition that yields the greatest overall performance improvement for processor **P1** when running application **A**.

## Baseline (original P1)
Instruction latencies:
- Load  : 10 cycles
- Store : 8 cycles
- Arithmetic: 4 cycles
- Branch  : 4 cycles

Instruction mix (fractions of total instructions):
- Load   = 0.20
- Store  = 0.20
- Arithmetic = 0.50
- Branch  = 0.10

### Baseline CPI
The average CPI is the weighted sum of cycles per instruction:
\[
\text{CPI}_{\text{P1}} =
0.20\times10 + 0.20\times8 + 0.50\times4 + 0.10\times4
= 2.0 + 1.6 + 2.0 + 0.4 = **6.0**
\]
(Thus each instruction takes, on average, 6 cycles on the original processor.)

## Option 1 – Faster branch execution unit
The branch latency is reduced **by a factor of 4**.
- New branch latency:  \(4 / 4 = 1\) cycle
- All other latencies stay unchanged.

### CPI with faster branch
\[
\text{CPI}_{\text{branch‑fast}} =
0.20\times10 + 0.20\times8 + 0.50\times4 + 0.10\times1
= 2.0 + 1.6 + 2.0 + 0.1 = **5.7**
\]
#### Speedup relative to baseline
\[
\text{Speedup}_{\text{branch}} = \frac{\text{CPI}_{\text{P1}}}{\text{CPI}_{\text{branch‑fast}}}
= \frac{6.0}{5.7} \approx 1.053
\]
≈ **5.3 %** faster.

## Option 2 – Faster memory device
The memory device halves the latency of **both** load and store operations (factor 2).
- New load latency:  \(10 / 2 = 5\) cycles
- New store latency: \(8 / 2 = 4\) cycles
- Branch and arithmetic latencies stay at 4 cycles.

### CPI with faster memory
\[
\text{CPI}_{\text{mem‑fast}} =
0.20\times5 + 0.20\times4 + 0.50\times4 + 0.10\times4
= 1.0 + 0.8 + 2.0 + 0.4 = **4.2**
\]
#### Speedup relative to baseline
\[
\text{Speedup}_{\text{memory}} = \frac{6.0}{4.2} \approx 1.429
\]
≈ **42.9 %** faster.

## Decision
Comparing the two options:
- Faster branch unit → CPI = 5.7, ≈ 5 % speedup.
- Faster memory device → CPI = 4.2, ≈ 43 % speedup.

**The memory‑device improvement yields a far larger reduction in average CPI and therefore gives the greater overall performance gain.**

### Choice
**Select the faster memory device** (option 2).