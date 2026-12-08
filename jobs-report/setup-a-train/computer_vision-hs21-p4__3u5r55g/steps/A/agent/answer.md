# Question A — Problems with too large or too small a stereo baseline

Let \(B\) be the baseline, \(f\) the focal length in pixels, \(Z\) the depth, and \(d\) the disparity. For a rectified stereo pair,

\[
d=\frac{fB}{Z}, \qquad Z=\frac{fB}{d}.
\]

Differentiating gives the first-order depth error

\[
\Delta Z \approx \frac{Z^2}{fB}\,\Delta d.
\]

Thus the baseline controls both the conditioning of triangulation and the difficulty of finding correspondences.

## Baseline too small

A small baseline makes matching easier because the two views are similar and disparities are small, but it makes depth estimation poorly conditioned.

- **Small disparities are noise-sensitive.** Since \(d=fB/Z\), a small \(B\) gives small \(d\). Disparity quantization, subpixel interpolation error, and matching noise then dominate. From \(\Delta Z \approx Z^2\Delta d/(fB)\), the resulting depth error is large.
- **Poor depth discrimination.** Different depths produce very similar disparities, so many 3D points are nearly indistinguishable in disparity space. This is especially serious for distant objects, where \(d\to 0\).
- **Ill-conditioned triangulation.** The two viewing rays are nearly parallel, so their intersection is unstable. Small calibration or rectification errors can cause large depth errors.
- **Limited ability to recover fine 3D structure.** Small baseline stereo provides weak geometric information, so metric depth and fine shape are unreliable even if matching succeeds.

In short, a too-small baseline gives easy correspondences but inaccurate and unstable depth.

## Baseline too large

A large baseline improves depth precision for a given disparity error, because \(\Delta Z \propto 1/B\). However, it makes the correspondence problem much harder and can reduce the useful overlap.

- **Large disparity range.** Since \(d=fB/Z\), a large \(B\) produces large disparities, requiring a wider search range. This increases computation and the chance of false matches.
- **More occlusions and missing correspondences.** The two cameras see more different parts of the scene. Points visible in one image may be occluded or outside the field of view in the other, so fewer reliable correspondences exist.
- **Stronger perspective and photometric differences.** The same surface appears with different viewpoint, scale, foreshortening, shading, and specular highlights. This violates the common local-stereo assumption that matching windows look similar.
- **Larger violation of local constancy assumptions.** Large baseline magnifies perspective effects and depth-discontinuity effects, so fixed-size matching windows can mix different surfaces and produce outliers.
- **Risk of insufficient overlap.** If \(B\) is too large relative to the scene depth and camera field of view, the images may overlap only for distant objects, or not at all for near objects. Disparities may even exceed the image width or the chosen search range.
- **Calibration and rectification errors are more visible.** Large-baseline geometry depends strongly on accurate relative pose; errors in calibration or rectification can produce systematic mismatches and depth bias.

In short, a too-large baseline can give precise depth when correspondences are correct, but correspondences become sparse, ambiguous, and outlier-prone.

## Conclusion

The baseline must be chosen as a trade-off:

- **Too small:** stable, easy matching but poorly conditioned triangulation, small disparities, and inaccurate depth, especially at long range.
- **Too large:** better theoretical depth precision but larger disparities, more occlusions, stronger appearance changes, less overlap, and much harder correspondence.

The best baseline depends on the scene depth range: it should be large enough to produce measurable disparities but small enough to preserve overlap and appearance similarity for reliable matching.
