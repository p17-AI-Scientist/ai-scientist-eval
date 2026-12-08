For the standard rectified stereo geometry in Fig. 1, similar triangles give

\[
\frac{d}{f}=\frac{B}{Z},
\]

so the disparity is

\[
d=\frac{fB}{Z}.
\]

Here \(f\) is the focal length in pixels, \(B\) the baseline, \(Z\) the depth, and \(d\) the disparity.

Taking the derivative of \(d\) with respect to \(Z\),

\[
\frac{\partial d}{\partial Z}
=
\frac{\partial}{\partial Z}\left(\frac{fB}{Z}\right)
=
-\frac{fB}{Z^2}.
\]

Therefore, for a small change \(\Delta Z\) in depth, the corresponding change in disparity is approximately

\[
\boxed{
\Delta d \approx \frac{\partial d}{\partial Z}\Delta Z
=
-\frac{fB}{Z^2}\Delta Z
}
\]

or, using \(d=fB/Z\),

\[
\boxed{
\Delta d \approx -\frac{d}{Z}\Delta Z.
}
\]

Equivalently, the magnitude relation is

\[
|\Delta d| \approx \frac{fB}{Z^2}|\Delta Z|.
\]

The negative sign means that disparity **decreases** as depth increases: nearer points have larger disparity, farther points have smaller disparity. For a finite change from \(Z_1\) to \(Z_2\), the exact relation is

\[
\Delta d=d_2-d_1
=
fB\left(\frac{1}{Z_2}-\frac{1}{Z_1}\right).
\]

Thus the linearized relation is

\[
\boxed{
\Delta d \approx -\frac{fB}{Z^2}\Delta Z
}
\]

with the approximation becoming accurate for \(|\Delta Z|\ll Z\).
