The user wants to find the relationship between the Fundamental Matrix $F$ and the Essential Matrix $E$, along with an explanation of their differences.
The response should be written to `/app/answers/C.md` in Markdown format with rigorous reasoning.

Key points to cover:
1. Formula relating F and E: $F = K^{-\top} E K^{-1}$ (or $F = K'^{-\top} E K^{-1}$, but here we assume same intrinsic matrix K for both views).
2. Explanation of $E$: Essential matrix $E = [t]_\times R$. It operates on normalized image coordinates (camera coordinates). It requires known intrinsics and assumes the camera calibration is known. It contains only 5 degrees of freedom (rotation and translation direction).
3. Explanation of $F$: Fundamental matrix $F$ operates directly on pixel coordinates. It is a projective reconstruction matrix. It contains 7 degrees of freedom. It can be computed directly from corresponding image points without knowing the camera intrinsics.
4. Derivation/Explanation of the formula:
   $\mathbf{x} = K \mathbf{x}_n$ where $\mathbf{x}$ is in pixel coordinates and $\mathbf{x}_n$ is in normalized coordinates.
   The epipolar constraint in normalized coordinates is $\mathbf{x}_n'^\top E \mathbf{x}_n = 0$.
   Substitute $\mathbf{x}_n = K^{-1} \mathbf{x}$:
   $(K^{-1} \mathbf{x}')^\top E (K^{-1} \mathbf{x}) = 0$
   $\mathbf{x}'^\top K^{-\top} E K^{-1} \mathbf{x} = 0$
   So $F = K^{-\top} E K^{-1}$.

Structure of the answer:
- State the formula.
- Explain the difference (coordinates, degrees of freedom, requirement of calibration).
- Show the derivation of the formula.

Let's draft the content.
Formula: $F = K^{-\top} E K^{-1}$.
Difference:
- $E$ is for calibrated cameras, uses normalized coordinates.
- $F$ is for uncalibrated cameras (or applies to pixel coordinates directly), uses pixel coordinates.
- $E$ has 5 DoF, $F$ has 7 DoF.

Derivation:
Start with epipolar constraint in normalized coords: $\hat{\mathbf{x}}_2^\top E \hat{\mathbf{x}}_1 = 0$.
Relation to pixel coords: $\mathbf{x} = K \hat{\mathbf{x}} \implies \hat{\mathbf{x}} = K^{-1} \mathbf{x}$.
Substitute: $(K^{-1} \mathbf{x}_2)^\top E (K^{-1} \mathbf{x}_1) = 0$.
$\mathbf{x}_2^\top K^{-\top} E K^{-1} \mathbf{x}_1 = 0$.
Compare to pixel epipolar constraint $\mathbf{x}_2^\top F \mathbf{x}_1 = 0$.
Thus $F = K^{-\top} E K^{-1}$.

This is sufficient for 3 points.
I will write this in Markdown.
