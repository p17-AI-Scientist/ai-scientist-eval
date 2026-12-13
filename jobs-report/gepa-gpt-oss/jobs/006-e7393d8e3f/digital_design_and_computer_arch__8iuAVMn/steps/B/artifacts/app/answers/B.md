# Question B – CPI Calculation for Processor P2

## 1. Processor P2 characteristics
The new processor **P2** runs at **twice the clock frequency** of P1.  Clock‑frequency scaling does **not** change the *cycle count* of an instruction, it only changes the duration of each cycle.  The problem states that the *latencies* (i.e., the number of cycles required) for each instruction class increase as follows:

| Instruction type | P1 latency (cycles) | Increase (cycles) | P2 latency (cycles) |
|------------------|---------------------|-------------------|----------------------|
| Load             | 10                  | +2                | **12** |
| Store            | 8                   | +2                | **10** |
| Arithmetic       | 4                   | +2                | **6**  |
| Branch           | 4                   | +1                | **5**  |

The instruction mix for application **A** remains unchanged (the same compiler is used):

- Load: 20 % (0.20)
- Store: 20 % (0.20)
- Arithmetic: 50 % (0.50)
- Branch: 10 % (0.10)

## 2. CPI formula
CPI is the weighted average of the cycle counts of each instruction class:

$$\text{CPI}=\sum_i f_i\times C_i$$

where \(f_i\) is the fraction of instructions of type *i* and \(C_i\) is the cycle count for that type on the target processor.

## 3. Substituting P2 values
\[
\begin{aligned}
\text{CPI}_{P2} &= 0.20 \times 12 \;\text{(load)} \\
                &\quad + 0.20 \times 10 \;\text{(store)} \\
                &\quad + 0.50 \times 6  \;\text{(arithmetic)} \\
                &\quad + 0.10 \times 5  \;\text{(branch)} \\
                &= 2.4 + 2.0 + 3.0 + 0.5 \\
                &= **7.9**
\end{aligned}
\]

## 4. Result
The **CPI of application A on processor P2 is 7.9 cycles per instruction**.

> *Note*: Although P2 runs at twice the clock frequency, CPI is expressed in **cycles**, not time.  The higher cycle counts for each instruction dominate the CPI calculation; the frequency increase would affect overall execution time (seconds) but not the CPI value itself.
