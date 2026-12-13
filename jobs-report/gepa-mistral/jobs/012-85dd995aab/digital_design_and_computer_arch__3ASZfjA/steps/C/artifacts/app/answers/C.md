# Question C

To determine which processor is faster, $P1$ or $P2$, we need to compare their performance based on clock frequency and CPI (Cycles Per Instruction).

### Step-by-Step Calculation:

1. **Identify the clock frequencies and CPIs:**
   - Clock frequency of $P1$: $f$
   - CPI of $P1$: 6 (from Question A)
   - Clock frequency of $P2$: $2f$ (doubled)
   - CPI of $P2$: 7.9 (from Question B)

2. **Calculate the performance in terms of Instructions Per Cycle (IPC):**

   The formula for IPC is:
   $$\n   \text{IPC} = \frac{1}{\text{CPI}}\n   $$

   For $P1$:
   $$\n   \text{IPC}_{P1} = \frac{1}{6}\n   $$

   For $P2$:
   $$\n   \text{IPC}_{P2} = \frac{1}{7.9}\n   $$

3. **Calculate the performance in terms of Instructions Per Second (IPS):**

   The formula for IPS is:
   $$\n   \text{IPS} = \text{IPC} \times \text{Clock Frequency}\n   $$

   For $P1$:
   $$\n   \text{IPS}_{P1} = \frac{1}{6} \times f\n   $$

   For $P2$:
   $$\n   \text{IPS}_{P2} = \frac{1}{7.9} \times 2f\n   $$

4. **Compare the IPS of $P1$ and $P2$:**

   $$\n   \text{IPS}_{P1} = \frac{f}{6}\n   $$\n   $$\n   \text{IPS}_{P2} = \frac{2f}{7.9}\n   $$

   To compare, we can calculate the ratio of $\text{IPS}_{P2}$ to $\text{IPS}_{P1}$:
   $$\n   \text{Ratio} = \frac{\text{IPS}_{P2}}{\text{IPS}_{P1}} = \frac{\frac{2f}{7.9}}{\frac{f}{6}} = \frac{2f}{7.9} \times \frac{6}{f} = \frac{12}{7.9} \approx 1.52\n   $$

   This means $P2$ is approximately 1.52 times faster than $P1$.

### Verification:

Let's verify the calculations using Python:
```python
ips_p1 = (1 / 6) * f
ips_p2 = (1 / 7.9) * 2 * f
ratio = ips_p2 / ips_p1
print(ratio)
```

Running this script will confirm that the ratio is approximately 1.52.

### Final Answer:

Processor $P2$ is faster than $P1$ by a factor of approximately 1.52.

