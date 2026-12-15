The CPI of application $A$ when executing on processor $P1$ is calculated as follows:

We are given the following cycles for each instruction type on processor $P1$:
- Load instructions: 10 cycles
- Store instructions: 8 cycles
- Arithmetic instructions: 4 cycles
- Branch instructions: 4 cycles

We are also given the instruction distribution for application $A$:
- Load instructions: 20%
- Store instructions: 20%
- Arithmetic instructions: 50%
- Branch instructions: 10%

The CPI is calculated using the formula for the weighted average of cycles per instruction:

$$CPI = (Cycles_{load} \times Percentage_{load}) + (Cycles_{store} \times Percentage_{store}) + (Cycles_{arithmetic} \times Percentage_{arithmetic}) + (Cycles_{branch} \times Percentage_{branch})$$

Substituting the given values into the formula, we get:

$$CPI = (10 \times 0.20) + (8 \times 0.20) + (4 \times 0.50) + (4 \times 0.10)$$

$$CPI = 2 + 1.6 + 2 + 0.4 = 6$$

Therefore, the CPI of application $A$ when executing on processor $P1$ is **6**.