

The Fundamental Matrix $F$ relates corresponding points in pixel coordinates, while the Essential Matrix $E$ relates corresponding points in normalized (calibrated) image coordinates.

### Formula and Derivation

The relationship between the two matrices is derived from the transformation between normalized coordinates $\mathbf{x}$ and pixel coordinates $\mathbf{u}$:
$$ \mathbf{x} = K^{-1} \mathbf{u} $$

The epipolar constraint using the Essential Matrix is defined in normalized coordinates as:
$$ \mathbf{x}_2^\top E \mathbf{x}_1 = 0 $$

Substituting the pixel coordinates into this constraint:
$$ (K^{-1} \mathbf{u}_2)^\top E (K^{-1} \mathbf{u}_1) = 0 $$
$$ \mathbf{u}_2^\top (K^{-\top} E K^{-1}) \mathbf{u}_1 = 0 $$

The Fundamental Matrix $F$ is defined by the epipolar constraint in pixel coordinates:
$$ \mathbf{u}_2^\top F \mathbf{u}_1 = 0 $$

By comparing the two equations, we determine the relationship:
$$ F = K^{-\top} E K^{-1} $$

### Differences Between $E$ and $F$

1.  **Coordinate Systems:**
    *   **$E$:** Relates points in **normalized coordinates** ($\mathbf{x}$).
    *   **$F$:** Relates points in **pixel coordinates** ($\mathbf{u}$).
    *   **Reasoning:** Normalized coordinates are obtained by applying the inverse intrinsic matrix to pixel coordinates, removing the effects of focal length and principal point to isolate the projective geometry.

2.  **Calibration Dependency:**
    *   **$E$:** Depends only on the **relative pose** (rotation $R$ and translation $t$) between the cameras. It is defined only for calibrated cameras (or cameras with known intrinsics).
    *   **$F$:** Depends on both the **relative pose** and the **intrinsic parameters** ($K$). It can be estimated for uncalibrated cameras.
    *   **Reasoning:** The Essential Matrix is constructed solely from the rigid body transformation $E = [t]_\times R$, whereas the Fundamental Matrix incorporates the camera calibration matrices.

3.  **Degrees of Freedom:**
    *   **$E$:** Has **5 degrees of freedom** (3 for rotation, 2 for the direction of translation).
    *   **$F$:** Has **7 degrees of freedom** (9 elements in the matrix, minus 1 for scale invariance, minus 1 for the rank-2 constraint).
    *   **Reasoning:** The rotation group $SO(3)$ has 3 degrees of freedom, and a direction vector in 3D space has 2 degrees of freedom. The Fundamental matrix is a $3 \times 3$ matrix with specific algebraic constraints reducing its degrees of freedom.