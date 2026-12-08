

The main disadvantage of algebraic errors (e.g., $\mathbf{x}_2^\top F \mathbf{x}_1$) compared to geometric errors (e.g., the orthogonal distance from a point to its epipolar line) is that **algebraic errors lack a direct metric interpretation and are highly sensitive to the scale and coordinate origin of the homogeneous points**.

This disadvantage manifests in two key ways:
1. **Lack of Metric Meaning:** Algebraic errors do not correspond to actual physical distances in the image or 3D space. Their magnitude is heavily influenced by the scale and normalization of the homogeneous coordinates, meaning a small geometric deviation can produce a large algebraic error if the points are far from the origin in normalized space.
2. **Statistical Bias:** Under the standard assumption of additive Gaussian noise in image coordinates, minimizing algebraic error is **not equivalent to Maximum Likelihood Estimation (MLE)**. Because the algebraic cost function is not invariant to coordinate scaling, it introduces bias into the parameter estimates, typically causing the solution to favor data points near the origin. 

Geometric errors, by contrast, represent true Euclidean distances and directly minimize the measurement noise, making them statistically consistent and appropriate for non-linear optimization. Algebraic errors are therefore primarily limited to linear, closed-form initial estimators (e.g., the 8-point algorithm).