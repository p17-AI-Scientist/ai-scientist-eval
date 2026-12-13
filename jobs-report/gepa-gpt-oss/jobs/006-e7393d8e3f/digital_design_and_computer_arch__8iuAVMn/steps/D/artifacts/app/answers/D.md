# Question D – Choosing a hardware improvement for P1

## 1. Baseline data (Processor P1)
| Instruction type | Latency (cycles) | Fraction in application A |
|------------------|------------------|---------------------------|
| Load             | 10               | 0.20
| Store            | 8                | 0.20
| Arithmetic       | 4                | 0.50
| Branch           | 4                | 0.10

The baseline CPI (from Question A) is:
$$\text{CPI}_{\text{P1}} = 0.20\times10 + 0.20\times8 + 0.50\times4 + 0.10\times4 = 6.0$$

## 2. Option A – Faster branch execution unit
The branch latency is reduced **by a factor of 4**:
$$C_{\text{branch}}' = \frac{4}{4}=1\text{ cycle}$$
All other instruction latencies stay the same.

New CPI:
\[
\begin{aligned}
\text{CPI}_{\text{branch‑fast}} &= 0.20\times10 \;\text{(load)}
+ 0.20\times8 \;\text{(store)}
+ 0.50\times4 \;\text{(arith)}
+ 0.10\times1 \;\text{(branch)} \\
&= 2.0 + 1.6 + 2.0 + 0.1 = **5.7**
\end{aligned}
\]

Speedup over the baseline:
$$\text{Speedup}_{\text{branch‑fast}} = \frac{6.0}{5.7} \approx 1.053$$
(~5 % faster).

## 3. Option B – Faster memory device
Both load and store latencies are reduced **by a factor of 2**:
- Load: $10/2 = 5$ cycles
- Store: $8/2 = 4$ cycles
Branch latency remains 4 cycles.

New CPI:
\[
\begin{aligned}
\text{CPI}_{\text{mem‑fast}} &= 0.20\times5 \;\text{(load)}
+ 0.20\times4 \;\text{(store)}
+ 0.50\times4 \;\text{(arith)}
+ 0.10\times4 \;\text{(branch)} \\
&= 1.0 + 0.8 + 2.0 + 0.4 = **4.2**
\end{aligned}
\]

Speedup over the baseline:
$$\text{Speedup}_{\text{mem‑fast}} = \frac{6.0}{4.2} \approx 1.428$$
(~43 % faster).

## 4. Decision
The memory‑centric improvement yields a **much larger reduction in CPI** (4.2 vs 5.7) and a **greater overall speedup** (≈1.43× vs ≈1.05×).  Therefore, the design that incorporates the **faster memory device** is the better choice for minimizing execution time of application A.

---
**Chosen design:** Add the faster memory device (latency reduction factor 2 for load and store).