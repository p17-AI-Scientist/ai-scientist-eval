# Answer C

**Which processor is faster, $P_{1}$ or $P_{2}$? By how much?**

### Metrics to compare
For a given program the total execution time is:

$$T = \text{#Instr}\times \text{CPI}\times T_{\text{clk}}$$

where:
- ``#Instr`` – total number of instructions (identical for $P_{1}$ and $P_{2}$ because the same compiler is used),
- ``CPI`` – cycles per instruction for the processor,
- ``T_{\text{clk}}`` – clock period (inverse of clock frequency).

Since ``#Instr`` is the same for both processors, the relative speed depends only on the product ``CPI \times T_{\text{clk}}``.

### Known values
From the previous questions we have:
- $\text{CPI}_{P1} = 6.0$ cycles/instruction
- $\text{CPI}_{P2} = 7.9$ cycles/instruction

The clock frequency of $P_{2}$ is **twice** that of $P_{1}$, therefore its clock period is **half**:

$$T_{\text{clk},P2} = \frac{1}{2}\,T_{\text{clk},P1}$$

### Compute the relative execution times

$$\frac{T_{P2}}{T_{P1}} = \frac{\text{CPI}_{P2}\, T_{\text{clk},P2}}{\text{CPI}_{P1}\, T_{\text{clk},P1}}
= \frac{\text{CPI}_{P2}}{\text{CPI}_{P1}} \times \frac{T_{\text{clk},P2}}{T_{\text{clk},P1}}
= \frac{7.9}{6.0}\times\frac{1}{2}
= 1.3167\times 0.5
= 0.6583$$

Thus the execution time of $P_{2}$ is **≈ 0.66 ×** the execution time of $P_{1}$.

### Speed‑up (how much faster $P_{2}$ is)

$$\text{Speed‑up} = \frac{T_{P1}}{T_{P2}} = \frac{1}{0.6583} \approx 1.52$$

So $P_{2}$ runs about **1.5 × faster** (≈ 52 % faster) than $P_{1}$ for the same program.

### Conclusion
- **Processor $P_{2}$ is faster.**
- It reduces the execution time to roughly **66 %** of that of $P_{1}$, yielding a **≈ 1.5× speed‑up** (about **52 % faster**).

---
*All reasoning and calculations are shown step‑by‑step as required for a written exam.*