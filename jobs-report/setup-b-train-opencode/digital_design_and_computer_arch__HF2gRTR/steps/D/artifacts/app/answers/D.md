# Solution to Question D

## Problem Statement

We evaluate two possible hardware enhancements for processor **P1**. Only **one** can be implemented. The original P1 parameters are:

| Instruction type | CPI | Fraction |
|:---|:---|:---|
| Load    | 10 | 20% (0.20) |
| Store   |  8 | 20% (0.20) |
| Arithmetic | 4 | 50% (0.50) |
| Branch  | 4 | 10% (0.10) |

Original average CPI of P1 = **6.0**.

### Option 1: Faster Branch Execution Unit
Branch CPI reduced by a factor of 4: $4 / 4 = 1$.

### Option 2: Faster Memory Device
Memory operation CPI reduced by a factor of 2:
- Load: $10 / 2 = 5$
- Store: $8 / 2 = 4$

## Analysis of Option 1: Faster Branch Unit

New CPI for each instruction type:

| Instruction type | New CPI | Weighted Contribution |
|:---|:---|:---|
| Load    | 10 | $0.20 \times 10 = 2.0$ |
| Store   |  8 | $0.20 \times 8 = 1.6$ |
| Arithmetic | 4 | $0.50 \times 4 = 2.0$ |
| Branch  | 1 | $0.10 \times 1 = 0.1$ |

$$\text{CPI}_{\text{Option 1}} = 2.0 + 1.6 + 2.0 + 0.1 = \boxed{5.7}$$

Speedup over original P1:
$$\text{Speedup}_1 = \frac{6.0}{5.7} = \frac{60}{57} = \frac{20}{19} \approx \boxed{1.053\times}$$

---

## Analysis of Option 2: Faster Memory Device

New CPI for each instruction type:

| Instruction type | New CPI | Weighted Contribution |
|:---|:---|:---|
| Load    | 5 | $0.20 \times 5 = 1.0$ |
| Store   | 4 | $0.20 \times 4 = 0.8$ |
| Arithmetic | 4 | $0.50 \times 4 = 2.0$ |
| Branch  | 4 | $0.10 \times 4 = 0.4$ |

$$\text{CPI}_{\text{Option 2}} = 1.0 + 0.8 + 2.0 + 0.4 = \boxed{4.2}$$

Speedup over original P1:
$$\text{Speedup}_2 = \frac{6.0}{4.2} = \frac{60}{42} = \frac{10}{7} \approx \boxed{1.429\times}$$

---

## Comparison Using Amdahl's Law (Alternative View)

We can also reason via Amdahl's Law. Let $S$ be the fraction of total execution time attributable to the part being enhanced, and $R$ be the enhancement ratio.

**Option 1 (branch unit):**
- Fraction of execution time on branch instructions: $0.10 \times 4 / 6.0 = 0.40 / 6.0 = 1/15$
- Enhancement ratio: 4× faster
- Speedup = $1 / (1 - 1/15 + (1/15)/4) = 1 / (14/15 + 1/60) = 1 / (57/60) = 60/57 = 20/19 \approx 1.053\times$

**Option 2 (memory device):**
- Fraction of execution time on memory instructions: $(0.20 \times 10 + 0.20 \times 8) / 6.0 = (2.0 + 1.6) / 6.0 = 3.6 / 6.0 = 3/5$
- Enhancement ratio: 2× faster
- Speedup = $1 / (1 - 3/5 + (3/5)/2) = 1 / (2/5 + 3/10) = 1 / (7/10) = 10/7 \approx 1.429\times$

Both methods agree.

## Decision

| | Option 1 (Branch Unit) | Option 2 (Memory Device) |
|:---|:---|:---|
| New CPI | 5.7 | **4.2** |
| Speedup vs. P1 | 1.053× | **1.429×** |

**Option 2 (faster memory device) is the superior choice**, providing a **42.9% speedup** compared to only **5.3%** from the faster branch unit.

## Intuition

Although both options offer the same or similar *multiplicative* reduction for the affected instructions, the **faster memory device** affects a much larger portion of the total execution time (70% of cycles come from memory operations, vs. only ~7% from branches). This makes the memory enhancement dramatically more impactful — a classic illustration of **Amdahl's Law**.

## Answer

**Choose the faster memory device (Option 2).** It reduces the average CPI from 6.0 to **4.2**, yielding a speedup of $\displaystyle \frac{10}{7} \approx \boxed{1.43\times}$, versus only $\displaystyle \frac{20}{19} \approx 1.05\times$ for the branch unit.
