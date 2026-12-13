# Answer D: Choosing the Better Add‑On Design

## Baseline (processor P1)
- Clock frequency = *f*  → clock period \(T = 1/f\).
- Instruction‑type latencies (cycles):
  - Load: 10 c
  - Store: 8 c
  - Arithmetic: 4 c
  - Branch: 4 c
- Instruction mix of application A:
  - Load 20 % (0.20)
  - Store 20 % (0.20)
  - Arithmetic 50 % (0.50)
  - Branch 10 % (0.10)
- Baseline CPI (computed in part A):
  \[\text{CPI}_{P1}=6.0\]
  Execution time per instruction: \(t_{P1}=6.0\,T\).

## Design 1 – Faster Branch Unit
The branch execution unit latency is reduced **by a factor of 4**.

- New branch latency: \(4/4 = 1\) cycle.
- All other latencies unchanged.

CPI calculation:
\[
\begin{aligned}
\text{CPI}_{\text{branch‑fast}} &= 0.20\times10 + 0.20\times8 + 0.50\times4 + 0.10\times1 \\
&= 2.0 + 1.6 + 2.0 + 0.1 \\
&= **5.7**\text{ cycles}.
\end{aligned}
\]
Execution time per instruction:
\[t_{\text{branch‑fast}} = 5.7\,T\]

## Design 2 – Faster Memory Device
The memory device cuts the latency of **all memory operations** (load and store) **by a factor of 2**.

- New load latency: \(10/2 = 5\) cycles.
- New store latency: \(8/2 = 4\) cycles.
- Branch latency unchanged at 4 cycles.

CPI calculation:
\[
\begin{aligned}
\text{CPI}_{\text{mem‑fast}} &= 0.20\times5 + 0.20\times4 + 0.50\times4 + 0.10\times4 \\
&= 1.0 + 0.8 + 2.0 + 0.4 \\
&= **4.2**\text{ cycles}.
\end{aligned}
\]
Execution time per instruction:
\[t_{\text{mem‑fast}} = 4.2\,T\]

## Comparison
| Design                | CPI | Execution time per instruction (relative to \(T\)) |
|-----------------------|-----|------------------------------------------------------|
| Baseline P1           | 6.0 | 6.0 T                                                |
| Faster branch unit    | 5.7 | 5.7 T                                                |
| Faster memory device  | 4.2 | 4.2 T                                                |

The memory‑accelerated design reduces the CPI by **1.8 cycles** (30 % lower) compared with the branch‑accelerated design, which only saves **0.3 cycles** (5 %). Consequently, the overall execution time is shorter with the faster memory device.

## Decision
**Choose the faster memory device.** It yields a lower CPI (4.2 vs 5.7) and therefore a greater speed‑up for application A. The improvement in the dominant memory operations outweighs the modest benefit of speeding up the relatively infrequent branch instructions.

---
**Final answer:** The memory‑device option is the better design because it reduces the CPI to 4.2, giving a ≈ 30 % reduction in execution time compared with the branch‑unit option.
