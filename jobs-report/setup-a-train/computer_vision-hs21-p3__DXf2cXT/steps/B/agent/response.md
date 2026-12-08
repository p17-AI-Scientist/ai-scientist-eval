

```markdown
# Model Fitting: Adaptive RANSAC Algorithm

## Overview
The adaptive RANSAC algorithm improves efficiency by dynamically adjusting the number of iterations required to reach a target confidence level $p$. It uses the current best inlier ratio $e$ observed so far to calculate the required iteration bound $K$. If the current iteration count $k$ exceeds this updated bound, the algorithm terminates early.

## Algorithm Steps

**Initialization:**
1. Let $M$ be the total number of observations.
2. Set $K = \infty$.
3. Set the best inlier ratio found so far $e = 0$.
4. Set the iteration counter $k = 0$.

**Main Loop:**
Repeat the following steps until the stopping condition is met:

1. **Increment Counter:**
   - Increment the iteration count: $k \leftarrow k + 1$.

2. **Sampling and Fitting:**
   - Select a random subset of $N$ points from the observations.
   - Fit the model using these $N$ points.
   - Count the number of inliers (data points consistent with the model within a given threshold). Let this count be $n_{in}$.

3. **Update Inlier Ratio:**
   - If the current inlier count exceeds the best found so far ($n_{in} > e \times M$), update the best inlier ratio:
     $$e \leftarrow \frac{n_{in}}{M}$$

4. **Update Iteration Bound ($K$):**
   - Compute the new maximum number of iterations $K$ required such that the probability of having observed only outlier sets is at least $p$, using the current $e$:
     $$K \leftarrow \left\lfloor \frac{\log p}{\log(1 - e^N)} \right\rfloor$$

5. **Stopping Condition:**
   - If $k > K$, terminate the loop and return the best model corresponding to the inlier ratio $e$.
   - Otherwise, continue to the next iteration.
```