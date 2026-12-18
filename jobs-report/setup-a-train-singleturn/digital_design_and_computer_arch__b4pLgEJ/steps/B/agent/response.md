

The CPI (Cycles Per Instruction) is defined as the weighted average of the number of clock cycles required to execute each instruction type, based on their frequency in the program. Note that the doubled clock frequency of $P2$ does not affect the CPI, as CPI is a measure of cycles per instruction, not execution time.

Given the instruction mix for application $A$:
- Load instructions: 20%
- Store instructions: 20%
- Arithmetic instructions: 50%
- Branch instructions: 10%

Processor $P2$ increases the latencies (cycles per instruction) for each type as follows:
- Load: $10 + 2 = 12$ cycles
- Store: $8 + 2 = 10$ cycles
- Arithmetic: $4 + 2 = 6$ cycles
- Branch: $4 + 1 = 5$ cycles

Using the weighted average formula for CPI:
$$ \text{CPI}_{P2} = \sum_{i} (\text{frequency}_i \times \text{latency}_i) $$
$$ \text{CPI}_{P2} = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5) $$
$$ \text{CPI}_{P2} = 2.4 + 2.0 + 3.0 + 0.5 $$
$$ \text{CPI}_{P2} = 7.9 $$

Therefore, the CPI of application $A$ when executing on processor $P2$ is 7.9.