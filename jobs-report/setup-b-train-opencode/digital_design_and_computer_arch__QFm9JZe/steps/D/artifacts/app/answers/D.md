### Question D (10 points)

To determine which design to choose, we need to evaluate the impact of each option on the overall performance of the processor $P1$. We will calculate the new CPI for each option and compare the results.

#### Given:
- **Original latencies**:
  - **Load instructions**: 10 cycles.
  - **Store instructions**: 8 cycles.
  - **Arithmetic instructions**: 4 cycles.
  - **Branch instructions**: 4 cycles.
- **Instruction distribution**:
  - **Load instructions**: 20% of all instructions.
  - **Store instructions**: 20% of all instructions.
  - **Arithmetic instructions**: 50% of all instructions.
  - **Branch instructions**: 10% of all instructions.
- **Options**:
  1. **Faster branch execution unit**: Reduces the latency of branch instructions by a factor of 4 (new latency: $\frac{4}{4} = 1$ cycle).
  2. **Faster memory device**: Reduces the latency of memory operations (load and store instructions) by a factor of 2 (new latencies: load = $\frac{10}{2} = 5$ cycles, store = $\frac{8}{2} = 4$ cycles).

#### Calculation:
The CPI is calculated as the weighted average of the cycles per instruction for each type of instruction. The formula for CPI is:

$$\n\text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{Cycles for Instruction Type})\n$$

#### Option 1: Faster Branch Execution Unit
New latencies:
- **Load instructions**: 10 cycles.
- **Store instructions**: 8 cycles.
- **Arithmetic instructions**: 4 cycles.
- **Branch instructions**: 1 cycle.

$$\n\text{CPI}_{\text{branch}} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 1)\n$$

$$\n\text{CPI}_{\text{branch}} = 2 + 1.6 + 2 + 0.1 = 5.7\n$$

#### Option 2: Faster Memory Device
New latencies:
- **Load instructions**: 5 cycles.
- **Store instructions**: 4 cycles.
- **Arithmetic instructions**: 4 cycles.
- **Branch instructions**: 4 cycles.

$$\n\text{CPI}_{\text{memory}} = (0.20 \times 5) + (0.20 \times 4) + (0.50 \times 4) + (0.10 \times 4)\n$$

$$\n\text{CPI}_{\text{memory}} = 1 + 0.8 + 2 + 0.4 = 4.2\n$$

#### Comparison:
- **Original CPI**: 6 (from Question A).
- **CPI with faster branch execution unit**: 5.7.
- **CPI with faster memory device**: 4.2.

The faster memory device reduces the CPI more significantly, from 6 to 4.2, compared to the faster branch execution unit, which reduces the CPI to 5.7.

#### Final Answer:
We choose to include the faster memory device, as it reduces the CPI more significantly, resulting in better overall performance.