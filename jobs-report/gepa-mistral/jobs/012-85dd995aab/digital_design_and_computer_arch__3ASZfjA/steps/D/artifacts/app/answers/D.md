# Question D

To determine which design to choose for processor $P1$, we need to evaluate the impact of reducing the latency of branch instructions by a factor of 4 versus reducing the latency of memory operations by a factor of 2.

### Step-by-Step Calculation:

1. **Identify the original latencies and their distribution:**
   - Load instructions: 10 cycles (20%)
   - Store instructions: 8 cycles (20%)
   - Arithmetic instructions: 4 cycles (50%)
   - Branch instructions: 4 cycles (10%)

2. **Calculate the new latencies for each option:**

   **Option 1: Faster Branch Execution Unit**
   - New branch instruction latency: $\frac{4}{4} = 1$ cycle

   **Option 2: Faster Memory Device**
   - New load instruction latency: $\frac{10}{2} = 5$ cycles
   - New store instruction latency: $\frac{8}{2} = 4$ cycles

3. **Calculate the new CPI for each option:**

   **Option 1: Faster Branch Execution Unit**
   $$\n   \text{CPI}_{\text{Option 1}} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 1)\n   $$\n   $$\n   \text{CPI}_{\text{Option 1}} = 2 + 1.6 + 2 + 0.1 = 5.7\n   $$

   **Option 2: Faster Memory Device**
   $$\n   \text{CPI}_{\text{Option 2}} = (0.20 \times 5) + (0.20 \times 4) + (0.50 \times 4) + (0.10 \times 4)\n   $$\n   $$\n   \text{CPI}_{\text{Option 2}} = 1 + 0.8 + 2 + 0.4 = 4.2\n   $$

4. **Compare the new CPIs:**
   - CPI with faster branch execution unit: 5.7
   - CPI with faster memory device: 4.2

   The design with the faster memory device results in a lower CPI, which means better performance.

### Verification:

Let's verify the calculations using Python:
```python
# Option 1: Faster Branch Execution Unit
cpi_option_1 = (0.20 * 10) + (0.20 * 8) + (0.50 * 4) + (0.10 * 1)
print(cpi_option_1)

# Option 2: Faster Memory Device
cpi_option_2 = (0.20 * 5) + (0.20 * 4) + (0.50 * 4) + (0.10 * 4)
print(cpi_option_2)
```

Running this script will confirm that the CPIs are 5.7 and 4.2, respectively.

### Final Answer:

The design with the faster memory device should be chosen, as it results in a lower CPI of 4.2 compared to the faster branch execution unit's CPI of 5.7.

