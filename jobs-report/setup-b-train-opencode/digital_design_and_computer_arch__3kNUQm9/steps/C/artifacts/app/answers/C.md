# Answer C: Which Processor Is Faster?

## Relevant quantities
| Processor | CPI (from previous parts) | Clock frequency | Clock period |
|-----------|---------------------------|----------------|--------------|
| **P1**    | 6.0 cycles/instruction    | f               | T = 1/f      |
| **P2**    | 7.9 cycles/instruction    | 2f (twice P1)   | T/2          |

The execution time for a program (or a single instruction) is:
\[
\text{Time} = \text{CPI}\times\text{Clock\ period}
\]
Thus, for one instruction of application **A**:

- **P1**: \(t_{P1}=6.0\times T\)
- **P2**: \(t_{P2}=7.9\times \frac{T}{2}=3.95\,T\)

## Comparison
Since the same instruction mix is used, the relative speed of the two processors is the ratio of the above times:
\[
\frac{t_{P1}}{t_{P2}} = \frac{6.0\,T}{3.95\,T}=\frac{6.0}{3.95}\approx 1.52
\]
A ratio greater than 1 means that **P2 executes the same program faster**.

### How much faster?
- **Speed‑up factor**: \(\approx 1.52\)× (i.e., P2 is about **52 % faster** than P1).
- **Execution‑time reduction**: \(1-\frac{1}{1.52}\approx 0.34\) → **34 % less time** needed compared with P1.

## Final answer
Processor **P2** is the faster design. Its doubled clock frequency more than compensates for the higher CPI, yielding an overall speed‑up of roughly **1.5× (≈52 % faster)** relative to processor **P1** when running application A.
