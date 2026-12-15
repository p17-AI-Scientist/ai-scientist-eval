# Question D: Faster Branch Unit vs. Faster Memory Device

## Baseline (P1)

| Instruction Type | CPI | Fraction |
|:---:|:---:|:---:|
| Load | 10 | 0.20 |
| Store | 8 | 0.20 |
| Arithmetic | 4 | 0.50 |
| Branch | 4 | 0.10 |

Baseline CPI (from Question A): $CPI_{P1} = 6.0$.

## Option 1: Faster Branch Execution Unit

The branch latency is reduced **by a factor of 4**:

$$
CPI_{\text{branch}}^{(\text{fast branch})} = \frac{4}{4} = 1
$$

The CPI for this design:

$$
\begin{align*}
CPI_{\text{fast branch}} &= 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 1 \\[6pt]
&= 2.0 + 1.6 + 2.0 + 0.1 \\[6pt]
&= 5.7
\end{align*}
$$

## Option 2: Faster Memory Device

Memory operations (load and store) are reduced **by a factor of 2**:

$$
CPI_{\text{load}}^{(\text{fast memory})} = \frac{10}{2} = 5
$$
$$
CPI_{\text{store}}^{(\text{fast memory})} = \frac{8}{2} = 4
$$

The CPI for this design:

$$
\begin{align*}
CPI_{\text{fast memory}} &= 0.20 \times 5 + 0.20 \times 4 + 0.50 \times 4 + 0.10 \times 4 \\[6pt]
&= 1.0 + 0.8 + 2.0 + 0.4 \\[6pt]
&= 4.2
\end{align*}
$$

## Comparison

Since the instruction count is the same for both options and the clock frequency is unchanged, the processor with the **lower CPI is faster**. The speedup relative to the baseline is:

| Design | CPI | Speedup over Baseline ($6.0 / CPI$) |
|:---:|:---:|:---:|
| P1 (baseline) | 6.0 | 1.00× |
| Faster branch unit | 5.7 | 1.05× |
| **Faster memory device** | **4.2** | **1.43×** |

## Choice and Justification

**I choose the faster memory device**, which yields a CPI of **4.2** compared to **5.7** for the faster branch unit.

The reason is that memory operations (load + store) account for 40% of the instruction mix, and their latencies are the largest contributors to overall CPI (10 and 8 cycles respectively). Reducing these high-latency instructions — even at a lower fraction — yields a greater overall improvement than cutting the already-low branch latency (4 cycles, only 10% of instructions) by four times.

In general, optimizing the most frequently executed *and* most expensive instructions gives the best return, which is precisely what the Amdahl-like intuition tells us here.

## Answer

$$
\boxed{\text{Choose the faster memory device: CPI = 4.2 vs. 5.7 for the faster branch unit.}}
$$
