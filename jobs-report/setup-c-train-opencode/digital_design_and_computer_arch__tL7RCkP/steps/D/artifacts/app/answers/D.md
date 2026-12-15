# Problem D: Choosing the Better Hardware Improvement

## Given

We can add **one** of two hardware improvements to processor $P1$:

- **Option 1 (Faster branch unit):** Branch instruction latency reduced by a factor of 4.
  - New branch latency: $4 / 4 = 1$ cycle
- **Option 2 (Faster memory device):** Memory operation latencies reduced by a factor of 2.
  - New load latency: $10 / 2 = 5$ cycles
  - New store latency: $8 / 2 = 4$ cycles

The instruction mix for application $A$ remains the same:

| Instruction Type | Fraction | Baseline Latency (cycles) |
|---|---|---|
| Load | 20% | 10 |
| Store | 20% | 8 |
| Arithmetic | 50% | 4 |
| Branch | 10% | 4 |

Baseline CPI of $P1$ is $6.0$.

## Analysis

### Option 1: Faster Branch Unit

Only the branch instruction latency changes ($4 \to 1$):

$$\text{CPI}_1 = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 1)$$
$$\text{CPI}_1 = 2.0 + 1.6 + 2.0 + 0.1 = 5.7$$

The improvement is:
$$\frac{6.0 - 5.7}{6.0} \times 100\% = 5.0\% \text{ CPI reduction}$$

### Option 2: Faster Memory Device

Both load and store latencies are halved ($10 \to 5$, $8 \to 4$):

$$\text{CPI}_2 = (0.20 \times 5) + (0.20 \times 4) + (0.50 \times 4) + (0.10 \times 4)$$
$$\text{CPI}_2 = 1.0 + 0.8 + 2.0 + 0.4 = 4.2$$

The improvement is:
$$\frac{6.0 - 4.2}{6.0} \times 100\% = 30.0\% \text{ CPI reduction}$$

### Comparison

$$\frac{\text{CPI}_1}{\text{CPI}_2} = \frac{5.7}{4.2} = \frac{57}{42} = \frac{19}{14} \approx 1.357\times$$

The faster memory device yields a CPI of $4.2$, while the faster branch unit yields a CPI of $5.7$. The faster memory device is $\frac{19}{14} \approx 1.36\times$ better than the faster branch unit.

## Answer

**Choose Option 2: the faster memory device.**

It produces a CPI of **4.2** compared to **5.7** for the faster branch unit — a 30% CPI reduction versus only 5%.

**Reason:** The faster memory device benefits **two** instruction types (loads at 20% and stores at 20%, totaling 40% of the instruction mix), whereas the faster branch unit only benefits branches at 10%. The combination of a larger fraction of instructions affected *and* the higher baseline latencies of memory operations makes the memory device improvement far more impactful.
