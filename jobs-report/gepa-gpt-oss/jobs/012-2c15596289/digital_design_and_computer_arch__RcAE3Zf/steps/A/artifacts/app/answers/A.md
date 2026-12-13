# Answer to Question A (Performance Evaluation II)

**Given data**
- Processor *P1* cycle counts per instruction type:
  - Load: **10 cycles**
  - Store: **8 cycles**
  - Arithmetic: **4 cycles**
  - Branch: **4 cycles**
- Application *A* instruction mix (fraction of total instructions):
  - Load: **0.20**
  - Store: **0.20**
  - Arithmetic: **0.50**
  - Branch: **0.10**

**CPI calculation**
The average CPI is the weighted sum of the cycles for each instruction type:

$$
\text{CPI} = \sum_{i} \text{fraction}_i \times \text{cycles}_i
$$

Plugging in the numbers:

\begin{align*}
\text{CPI} &= 0.20 \times 10 \;\text{(load)} 
            + 0.20 \times 8 \;\text{(store)} \\
           &\quad + 0.50 \times 4 \;\text{(arithmetic)} 
            + 0.10 \times 4 \;\text{(branch)} \\
           &= 2.0 + 1.6 + 2.0 + 0.4 \\
           &= **6.0** \text{ cycles per instruction}
\end{align*}

**Result**
The CPI of application *A* when executed on processor *P1* is **6.0**.

*All steps are shown and each term corresponds directly to the provided instruction mix and cycle counts.*