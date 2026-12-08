

2. While $k < K$:
   a. Randomly sample a subset of $N$ data points from the dataset (sampling with replacement).
   b. Fit a candidate model $M$ to the $N$ sampled points.
   c. Evaluate the fitted model $M$ against all data points to compute its current inlier ratio $e_k$.
   d. If $e_k > e$:
      i. Update the best model found so far: $M_{\text{best}} \leftarrow M$.
      ii. Update the best inlier ratio: $e \leftarrow e_k$.
      iii. **Recompute the maximum required iterations** online using the updated inlier ratio:
           $$K = \left\lceil \frac{\log(p)}{\log(1 - e^N)} \right\rceil$$
      *(Rationale: As the estimated inlier ratio $e$ improves, the probability of drawing a purely inlier subset $e^N$ increases. This makes $\log(1-e^N)$ more negative (larger in magnitude), which reduces the required $K$. The algorithm can thus terminate earlier once a sufficiently good model is found, saving computation.)*
   e. Increment the iteration counter: $k \leftarrow k + 1$.
3. Return $M_{\text{best}}$ as the final robustly fitted model.