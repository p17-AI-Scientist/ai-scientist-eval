# Question B — CPI of Application A on Processor P2 (10 points)

## Solution

### Step 1: Determine P2 instruction latencies

Processor P2 has the same base design as P1, but the latencies of certain instruction types increase. Given the original P1 latencies from Part A:

| Instruction type | P1 latency | Increase | P2 latency |
|---|---:|:---:|---:|
| Load               | 10           | +2  | **12** |
| Store              | 8            | +2  | **10** |
| Arithmetic         | 4            | +2  | **6**  |
| Branch             | 4            | +1  | **5**  |

The clock frequency doubles on P2 (clock period halves), but this does **not** affect CPI directly. CPI measures cycles per instruction, not time per instruction. The doubling of clock frequency affects **execution time** (CPU time = IC × CPI / Clock Rate), but CPI itself depends only on the cycle counts and the instruction mix.

### Step 2: Confirm the instruction mix is unchanged

The problem states that the compiler used for P2 is the same as for P1, and it produces the **same number of instructions** for program A. Thus, the instruction mix remains:

| Instruction type | Fraction ($f_i$) |
|---|---:|
| Load               | 20% = 0.20 |
| Store              | 20% = 0.20 |
| Arithmetic         | 50% = 0.50 |
| Branch             | 10% = 0.10 |

### Step 3: Compute CPI for P2

CPI is the weighted average of the cycle counts of each instruction type:

$$
\begin{align*}
\text{CPI}_{P2} &= f_{\text{load}} \cdot \text{CPI}_{\text{load},\,P2}
               + f_{\text{store}} \cdot \text{CPI}_{\text{store},\,P2}
               + f_{\text{arith}} \cdot \text{CPI}_{\text{arith},\,P2}
               + f_{\text{branch}} \cdot \text{CPI}_{\text{branch},\,P2} \\[6pt]
&= 0.20 \times 12 \;+\; 0.20 \times 10 \;+\; 0.50 \times 6 \;+\; 0.10 \times 5 \\[6pt]
&= 2.40 \;+\; 2.00 \;+\; 3.00 \;+\; 0.50 \\[6pt]
&= 7.90
\end{align*}
$$

### Answer

$$
\boxed{\text{CPI} = 7.9}
$$
