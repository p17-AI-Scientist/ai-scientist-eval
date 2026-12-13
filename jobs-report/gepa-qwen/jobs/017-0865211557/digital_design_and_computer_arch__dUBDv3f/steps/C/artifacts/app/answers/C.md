# Question C — Which Processor is Faster: P1 or P2?

## Given

From previous answers:

| Property | P1 | P2 |
|----------|-----|-----|
| CPI | 6.0 | 7.9 |
| Clock frequency | $f$ | $2f$ |
| Clock cycle time | $T$ | $T/2$ |
| Instruction count | $I$ | $I$ (same compiler) |

## Performance Equation

The execution time for a program is given by:

$$\text{Execution Time} = \text{Instruction Count} \times \text{CPI} \times \text{Clock Cycle Time}$$

Let $I$ be the instruction count (same for both processors), $T$ be P1's clock cycle time, and $f = 1/T$ be P1's clock frequency.

### Execution time of P1

$$\text{Time}_{P1} = I \times 6.0 \times T = 6.0 \cdot I \cdot T$$

### Execution time of P2

$$\text{Time}_{P2} = I \times 7.9 \times \frac{T}{2} = \frac{7.9}{2} \cdot I \cdot T = 3.95 \cdot I \cdot T$$

## Comparison

$$\frac{\text{Time}_{P1}}{\text{Time}_{P2}} = \frac{6.0 \cdot I \cdot T}{3.95 \cdot I \cdot T} = \frac{6.0}{3.95} \approx 1.519$$

Since $\text{Time}_{P2} = 3.95 \cdot I \cdot T < 6.0 \cdot I \cdot T = \text{Time}_{P1}$, **processor P2 is faster**.

## Answer

**P2 is faster than P1 by a factor of** $\displaystyle\frac{6.0}{3.95} \approx \boxed{1.52\times}$.

Equivalently, P2 runs the application in about **65.8%** of the time that P1 requires.
