## Question C — Relation between \(F\) and \(E\)

Let \(\hat{\mathbf x}_1\) and \(\hat{\mathbf x}_2\) denote points in normalized camera coordinates, and let \(\mathbf x_1,\mathbf x_2\) denote the corresponding pixel coordinates. The intrinsic calibration matrices \(K_1,K_2\) satisfy

\[
\mathbf x_1=K_1\hat{\mathbf x}_1,
\qquad
\mathbf x_2=K_2\hat{\mathbf x}_2,
\]

so

\[
\hat{\mathbf x}_1=K_1^{-1}\mathbf x_1,
\qquad
\hat{\mathbf x}_2=K_2^{-1}\mathbf x_2.
\]

The epipolar constraint in normalized coordinates is

\[
\hat{\mathbf x}_2^\top E \hat{\mathbf x}_1=0.
\]

Substituting the calibrated coordinates gives

\[
(K_2^{-1}\mathbf x_2)^\top E (K_1^{-1}\mathbf x_1)=0,
\]

hence

\[
\mathbf x_2^\top \left(K_2^{-T}EK_1^{-1}\right)\mathbf x_1=0.
\]

Therefore the fundamental matrix is

\[
\boxed{
F=K_2^{-T}EK_1^{-1}
}
\]

and, conversely,

\[
\boxed{
E=K_2^{T}FK_1.
}
\]

If both images have the same intrinsic matrix \(K=K_1=K_2\), this reduces to

\[
\boxed{
F=K^{-T}EK^{-1},
\qquad
E=K^{T}FK.
}
\]

### Difference between \(E\) and \(F\)

- The **essential matrix** \(E\) acts on **normalized camera coordinates**. It encodes only the relative rotation and translation between the two calibrated cameras:
  \[
  E=[t]_\times R.
  \]
  Up to scale, \(E\) has \(5\) degrees of freedom, since relative rotation has \(3\) and translation direction has \(2\). Its two nonzero singular values are equal.

- The **fundamental matrix** \(F\) acts on **pixel coordinates**. It encodes both the relative camera geometry and the camera intrinsics:
  \[
  F=K_2^{-T}EK_1^{-1}.
  \]
  Up to scale, \(F\) has \(7\) degrees of freedom because it is a rank-2 matrix defined up to scale. Its two nonzero singular values are generally not equal.

Both satisfy an epipolar constraint of the form

\[
\mathbf x_2^\top F\mathbf x_1=0
\qquad\text{or}\qquad
\hat{\mathbf x}_2^\top E\hat{\mathbf x}_1=0,
\]

and both have rank \(2\). The epipolar line in the second image corresponding to \(\mathbf x_1\) is

\[
\mathbf l_2=F\mathbf x_1,
\]

while the epipolar line in the first image corresponding to \(\mathbf x_2\) is

\[
\mathbf l_1=F^\top\mathbf x_2.
\]

In summary, \(E\) is the calibrated, normalized-coordinate version of the epipolar geometry, while \(F\) is its pixel-coordinate version obtained by incorporating the intrinsic calibration matrices.
