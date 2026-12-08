For a rectified stereo pair, depth is
\[
Z=\frac{fB}{d},
\]
where \(f\) is focal length, \(B\) is baseline, and \(d\) is disparity. Hence the depth sensitivity is
\[
\left|\frac{\partial Z}{\partial d}\right|=\frac{fB}{d^2}=\frac{Z^2}{fB}.
\]

**Baseline too small:**  
- The triangulation angle is small, so the disparity \(d=fB/Z\) is small.  
- Small disparities are dominated by pixel quantization and matching noise, giving poor depth precision; from the formula above, depth error grows as \(1/B\).  
- The stereo problem is ill-conditioned for distant objects: a small error in disparity causes a large relative depth error.  
- Matching may be easier locally, but the resulting depth map is unreliable/noisy unless subpixel matching and very accurate calibration are used.

**Baseline too large:**  
- The viewpoint change is large, so corresponding points have large disparities and a much larger disparity search range, increasing ambiguity and computation.  
- Occlusions and disocclusions increase: parts of the scene visible in one camera may not be visible in the other, so no correspondence exists.  
- The brightness-constancy and local-window assumptions are more strongly violated due to perspective distortion, specularities, shading changes, and scale changes.  
- Calibration errors and lens distortion have a larger effect, and the overlap between the two views may decrease; repetitive textures can also cause false matches over the larger search range.

Thus there is a trade-off: a small baseline makes matching easier but depth inaccurate; a large baseline improves depth precision but makes reliable correspondence and calibration much harder.
