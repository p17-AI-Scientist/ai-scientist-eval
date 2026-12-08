

# Answer to Question G

The main disadvantage of algebraic errors (such as minimizing $\sum (\mathbf{x}_2^\top F \mathbf{x}_1)^2$) compared to geometric errors is that they **lack a direct geometric interpretation and can be severely biased by the geometry of the scene**.

Specifically, the disadvantages are:

1. **Not a True Metric**: Algebraic errors do not represent the actual perpendicular distance from a point to its corresponding epipolar line. Because they are not true geometric distances, minimizing them does not correspond to a Maximum Likelihood Estimator (MLE) under standard assumptions of Gaussian noise on image coordinates.
2. **Sensitivity to Outliers and Low-Depth Points**: Algebraic errors can be disproportionately large for points located near the epipoles or points with very large normalized coordinates (which corresponds to points close to the camera). This can cause the estimation to be dominated by a few such points, leading to a biased and less accurate estimate of the Fundamental matrix.

In contrast, geometric errors (e.g., the symmetric geometric reprojection error) measure the actual Euclidean distance in the image plane, providing a more robust, scale-invariant, and statistically consistent measure for model fitting.