

## Relationship between Fundamental and Essential Matrices

### Formula
The Fundamental Matrix $F$ is related to the Essential Matrix $E$ by the following equation involving the intrinsic parameter matrix $K$:

$$ F = K^{-\top} E K^{-1} $$

where $K^{-\top}$ denotes the transpose of the inverse of $K$, i.e., $(K^{-1})^\top$.

### Explanation and Difference
The Essential Matrix $E$ and the Fundamental Matrix $F$ both describe the epipolar geometry between two views, satisfying the epipolar constraint $\mathbf{x}'^\top M \mathbf{x} = 0$ for corresponding points. However, they differ in their domain of operation, dependency on calibration, and degrees of freedom.

1.  **Coordinate Systems**:
    *   The **Essential Matrix** $E$ is defined for **calibrated** cameras and operates on **normalized image coordinates**. These are coordinates in a virtual plane where the principal point is at the origin $(0,0)$ and the focal length is normalized to $1$. The epipolar constraint is $\mathbf{x}_{2}^\top E \mathbf{x}_{1} = 0$.
    *   The **Fundamental Matrix** $F$ is defined for **uncalibrated** cameras and operates directly on **pixel coordinates** (image space). The epipolar constraint is $\mathbf{x}_{2, \text{pixel}}^\top F \mathbf{x}_{1, \text{pixel}} = 0$.

2.  **Derivation of the Relationship**:
    Let $\mathbf{x}$ represent a point in normalized coordinates and $\mathbf{u}$ represent the corresponding point in pixel coordinates. The transformation between them is given by the intrinsic matrix $K$:
    $$ \mathbf{u} = K \mathbf{x} \implies \mathbf{x} = K^{-1} \mathbf{u} $$
    Substituting this relationship into the epipolar constraint for the Essential Matrix:
    $$ \mathbf{x}_{2}^\top E \mathbf{x}_{1} = 0 $$
    $$ (K^{-1} \mathbf{u}_{2})^\top E (K^{-1} \mathbf{u}_{1}) = 0 $$
    $$ \mathbf{u}_{2}^\top (K^{-\top} E K^{-1}) \mathbf{u}_{1} = 0 $$
    By comparing this result with the definition of the Fundamental Matrix ($\mathbf{u}_{2}^\top F \mathbf{u}_{1} = 0$), we derive the relationship:
    $$ F = K^{-\top} E K^{-1} $$

3.  **Key Differences**:
    *   **Intrinsic Dependence**: $F$ incorporates the camera intrinsics ($K$), making it applicable to raw pixel data. $E$ is intrinsic-agnostic (or assumes identity intrinsics), operating on normalized coordinates.
    *   **Degrees of Freedom**: $E$ has 5 degrees of freedom (3 for rotation, 2 for the direction of translation). $F$ has 7 degrees of freedom (defined up to scale, subject to the rank-2 constraint).
    *   **Usage**: $E$ is used in structure from motion when camera calibration is known. $F$ is used when calibration is unknown or when verifying correspondences directly in pixel space.