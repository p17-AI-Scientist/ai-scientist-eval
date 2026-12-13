# Question D: Design Choice — Faster Branch Unit vs. Faster Memory

## Baseline P1 Parameters

| Instruction Type | Cycles | Fraction |
|---|---|---|
| Load               | 10 | 0.20 |
| Store              | 8  | 0.20 |
| Arithmetic         | 4  | 0.50 |
| Branch             | 4  | 0.10 |

Baseline CPI = **6.0**

## Option 1: Faster Branch Execution Unit

The branch latency is reduced by a factor of 4:

$$c_{\text{branch, new}} = \frac{4}{4} = 1 \text{ cycle}$$

All other instruction latencies remain unchanged.

$$\begin{aligned}
\text{CPI}_{\text{branch}} &= (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 1) \\
&= 2.0 + 1.6 + 2.0 + 0.1 \\
&= \mathbf{5.7}
\end{aligned}$$

CPI reduction: $6.0 - 5.7 = 0.3$

## Option 2: Faster Memory Device

Memory operations (load and store) are reduced by a factor of 2:

$$c_{\text{load, new}} = \frac{10}{2} = 5 \text{ cycles}$$
$$c_{\text{store, new}} = \frac{8}{2} = 4 \text{ cycles}$$

Arithmetic and branch latencies remain unchanged.

$$\begin{aligned}
\text{CPI}_{\text{memory}} &= (0.20 \times 5) + (0.20 \times 4) + (0.50 \times 4) + (0.10 \times 4) \\
&= 1.0 + 0.8 + 2.0 + 0.4 \\
&= \mathbf{4.2}
\end{aligned}$$

CPI reduction: $6.0 - 4.2 = 1.8$

## Comparison

| Design Option | CPI | CPI Reduction |
|---|---|---|
| None (baseline) | 6.0 | — |
| Faster branch unit | 5.7 | 0.3 |
| Faster memory device | 4.2 | 1.8 |

## Answer

**Choose the faster memory device.**

It achieves a CPI of **4.2**, which is significantly lower than the faster branch unit's CPI of 5.7. The faster memory yields a CPI reduction of 1.8 versus only 0.3 from the faster branch unit.

### Why?

The memory improvement benefits more heavily-weighted instruction types. Load and store together account for 40% of the instruction mix, and they have high baseline latencies (10 and 8 cycles), so halving them saves substantial cycles. Branch instructions, despite being sped up by a factor of 4, only account for 10% of the mix and contribute only 0.4 cycles to the baseline CPI.
