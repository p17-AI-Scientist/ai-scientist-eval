## Question G — Main disadvantage of algebraic errors

Let the algebraic epipolar error for a correspondence \((\mathbf x_1,\mathbf x_2)\) be

\[
e_{\mathrm{alg}}=\mathbf x_2^\top F\mathbf x_1.
\]

This quantity is not a geometric distance. Its main disadvantage is that it is **not measured in pixels and is not invariant to arbitrary scaling or coordinate conventions**.

More precisely:

1. **It depends on the arbitrary scale of \(F\).**  
   The fundamental matrix is defined only up to a nonzero scalar:
   \[
   F\sim \lambda F.
   \]
   Hence
   \[
   \mathbf x_2^\top(\lambda F)\mathbf x_1
   =
   \lambda\,\mathbf x_2^\top F\mathbf x_1,
   \]
   so the algebraic residual can be changed arbitrarily by rescaling \(F\). Therefore its absolute value has no intrinsic geometric meaning unless a normalization constraint is imposed.

2. **It is not a pixel distance.**  
   The true geometric error is the distance of the point to the corresponding epipolar line, for example
   \[
   d(\mathbf x_2,\mathbf l_2)
   =
   \frac{|\mathbf x_2^\top F\mathbf x_1|}
        {\sqrt{(F\mathbf x_1)_1^2+(F\mathbf x_1)_2^2}},
   \qquad
   \mathbf l_2=F\mathbf x_1,
   \]
   or the symmetric/ Sampson approximation. These are measured in pixels and are invariant to the scale of \(F\).

3. **It is biased by the coordinate system.**  
   Algebraic errors depend on the chosen image coordinates and can be dominated by points with large pixel coordinates. Minimizing an algebraic error therefore does not generally minimize the actual reprojection error in the image.

Thus, the main disadvantage is:

\[
\boxed{
\text{Algebraic errors are not geometrically meaningful; they are not true pixel distances and depend on arbitrary scaling/coordinates, whereas geometric errors measure actual image-plane distances and are scale-invariant.}
}
\]

In practice one therefore minimizes a geometric or Sampson error, or uses a normalized algebraic error with appropriate coordinate normalization.
