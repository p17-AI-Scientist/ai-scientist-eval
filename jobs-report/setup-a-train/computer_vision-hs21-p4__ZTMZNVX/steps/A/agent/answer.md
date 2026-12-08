For a rectified stereo pair with focal length \(f\) (in pixels) and baseline \(b\), the disparity of a point at depth \(Z\) is

\[
d=\frac{fb}{Z},
\qquad
Z=\frac{fb}{d}.
\]

Thus the baseline controls both the available disparity signal and the difficulty of matching.

**Baseline too small.**
- The disparity \(d\) is small for all but very close objects, so depth is poorly conditioned. A disparity error \(\sigma_d\) produces a depth error
  \[
  \sigma_Z \approx \left|\frac{dZ}{dd}\right|\sigma_d
  =\frac{Z^2}{fb}\sigma_d.
  \]
  For small \(b\), this error is large. Pixel quantization, subpixel interpolation error, calibration error, and image noise therefore cause large depth errors.
- The triangulation angle is small, so stereo gives weak parallax and poor depth resolution. Different depths may map to nearly the same disparity.
- Matching may be easier because the two views look similar, but the small disparity makes it hard to obtain precise depth; in the limit \(b\to 0\), stereo degenerates to monocular vision.

**Baseline too large.**
- The disparity can become very large, possibly exceeding the search range or image overlap, and the computational cost of dense matching increases.
- The two views differ more strongly: perspective distortion, foreshortening, shading, specular/view-dependent effects, and non-Lambertian appearance make photometric matching unreliable.
- Occlusions and disocclusions increase: a large baseline means fewer scene points are visible in both images, and surfaces hidden in one view may appear in the other.
- Calibration and rectification errors are more harmful, since a small angular error corresponds to a larger disparity/depth inconsistency at large \(b\). Large baselines also make matching ambiguous in repetitive or low-texture regions when the disparity search range is wide.
- If correspondences are correct, depth precision improves because \(d\) is larger; the problem is obtaining reliable correspondences and handling large disparities/occlusions.

In short: a **small baseline** gives easy but weak matching and poor depth precision; a **large baseline** gives strong depth signal but harder matching due to large disparities, appearance changes, and occlusions. The baseline must be chosen as a trade-off between depth accuracy and reliable correspondence.
