

The main disadvantage of algebraic errors compared to geometric errors is that **algebraic errors lack a direct geometric interpretation and minimizing them can lead to statistically biased estimates.**

**1. Lack of Geometric Interpretation:**
Algebraic errors, such as the epipolar constraint residual $\mathbf{x}_2^\top E \mathbf{x}_1$, are simply the values obtained by plugging coordinates into the constraint equation. They do not represent the actual physical distance (in pixels) between the observed point and the geometric structure (e.g., the distance from the point to the epipolar line). Consequently, the magnitude of the algebraic error is arbitrary and depends on the scaling of the coordinates.

**2. Statistical Bias:**
Minimizing the sum of squared algebraic errors (as done in the linear 8-point algorithm) is not a statistically consistent method for parameter estimation. It is not invariant to scaling or affine transformations of the image coordinates. This means the solution can be heavily influenced by the distribution of the points relative to the image origin, leading to biased results that do not maximize the likelihood of the observations.

In contrast, geometric errors (such as the Sampson distance or re-projection error) measure the true deviation in the image plane. Minimizing geometric errors corresponds to a Maximum Likelihood Estimation (under Gaussian noise assumptions), yielding unbiased and robust parameter estimates.