The CPI of application $A$ when executing on processor $P2$ is calculated as follows:

We are given the following changes to processor $P1$ to obtain processor $P2$:
- The clock frequency of $P2$ is double that of $P1$.
- The latencies of the load, store, arithmetic, and branch instructions increase by 2, 2, 2, and 1 cycles, respectively.

The cycles for each instruction type on processor $P2$ are:
- Load instructions: $(10 \times 2) + 2 = 22$ cycles
- Store instructions: $(8 \times 2) + 2 = 18$ cycles
- Arithmetic instructions: $(4 \times 2) + 2 = 10$ cycles
- Branch instructions: $(4 \times 2) + 1 = 9$ cycles

We are also given the instruction distribution for application $A$:
- Load instructions: 20%
- Store instructions: 20%
- Arithmetic instructions: 50%
- Branch instructions: 10%

The CPI is calculated using the formula for the weighted average of cycles per instruction:

$$CPI = (Cycles_{load} \times Percentage_{load}) + (Cycles_{store} \times Percentage_{store}) + (Cycles_{arithmetic} \times Percentage_{arithmetic}) + (Cycles_{branch} \times Percentage_{branch})$$

Substituting the given values into the formula, we get:

$$CPI = (22 \times 0.20) + (18 \times 0.20) + (10 \times 0.50) + (9 \times 0.10)$$

$$CPI = 4.4 + 3.6 + 5 + 0.9 = 13.9$$

Therefore, the CPI of application $A$ when executing on processor $P2$ is **13.9**.