For the standard rectified stereo setup in Fig. 1, the disparity is related to depth by

\[
d=\frac{fB}{Z},
\]

where \(f\) is the focal length, \(B\) the baseline, and \(Z\) the depth of the point.

Taking the derivative of disparity with respect to depth gives

\[
\frac{\partial d}{\partial Z}
= -\frac{fB}{Z^{2}}
= -\frac{d}{Z}.
\]

Therefore, for a small change \(\Delta Z\) in depth, the corresponding change in disparity is

\[
\Delta d \approx \frac{\partial d}{\partial Z}\,\Delta Z
= -\frac{fB}{Z^{2}}\,\Delta Z
= -\frac{d}{Z}\,\Delta Z.
\]

Equivalently,

\[
\Delta Z \approx -\frac{Z^{2}}{fB}\,\Delta d
= -\frac{Z}{d}\,\Delta d.
\]

In magnitude,

\[
|\Delta Z| \approx \frac{Z^{2}}{fB}\,|\Delta d|.
\]

The negative sign means that increasing the depth \(Z\) decreases the disparity \(d\), while moving the point closer increases the disparity. These relations are first-order approximations valid for small \(\Delta Z\); they show that depth error grows quadratically with depth and is reduced by a larger baseline \(B\) or focal length \(f\).
