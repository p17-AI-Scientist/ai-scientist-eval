# Answer to Question B (Performance Evaluation II)

**Given**
- Processor *P1* cycle counts per instruction type:
  - Load: 10 cycles
  - Store: 8 cycles
  - Arithmetic: 4 cycles
  - Branch: 4 cycles
- New processor *P2* doubles the clock frequency **but** the instruction latencies (in cycles) increase:
  - Load latency: 10 + 2 = **12 cycles**
  - Store latency: 8 + 2 = **10 cycles**
  - Arithmetic latency: 4 + 2 = **6 cycles**
  - Branch latency: 4 + 1 = **5 cycles**
- Application *A* instruction mix (fraction of total instructions):
  - Load: 0.20
  - Store: 0.20
  - Arithmetic: 0.50
  - Branch: 0.10

**CPI calculation for *P2***
The average CPI is the weighted sum of the cycles for each instruction type:

$$\text{CPI}_{P2}=\sum_i \text{fraction}_i \times \text{cycles}_i$$

Plugging in the numbers:

\begin{aligned}
\text{CPI}_{P2} &= 0.20 \times 12 \;\text{(load)}
                 + 0.20 \times 10 \;\text{(store)} \\
                 &\quad + 0.50 \times 6 \;\text{(arithmetic)}
                 + 0.10 \times 5 \;\text{(branch)} \\
                 &= 2.4 + 2.0 + 3.0 + 0.5 \\
                 &= **7.9** \text{ cycles per instruction}
\end{aligned}

**Result**
The CPI of application *A* when executed on processor *P2* is **7.9 cycles per instruction**.

*The increase in clock frequency does not affect CPI, which is expressed in cycles. Only the change in per‑instruction latencies influences the CPI value.*