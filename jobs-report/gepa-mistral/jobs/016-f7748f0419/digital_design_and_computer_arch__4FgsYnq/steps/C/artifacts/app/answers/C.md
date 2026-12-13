To determine which processor is faster, we calculate the execution time for application $A$ on both processors $P1$ and $P2$.

### Step 1: Calculate CPI
- **CPI for $P1$:** 6.0
- **CPI for $P2$:** 7.9

### Step 2: Calculate Clock Cycle Time
- **Clock Cycle Time for $P1$:** $\frac{1}{f}$ seconds
- **Clock Cycle Time for $P2$:** $\frac{1}{2f}$ seconds

### Step 3: Calculate Execution Time
Assume the total number of instructions in application $A$ is $N$.
- **Execution Time for $P1$:**
  $$\text{Execution Time}_{P1} = \text{CPI}_{P1} \times \text{Clock Cycle Time}_{P1} \times N = 6.0 \times \frac{1}{f} \times N = \frac{6.0N}{f}$$\n- **Execution Time for $P2$:**
  $$\text{Execution Time}_{P2} = \text{CPI}_{P2} \times \text{Clock Cycle Time}_{P2} \times N = 7.9 \times \frac{1}{2f} \times N = \frac{7.9N}{2f}$$\n
### Step 4: Compare Execution Times

We compare the execution times:
$$\frac{6.0N}{f} \quad \text{vs.} \quad \frac{7.9N}{2f}$$\n
Simplify the comparison:
$$\frac{6.0N}{f} \quad \text{vs.} \quad \frac{3.95N}{f}$$\n
Since $\frac{6.0N}{f} > \frac{3.95N}{f}$, $P2$ is faster than $P1$.

### Step 5: Calculate the Speed Difference

To find out by how much $P2$ is faster than $P1$, we calculate the ratio of their execution times:
$$\text{Speed Difference} = \frac{\text{Execution Time}_{P1}}{\text{Execution Time}_{P2}} = \frac{\frac{6.0N}{f}}{\frac{3.95N}{f}} = \frac{6.0}{3.95} \approx 1.52$$\n
This means $P2$ is approximately 1.52 times faster than $P1$.