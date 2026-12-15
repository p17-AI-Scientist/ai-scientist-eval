To determine which design to choose, we need to calculate the CPI (Cycles Per Instruction) for each option and compare the improvements.

We are given the following information:
- Original cycles for each instruction type on processor $P1$:
  - Load instructions: 10 cycles
  - Store instructions: 8 cycles
  - Arithmetic instructions: 4 cycles
  - Branch instructions: 4 cycles
- Instruction distribution for application $A$:
  - Load instructions: 20%
  - Store instructions: 20%
  - Arithmetic instructions: 50%
  - Branch instructions: 10%

The original CPI for $P1$ is calculated as follows:

$$CPI_{original} = (10 \times 0.20) + (8 \times 0.20) + (4 \times 0.50) + (4 \times 0.10) = 6$$

We consider two options for improvement:
1. **Faster Branch Execution Unit**: Reduces the latency of branch instructions by a factor of 4.
2. **Faster Memory Device**: Reduces the latency of memory operations (load and store instructions) by a factor of 2.

### Option 1: Faster Branch Execution Unit

The cycles for each instruction type with the faster branch execution unit are:
- Load instructions: 10 cycles
- Store instructions: 8 cycles
- Arithmetic instructions: 4 cycles
- Branch instructions: $4 / 4 = 1$ cycle

The CPI with the faster branch execution unit is calculated as follows:

$$CPI_{branch} = (10 \times 0.20) + (8 \times 0.20) + (4 \times 0.50) + (1 \times 0.10) = 5.7$$

The percentage improvement is:

$$\text{Improvement}_{branch} = \left(\frac{6 - 5.7}{6}\right) \times 100 = 5%$$

### Option 2: Faster Memory Device

The cycles for each instruction type with the faster memory device are:
- Load instructions: $10 / 2 = 5$ cycles
- Store instructions: $8 / 2 = 4$ cycles
- Arithmetic instructions: 4 cycles
- Branch instructions: 4 cycles

The CPI with the faster memory device is calculated as follows:

$$CPI_{memory} = (5 \times 0.20) + (4 \times 0.20) + (4 \times 0.50) + (4 \times 0.10) = 4.2$$

The percentage improvement is:

$$\text{Improvement}_{memory} = \left(\frac{6 - 4.2}{6}\right) \times 100 = 30%$$

### Conclusion

The faster memory device provides a significantly higher improvement in CPI (30%) compared to the faster branch execution unit (5%). Therefore, the better design choice is to include the **faster memory device**.