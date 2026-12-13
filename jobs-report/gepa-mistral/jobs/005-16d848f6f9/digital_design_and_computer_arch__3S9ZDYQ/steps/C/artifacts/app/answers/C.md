To determine which processor is faster, we calculate the execution time for application $A$ on both processors $P1$ and $P2$.

Given:
- CPI of $P1$: 6.0
- Clock frequency of $P1$: 1 Hz (assumed for simplicity)
- CPI of $P2$: 7.9
- Clock frequency of $P2$: 2 Hz (double that of $P1$)

The execution time is calculated using the formula:

$$\text{Execution Time} = \text{CPI} \times \text{Clock Cycle Time}$$

For $P1$:

$$\text{Clock Cycle Time}_{P1} = \frac{1}{\text{Clock Frequency}_{P1}} = \frac{1}{1} = 1\text{ second}$$

$$\text{Execution Time}_{P1} = \text{CPI}_{P1} \times \text{Clock Cycle Time}_{P1} = 6.0 \times 1 = 6.0\text{ seconds}$$

For $P2$:

$$\text{Clock Cycle Time}_{P2} = \frac{1}{\text{Clock Frequency}_{P2}} = \frac{1}{2} = 0.5\text{ seconds}$$

$$\text{Execution Time}_{P2} = \text{CPI}_{P2} \times \text{Clock Cycle Time}_{P2} = 7.9 \times 0.5 = 3.95\text{ seconds}$$

Comparing the execution times:

$$\text{Time Difference} = \text{Execution Time}_{P1} - \text{Execution Time}_{P2} = 6.0 - 3.95 = 2.05\text{ seconds}$$

$$\text{Percentage Improvement} = \left(\frac{\text{Time Difference}}{\text{Execution Time}_{P1}}\right) \times 100 = \left(\frac{2.05}{6.0}\right) \times 100 \approx 34.17\%$$

Therefore, processor $P2$ is faster by **2.05 seconds**, which is approximately **34.17%**.