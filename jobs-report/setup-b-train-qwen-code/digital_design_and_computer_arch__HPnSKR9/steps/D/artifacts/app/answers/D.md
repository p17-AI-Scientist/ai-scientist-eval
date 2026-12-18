To determine which design to choose, we need to calculate the CPI (Cycles Per Instruction) of application $A$ for both scenarios: with a faster branch execution unit and with a faster memory device. We will then compare the execution times to decide which design is better.

### Given:
- **Processor $P1$ latencies:**
  - Load instructions: 10 cycles
  - Store instructions: 8 cycles
  - Arithmetic instructions: 4 cycles
  - Branch instructions: 4 cycles
- **Instruction distribution in application $A$:**
  - Load instructions: 20%
  - Store instructions: 20%
  - Arithmetic instructions: 50%
  - Branch instructions: 10%

### Scenario 1: Faster Branch Execution Unit
The faster branch execution unit reduces the latency of branch instructions by a factor of 4.

- **New latencies:**
  - Load instructions: 10 cycles
  - Store instructions: 8 cycles
  - Arithmetic instructions: 4 cycles
  - Branch instructions: $\frac{4}{4} = 1$ cycle

- **CPI Calculation:**
  $$  \text{CPI}_{\text{branch}} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 1) = 2 + 1.6 + 2 + 0.1 = 5.7  $$

### Scenario 2: Faster Memory Device
The faster memory device reduces the latency of memory operations (load and store instructions) by a factor of 2.

- **New latencies:**
  - Load instructions: $\frac{10}{2} = 5$ cycles
  - Store instructions: $\frac{8}{2} = 4$ cycles
  - Arithmetic instructions: 4 cycles
  - Branch instructions: 4 cycles

- **CPI Calculation:**
  $$  \text{CPI}_{\text{memory}} = (0.20 \times 5) + (0.20 \times 4) + (0.50 \times 4) + (0.10 \times 4) = 1 + 0.8 + 2 + 0.4 = 4.2  $$

### Comparison:
- **CPI with faster branch execution unit:** 5.7
- **CPI with faster memory device:** 4.2

Since a lower CPI indicates better performance, the design with the faster memory device is better.