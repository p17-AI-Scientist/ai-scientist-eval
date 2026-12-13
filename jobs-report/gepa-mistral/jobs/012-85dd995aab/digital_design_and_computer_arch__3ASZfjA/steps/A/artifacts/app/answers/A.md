# Question A

To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P1$, we need to consider the distribution of different types of instructions and their respective execution times.

### Step-by-Step Calculation:

1. **Identify the distribution of instructions:**
   - Load instructions: 20%
   - Store instructions: 20%
   - Arithmetic instructions: 50%
   - Branch instructions: 10%

2. **Identify the cycles per instruction (CPI) for each type:**
   - Load instructions: 10 cycles
   - Store instructions: 8 cycles
   - Arithmetic instructions: 4 cycles
   - Branch instructions: 4 cycles

3. **Calculate the weighted average CPI:**

   The formula for the weighted average CPI is:
   $$\n   \text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{CPI of Instruction Type})\n   $$

   Plugging in the values:
   $$\n   \text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)\n   $$

4. **Perform the calculations:**
   $$\n   \text{CPI} = (0.20 \times 10) + (0.20 \times 8) + (0.50 \times 4) + (0.10 \times 4)\n   $$\n   $$\n   \text{CPI} = 2 + 1.6 + 2 + 0.4\n   $$\n   $$\n   \text{CPI} = 6\n   $$

### Verification:

Let's verify the calculation using Python:
```python
load_cpi = 10
store_cpi = 8
arith_cpi = 4
branch_cpi = 4

load_percent = 0.20
store_percent = 0.20
arith_percent = 0.50
branch_percent = 0.10

cpi = (load_percent * load_cpi) + (store_percent * store_cpi) + (arith_percent * arith_cpi) + (branch_percent * branch_cpi)
print(cpi)
```

Running this script will confirm that the CPI is indeed 6.

### Final Answer:

The CPI of application $A$ when executing on processor $P1$ is:
$$\n\boxed{6}\n$$