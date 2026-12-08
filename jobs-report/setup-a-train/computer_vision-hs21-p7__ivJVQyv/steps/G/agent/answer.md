# Question G — Disadvantage of Algebraic Errors compared to Geometric Errors

An **algebraic error** is the residual directly defined by an algebraic constraint, e.g. for a correspondence \(\mathbf{x}_1,\mathbf{x}_2\) and fundamental matrix \(F\),
\[
r_{\text{alg}}=\mathbf{x}_2^\top F\mathbf{x}_1.
\]
A **geometric error** measures a physically meaningful distance in the image, e.g. the perpendicular pixel distance from a point to its corresponding epipolar line:
\[
d(\mathbf{x}_2,F\mathbf{x}_1)
=
\frac{|\mathbf{x}_2^\top F\mathbf{x}_1|}
{\sqrt{(F\mathbf{x}_1)_1^2+(F\mathbf{x}_1)_2^2}},
\]
or symmetrically for both images.

The main disadvantage of algebraic errors is that they are **not geometrically meaningful**. In particular:

1. **They do not correspond to pixel distance.**  
   The value \(\mathbf{x}_2^\top F\mathbf{x}_1\) has no direct interpretation as an image-space error. A small algebraic residual does not necessarily mean a small pixel reprojection error.

2. **They depend on arbitrary scaling and coordinate choices.**  
   The matrix \(F\) is defined only up to scale, and the algebraic residual changes under image scaling or translation. Thus algebraic minimization can be biased by the choice of coordinate system and by the magnitude of the image coordinates.

3. **They do not correctly model image noise.**  
   Geometric errors correspond more closely to the actual measurement noise in pixels. Algebraic errors can weight different correspondences unevenly, so minimizing them may not give the statistically optimal estimate under a realistic noise model.

4. **They are not invariant to similarity transformations of the image.**  
   Resizing or translating the image changes algebraic residuals in a way that does not reflect an actual change in geometric accuracy. Geometric errors, being pixel distances, remain meaningful.

Therefore, the main disadvantage is that **algebraic errors are not physically interpretable and are sensitive to arbitrary normalization/scaling, whereas geometric errors measure actual distances in the image and are therefore preferable for accurate estimation and evaluation.** In practice, one often minimizes the Sampson approximation or the Gold Standard geometric error rather than the raw algebraic residual.
