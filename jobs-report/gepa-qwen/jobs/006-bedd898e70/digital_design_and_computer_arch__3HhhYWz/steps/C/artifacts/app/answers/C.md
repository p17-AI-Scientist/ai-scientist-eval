# Question C: Comparison of P1 and P2

## Given

From Questions A and B:

- CPI of P1: **6.0**
- CPI of P2: **7.9**
- P2's clock frequency is **2×** that of P1 → cycle time of P2 is **T/2**, where T is P1's cycle time.
- Both processors execute the **same total number of instructions** (same compiler, same program).

## Reasoning

The **execution time** for a program is:

$$\text{Execution Time} = \text{Total Instructions} \times \text{CPI} \times \text{Cycle Time}$$

Let $N$ be the total number of instructions (same for both processors).
Let $T$ be the cycle time of P1. Then P2's cycle time is $T/2$.

## Calculation

### Execution time of P1:

$$\text{ET}_{P1} = N \times 6.0 \times T = 6.0 \cdot N \cdot T$$

### Execution time of P2:

$$\text{ET}_{P2} = N \times 7.9 \times \frac{T}{2} = \frac{7.9}{2} \cdot N \cdot T = 3.95 \cdot N \cdot T$$

### Speedup of P2 over P1:

$$\text{Speedup} = \frac{\text{ET}_{P1}}{\text{ET}_{P2}} = \frac{6.0 \cdot N \cdot T}{3.95 \cdot N \cdot T} = \frac{6.0}{3.95} \approx 1.519$$

## Answer

**P2 is faster** than P1.

P2 is faster by a factor of **$\frac{6.0}{3.95} \approx 1.52\times$** (or equivalently, P2 takes about **65.8%** of P1's execution time).

### Intuition

Even though P2 has a higher CPI (7.9 vs. 6.0), its doubled clock frequency more than compensates. The effective cycles per instruction in terms of P1's time units is only $7.9 / 2 = 3.95$, which is well below P1's 6.0.
