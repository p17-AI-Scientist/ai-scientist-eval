

# Answer to Question C

## Relationship Formula
The Fundamental Matrix $F$ and the Essential Matrix $E$ are related by the intrinsic calibration matrices of the cameras. Assuming both cameras share the same intrinsic matrix $K$, the relationship is given by:

$$F = K^{-\top} E K^{-1}$$

where $K^{-\top} = (K^{-1})^\top = (K^\top)^{-1}$.

## Derivation and Explanation
The epipolar constraint relates corresponding points between two views.

1.  **Normalized Coordinates:** The Essential Matrix $E$ defines the epipolar constraint in **normalized image coordinates** (also known as camera coordinates). For normalized points $\hat{\mathbf{x}}_1$ and $\hat{\mathbf{x}}_2$, the constraint is:
    $$ \hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1 = 0 $$
    Here, $E = [t]_\times R$, which encodes the relative rotation $R$ and the translation direction $t$ (up to scale).

2.  **Pixel Coordinates:** The Fundamental Matrix $F$ defines the epipolar constraint directly in **pixel coordinates**. For pixel points $\mathbf{x}_1$ and $\mathbf{x}_2$, the constraint is:
    $$ \mathbf{x}_2^\top F \mathbf{x}_1 = 0 $$

3.  **Coordinate Transformation:** The relationship between pixel coordinates $\mathbf{x}$ and normalized coordinates $\hat{\mathbf{x}}$ is established by the intrinsic matrix $K$:
    $$ \mathbf{x} = K \hat{\mathbf{x}} \implies \hat{\mathbf{x}} = K^{-1} \mathbf{x} $$

4.  **Substitution:** Substitute the pixel-to-normalized transformation into the Essential constraint:
    $$ (K^{-1} \mathbf{x}_2)^\top E (K^{-1} \mathbf{x}_1) = 0 $$
    Using the property $(AB)^\top = B^\top A^\top$, this expands to:
    $$ \mathbf{x}_2^\top (K^{-1})^\top E K^{-1} \mathbf{x}_1 = 0 $$
    $$ \mathbf{x}_2^\top K^{-\top} E K^{-1} \mathbf{x}_1 = 0 $$

Comparing this to the Fundamental constraint $\mathbf{x}_2^\top F \mathbf{x}_1 = 0$, we identify $F = K^{-\top} E K^{-1}$.

## Key Differences

1.  **Coordinate System:** $E$ operates on normalized image coordinates (calibrated), whereas $F$ operates on raw pixel coordinates (unnormalized).
2.  **Intrinsics Requirement:** The Essential Matrix requires known camera intrinsics ($K$) to be computed or interpreted. The Fundamental Matrix can be computed directly from point correspondences without knowing the camera's internal parameters.
3.  **Degrees of Freedom (DoF):** $E$ has 5 degrees of freedom (3 for rotation, 2 for translation direction) because the translation vector is defined only up to scale. $F$ has 7 degrees of freedom because it represents a general projective transformation without the metric constraints imposed by known calibration.