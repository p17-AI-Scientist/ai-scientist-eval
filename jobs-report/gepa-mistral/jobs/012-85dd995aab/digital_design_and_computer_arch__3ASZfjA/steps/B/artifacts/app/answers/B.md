# Question B

To calculate the CPI (Cycles Per Instruction) of application $A$ when executing on processor $P2$, we need to consider the changes in clock frequency and instruction latencies.

### Step-by-Step Calculation:

1. **Identify the original clock frequency and instruction latencies for $P1$:**
   - Clock frequency of $P1$: $f$
   - Load instructions: 10 cycles
   - Store instructions: 8 cycles
   - Arithmetic instructions: 4 cycles
   - Branch instructions: 4 cycles

2. **Determine the new clock frequency and updated instruction latencies for $P2$:**
   - New clock frequency of $P2$: $2f$ (doubled)
   - Load instructions: $10 + 2 = 12$ cycles
   - Store instructions: $8 + 2 = 10$ cycles
   - Arithmetic instructions: $4 + 2 = 6$ cycles
   - Branch instructions: $4 + 1 = 5$ cycles

3. **Calculate the weighted average CPI for $P2$:**

   The formula for the weighted average CPI is:
   $$\n   \text{CPI} = \sum (\text{Percentage of Instruction Type} \times \text{CPI of Instruction Type})\n   $$

   Plugging in the values:
   $$\n   \text{CPI} = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5)\n   $$

4. **Perform the calculations:**
   $$\n   \text{CPI} = (0.20 \times 12) + (0.20 \times 10) + (0.50 \times 6) + (0.10 \times 5)\n   $$\n   $$\n   \text{CPI} = 2.4 + 2 + 3 + 0.5\n   $$\n   $$\n   \text{CPI} = 7.9\n   $$

### Verification:

Let's verify the calculation using Python:
```python
load_cpi = 12
store_cpi = 10
arith_cpi = 6
branch_cpi = 5

load_percent = 0.20
store_percent = 0.20
arith_percent = 0.50
branch_percent = 0.10

cpi = (load_percent * load_cpi) + (store_percent * store_cpi) + (arith_percent * arith_cpi) + (branch_percent * branch_cpi)
print(cpi)
```

Running this script will confirm that the CPI is indeed 7.9.

### Final Answer:

The CPI of application $A$ when executing on processor $P2$ is:
$$\n\boxed{7.9}\n$$