For the rectified standard stereo setup in Fig. 1, the disparity is
\[
d=\frac{fB}{Z},
\]
where \(f\) is the focal length, \(B\) the baseline, and \(Z\) the depth.

Differentiate with respect to depth:
\[
\frac{\partial d}{\partial Z}
= \frac{\partial}{\partial Z}\left(\frac{fB}{Z}\right)
= -\frac{fB}{Z^2}.
\]

Therefore, for small changes,
\[
\boxed{\Delta d \approx -\frac{fB}{Z^2}\,\Delta Z}
\]
or equivalently, since \(d=fB/Z\),
\[
\boxed{\Delta d \approx -\frac{d}{Z}\,\Delta Z}.
\]

Inverting gives the depth change corresponding to a disparity change:
\[
\boxed{\Delta Z \approx -\frac{Z^2}{fB}\,\Delta d}
\]
or
\[
\boxed{\Delta Z \approx -\frac{Z}{d}\,\Delta d}.
\]

The negative sign expresses the expected inverse relation: as depth \(Z\) increases, disparity \(d\) decreases; an increase in disparity corresponds to a decrease in depth (a nearer point). For depth precision, the magnitude is
\[
|\Delta Z| \approx \frac{Z^2}{fB}|\Delta d|,
\]
so depth error grows quadratically with distance and inversely with the baseline.
