# Question C: Relation Between the Essential and Fundamental Matrices

For corresponding normalized image points \(\hat{\mathbf{x}}_1,\hat{\mathbf{x}}_2\), the Essential Matrix \(E\) satisfies the epipolar constraint
\[
\hat{\mathbf{x}}_2^\top E\,\hat{\mathbf{x}}_1=0.
\]
For corresponding pixel coordinates \(\mathbf{x}_1,\mathbf{x}_2\), the Fundamental Matrix \(F\) satisfies
\[
\mathbf{x}_2^\top F\,\mathbf{x}_1=0.
\]

The normalized and pixel coordinates are related through the intrinsic matrices:
\[
\mathbf{x}_1 \sim K_1\hat{\mathbf{x}}_1,
\qquad
\hat{\mathbf{x}}_1 \sim K_1^{-1}\mathbf{x}_1,
\]
and similarly
\[
\mathbf{x}_2 \sim K_2\hat{\mathbf{x}}_2,
\qquad
\hat{\mathbf{x}}_2 \sim K_2^{-1}\mathbf{x}_2.
\]

Substituting into the epipolar constraint gives
\[
(K_2^{-1}\mathbf{x}_2)^\top E\,(K_1^{-1}\mathbf{x}_1)=0,
\]
so
\[
\mathbf{x}_2^\top K_2^{-T} E K_1^{-1}\mathbf{x}_1=0.
\]
Therefore
\[
\boxed{
F=K_2^{-T}E K_1^{-1}
}
\]
and equivalently
\[
\boxed{
E=K_2^{T}F K_1^{\vphantom{-1}}.
}
\]

In this problem both cameras have the same intrinsic matrix
\[
K=K_1=K_2=
\begin{bmatrix}
200&0&400\\
0&200&300\\
0&0&1
\end{bmatrix},
\]
so the relation becomes
\[
F=K^{-T}E K^{-1},
\qquad
E=K^T F K.
\]

The Essential Matrix \(E=[t]_\times R\) encodes the calibrated relative pose between the two cameras. It acts on normalized camera coordinates and therefore assumes that the camera intrinsics are known. For calibrated cameras, \(E\) has five degrees of freedom, with an overall scale ambiguity, and satisfies the constraints
\[
E^\top E = \lambda^2 I
\]
for the two nonzero singular values to be equal, and
\[
\det(E)=0.
\]
Its two equal nonzero singular values reflect the fact that \(E\) contains only rotation and translation (up to scale).

The Fundamental Matrix \(F\) encodes the epipolar geometry directly in pixel coordinates and therefore includes the effects of the camera intrinsics. It satisfies only
\[
\det(F)=0,
\]
so it is rank \(2\), and it has seven degrees of freedom up to scale. Whereas \(E\) is defined only for calibrated cameras, \(F\) can be estimated from pixel correspondences without knowing the intrinsics.
