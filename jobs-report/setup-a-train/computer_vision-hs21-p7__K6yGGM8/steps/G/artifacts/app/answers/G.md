# Question G: Algebraic vs. Geometric Errors

The algebraic error for a correspondence is typically the epipolar residual
\[
e_{\mathrm{alg}}(\mathbf{x}_1,\mathbf{x}_2)
=
\mathbf{x}_2^\top F\mathbf{x}_1.
\]
A common algebraic cost is the sum of squares of such residuals over all correspondences.

The main disadvantage is that this algebraic residual is **not a physically meaningful image-space distance**. In particular:

1. **It is not measured in pixels.** The value \(\mathbf{x}_2^\top F\mathbf{x}_1\) depends on the arbitrary scale of \(F\) and on the coordinate system/intrinsics. Thus it cannot be interpreted directly as the displacement of a point from its epipolar line.

2. **It depends on the scaling of \(F\).** Since \(F\) is homogeneous, replacing \(F\) by \(\lambda F\) multiplies every algebraic residual by \(\lambda\). The minimizer may change under normalization, so the algebraic cost is not invariant in the way a geometric distance is.

3. **It is not the distance to the epipolar line.** The true geometric error would measure, for example, the perpendicular distance from \(\mathbf{x}_2\) to the epipolar line \(F\mathbf{x}_1\), or the distance from \(\mathbf{x}_1\) to \(F^\top\mathbf{x}_2\). The algebraic residual is a weighted version of these distances and is generally smaller or larger depending on the point location and camera calibration.

4. **It can favor badly conditioned solutions.** Because the algebraic error weights different image regions differently, minimizing it can produce an estimate that is not optimal under the assumed pixel-noise model. Geometric errors, by contrast, correspond more directly to the actual reprojection/measurement error in the image.

Therefore, the main disadvantage is:

\[
\boxed{
\text{Algebraic errors are not geometrically meaningful and are not measured in pixels;}
\text{ minimizing them does not generally minimize the true image-space reprojection error.}
}
\]

Geometric errors are preferred in practice because they measure the actual distance between a point and its epipolar line, or the actual reprojection error, in pixel units.
