# Question B — CPI of Application A on Processor P2

## Given

Processor **P2** is derived from **P1** with two modifications:

1. **Clock frequency doubled** (does not affect CPI; it affects execution time only).
2. **Increased instruction latencies**:

| Instruction type | P1 latency | Increase | P2 latency |
|------------------|-----------|----------|------------|
| Load             | 10        | +2       | 12         |
| Store            | 8         | +2       | 10         |
| Arithmetic       | 4         | +2       | 6          |
| Branch           | 4         | +1       | 5          |

Instruction mix of application **A** (unchanged, compiler is the same):

| Instruction type | Fraction of total instructions |
|------------------|-------------------------------|
| Load             | 20 % (= 0.20)                 |
| Store            | 20 % (= 0.20)                 |
| Arithmetic       | 50 % (= 0.50)                 |
| Branch           | 10 % (= 0.10)                 |

## Key observation

Doubling the clock frequency **does not change CPI**. CPI is defined as total clock cycles divided by total instructions — it depends only on the instruction mix and per-instruction cycle counts, not on how fast each clock tick is. The faster clock reduces *execution time*, but not the *number of cycles per instruction*.

## Calculation

$$\begin{aligned}
\text{CPI} &= f_{\text{load}} \times c_{\text{load}} \\
&\quad + f_{\text{store}} \times c_{\text{store}} \\
&\quad + f_{\text{arithmetic}} \times c_{\text{arithmetic}} \\
&\quad + f_{\text{branch}} \times c_{\text{branch}} \\[6pt]
&= 0.20 \times 12 \;+\; 0.20 \times 10 \;+\; 0.50 \times 6 \;+\; 0.10 \times 5 \\[6pt]
&= 2.4 \;+\; 2.0 \;+\; 3.0 \;+\; 0.5 \\[6pt]
&= 7.9
\end{aligned}$$

## Answer

$$\boxed{\text{CPI} = 7.9}$$
