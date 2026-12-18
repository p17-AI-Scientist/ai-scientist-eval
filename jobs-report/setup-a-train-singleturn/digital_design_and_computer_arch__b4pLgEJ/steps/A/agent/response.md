

To determine the Cycles Per Instruction (CPI) for application $A$ executing on processor $P1$, we calculate the weighted average of the cycle counts for each instruction type, where the weights correspond to the frequency of each instruction type in the application.

The formula for CPI is given by:
$$ \text{CPI} = \sum_{i} (\text{Frequency}_i \times \text{Cycles}_i) $$

Based on the problem description, the cycle counts and instruction frequencies are as follows:
- Load instructions: $\text{CPI}_{\text{load}} = 10$, $\text{Frequency}_{\text{load}} = 0.20$
- Store instructions: $\text{CPI}_{\text{store}} = 8$, $\text{Frequency}_{\text{store}} = 0.20$
- Arithmetic instructions: $\text{CPI}_{\text{arith}} = 4$, $\text{Frequency}_{\text{arith}} = 0.50$
- Branch instructions: $\text{CPI}_{\text{branch}} = 4$, $\text{Frequency}_{\text{branch}} = 0.10$

Substituting these values into the CPI formula:
$$ \text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4) $$

We compute the contribution of each instruction type:
- Load: $0.20 \times 10 = 2.0$
- Store: $0.20 \times 8 = 1.6$
- Arithmetic: $0.50 \times 4 = 2.0$
- Branch: $0.10 \times 4 = 0.4$

Summing these contributions gives the total CPI:
$$ \text{CPI} = 2.0 + 1.6 + 2.0 + 0.4 = 6.0 $$

Therefore, the CPI of application $A$ when executing on processor $P1$ is 6.0.