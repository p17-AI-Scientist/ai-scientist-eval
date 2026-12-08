# Question C — Relation between Fundamental and Essential Matrices

For corresponding homogeneous image points  
\[
\mathbf{x}_1=(u_1,v_1,1)^\top,\qquad
\mathbf{x}_2=(u_2,v_2,1)^\top,
\]
the epipolar constraint using pixel coordinates is
\[
\mathbf{x}_2^\top F\,\mathbf{x}_1=0,
\]
where \(F\) is the fundamental matrix.

For calibrated cameras, normalized image coordinates are
\[
\hat{\mathbf{x}}_1=K_1^{-1}\mathbf{x}_1,\qquad
\hat{\mathbf{x}}_2=K_2^{-1}\mathbf{x}_2,
\]
and the epipolar constraint in normalized coordinates is
\[
\hat{\mathbf{x}}_2^\top E\,\hat{\mathbf{x}}_1=0,
\]
where \(E\) is the essential matrix.

Substituting the normalized coordinates gives
\[
(K_2^{-1}\mathbf{x}_2)^\top E (K_1^{-1}\mathbf{x}_1)=0,
\]
so
\[
\mathbf{x}_2^\top K_2^{-T} E K_1^{-1}\mathbf{x}_1=0.
\]
Comparing with \(\mathbf{x}_2^\top F\mathbf{x}_1=0\), we obtain
\[
\boxed{F=K_2^{-T}E K_1^{-1}},
\]
and equivalently
\[
\boxed{E=K_2^\top F K_1}.
\]
If both images use the same intrinsic matrix \(K=K_1=K_2\), this reduces to
\[
\boxed{F=K^{-T}E K^{-1}},\qquad
\boxed{E=K^\top F K}.
\]

For the given cameras,
\[
K=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix},
\]
so the same calibration matrix applies to both images.

## Difference between \(E\) and \(F\)

- The **essential matrix** \(E\) is defined for **calibrated** cameras and acts on **normalized camera coordinates**. It encodes the relative rotation \(R\) and translation direction \(t\) up to scale:
  \[
  E=[t]_\times R.
  \]
  It has \(5\) degrees of freedom and two equal nonzero singular values.

- The **fundamental matrix** \(F\) is defined for **uncalibrated** cameras and acts directly on **pixel coordinates**. It includes both the relative camera geometry and the camera intrinsics:
  \[
  F=K_2^{-T}E K_1^{-1}.
  \]
  It has \(7\) degrees of freedom and is a rank-2 matrix.

Thus, \(E\) describes the epipolar geometry in normalized camera coordinates and requires known intrinsics, whereas \(F\) describes the epipolar geometry directly in the original pixel images and does not require the intrinsics to be known.
