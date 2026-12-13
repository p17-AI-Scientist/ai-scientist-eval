# Answer to Question D – Choosing the Extra Hardware

## 1. What we know
| Parameter | Value (P1) |
|-----------|------------|
| Load latency (cycles) | 10 |
| Store latency (cycles) | 8 |
| Arithmetic latency (cycles) | 4 |
| Branch latency (cycles) | 4 |
| Instruction mix for application **A** | 20 % load, 20 % store, 50 % arithmetic, 10 % branch |
| Clock frequency | unchanged (the extra area does **not** affect the clock rate) |

The baseline CPI for **P1** (already computed in Question A) is:

$$\text{CPI}_{P1}=6.0$$

Our goal is to decide whether to:
1. **Add a faster branch execution unit** (branch latency reduced by a factor of 4), or
2. **Add a faster memory device** (latency of *both* load and store reduced by a factor of 2).

We will compute the CPI for each alternative, keeping all other instruction latencies unchanged, and then compare the resulting execution times.

## 2. Option 1 – Faster Branch Execution Unit
The branch latency becomes

$$\text{Branch}_{\text{new}} = \frac{4\text{ cycles}}{4}=1\text{ cycle}.$$
All other latencies stay the same.

CPI contribution of each instruction class:

- Load: \(0.20 \times 10 = 2.0\)
- Store: \(0.20 \times 8 = 1.6\)
- Arithmetic: \(0.50 \times 4 = 2.0\)
- Branch: \(0.10 \times 1 = 0.1\)

Summing them gives

$$\text{CPI}_{\text{branch‑fast}} = 2.0 + 1.6 + 2.0 + 0.1 = 5.7.$$

### Speed‑up over baseline P1

$$\text{Speed‑up}_{\text{branch}} = \frac{\text{CPI}_{P1}}{\text{CPI}_{\text{branch‑fast}}}=\frac{6.0}{5.7}\approx 1.053.$$

So this design makes the processor only about **5 % faster** for program A.

## 3. Option 2 – Faster Memory Device
Both load and store latencies are halved:

- Load: \(10/2 = 5\) cycles
- Store: \(8/2 = 4\) cycles

Branch and arithmetic latencies remain at 4 cycles each.

CPI contributions:

- Load: \(0.20 \times 5 = 1.0\)
- Store: \(0.20 \times 4 = 0.8\)
- Arithmetic: \(0.50 \times 4 = 2.0\)
- Branch: \(0.10 \times 4 = 0.4\)

Summing them gives

$$\text{CPI}_{\text{mem‑fast}} = 1.0 + 0.8 + 2.0 + 0.4 = 4.2.$$

### Speed‑up over baseline P1

$$\text{Speed‑up}_{\text{memory}} = \frac{\text{CPI}_{P1}}{\text{CPI}_{\text{mem‑fast}}}=\frac{6.0}{4.2}\approx 1.429.$$

Thus this design yields roughly a **43 % reduction in execution time** for program A.

## 4. Decision
Comparing the two alternatives:
- Faster‑branch design: CPI = 5.7 (≈5 % speed‑up).
- Faster‑memory design: CPI = 4.2 (≈43 % speed‑up).

The memory‑centric improvement gives a substantially lower CPI and a far larger speed‑up. Therefore, **the design that adds the faster memory device is the better choice** for maximizing performance on the given application.

---
*All calculations are simple weighted averages; no rounding errors affect the conclusion.*