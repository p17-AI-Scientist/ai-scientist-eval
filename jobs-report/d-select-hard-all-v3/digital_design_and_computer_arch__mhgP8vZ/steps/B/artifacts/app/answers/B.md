The CPI (Cycles Per Instruction) for processor P1 is 6.

Now, let's calculate the CPI for processor P2.

Given:
- The clock frequency of P2 is double that of P1.
- The latencies of the load, store, and arithmetic instructions increase by 2 cycles.
- The latency of the branch instruction increases by 1 cycle.

The new latencies for P2 are:
- Load instructions: 10 + 2 = 12 cycles
- Store instructions: 8 + 2 = 10 cycles
- Arithmetic instructions: 4 + 2 = 6 cycles
- Branch instructions: 4 + 1 = 5 cycles

The CPI for P2 is calculated as follows:

CPI = (Percentage of Load Instructions × Cycles for Load) + (Percentage of Store Instructions × Cycles for Store) + (Percentage of Arithmetic Instructions × Cycles for Arithmetic) + (Percentage of Branch Instructions × Cycles for Branch)

Substituting the given values:

CPI = (0.20 × 12) + (0.20 × 10) + (0.50 × 6) + (0.10 × 5)

Calculating each term:

CPI = 2.4 + 2 + 3 + 0.5

Adding these values together:

CPI = 7.9

Therefore, the CPI of application A when executing on processor P2 is 7.9.

Let's verify this with a Python script.

```python
def calculate_cpi(p1_cycles, p2_cycles, instruction_percentages):
    # Calculate CPI for P1
    cpi_p1 = sum(p1_cycles[i] * instruction_percentages[i] for i in range(len(p1_cycles)))
    
    # Calculate CPI for P2
    cpi_p2 = sum(p2_cycles[i] * instruction_percentages[i] for i in range(len(p2_cycles)))
    
    return cpi_p1, cpi_p2

# Instruction percentages
instruction_percentages = [0.20, 0.20, 0.50, 0.10]

# Cycles for P1
p1_cycles = [10, 8, 4, 4]

# Cycles for P2
p2_cycles = [12, 10, 6, 5]

# Calculate CPI
cpi_p1, cpi_p2 = calculate_cpi(p1_cycles, p2_cycles, instruction_percentages)
```

The calculated CPI for processor P1 is 6, and for processor P2 it is 7.9. This confirms our earlier manual calculation.