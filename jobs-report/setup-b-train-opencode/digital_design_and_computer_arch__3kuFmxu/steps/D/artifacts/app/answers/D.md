# Question D: Hardware Design Trade-off on Processor P1

## Baseline: Processor P1

Recall the instruction mix and latencies for $P1$:

| Instruction Class | Fraction ($f_i$) | Latency ($\text{CPI}_i$) |
|---|---|---|
| Load | $0.20$ | $10$ |
| Store | $0.20$ | $8$ |
| Arithmetic | $0.50$ | $4$ |
| Branch | $0.10$ | $4$ |

Baseline CPI: $\text{CPI} = 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 4 = 6.0$

Since we are evaluating two design options on the *same* processor $P1$ (clock frequency unchanged, instruction count unchanged), comparing execution time is equivalent to comparing CPI directly.

## Option 1: Faster Branch Execution Unit

The branch latency is reduced by a factor of 4:

$$\text{CPI}_{\text{branch}}^{\text{(faster branch)}} = \frac{4}{4} = 1$$

All other latencies remain unchanged.

$$\begin{aligned}
\text{CPI}^{\text{(faster branch)}} &= 0.20 \times 10 + 0.20 \times 8 + 0.50 \times 4 + 0.10 \times 1 \\
&= 2.0 + 1.6 + 2.0 + 0.1 \\
&= 5.7
\end{aligned}$$

Speedup over baseline:

$$\text{Speedup}_{\text{branch}} = \frac{6.0}{5.7} = \frac{60}{57} \approx 1.053$$

## Option 2: Faster Memory Device

Both load and store latencies are reduced by a factor of 2:

$$\text{CPI}_{\text{load}}^{\text{(faster memory)}} = \frac{10}{2} = 5, \qquad \text{CPI}_{\text{store}}^{\text{(faster memory)}} = \frac{8}{2} = 4$$

Branch and arithmetic latencies remain unchanged.

$$\begin{aligned}
\text{CPI}^{\text{(faster memory)}} &= 0.20 \times 5 + 0.20 \times 4 + 0.50 \times 4 + 0.10 \times 4 \\
&= 1.0 + 0.8 + 2.0 + 0.4 \\
&= 4.2
\end{aligned}$$

Speedup over baseline:

$$\text{Speedup}_{\text{memory}} = \frac{6.0}{4.2} = \frac{60}{42} = \frac{10}{7} \approx 1.429$$

## Comparison and Choice

| Design | New CPI | Speedup over Baseline |
|---|---|---|
| Faster branch | $5.7$ | $\approx 1.05\times$ |
| Faster memory | $4.2$ | $\approx 1.43\times$ |

**We choose the faster memory device.** It yields a significantly larger speedup (approximately $1.43\times$) compared to the faster branch unit (approximately $1.05\times$).

The intuition is straightforward: memory operations (loads and stores) account for 40% of the instructions and dominate the CPI. Their combined contribution to the baseline CPI is $0.20 \times 10 + 0.20 \times 8 = 3.6$, which is 60% of the total. Reducing these latencies by half saves $0.20 \times 5 + 0.20 \times 4 = 1.8$ cycles, whereas reducing the branch latency saves only $0.10 \times 3 = 0.3$ cycles.

$$\boxed{\text{Choose the faster memory device (CPI = 4.2, speedup } \approx 1.43\times\text{)}}$$
