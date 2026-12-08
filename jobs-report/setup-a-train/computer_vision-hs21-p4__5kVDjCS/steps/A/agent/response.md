

### When the Baseline is Too Small

The depth $Z$ of a 3D point observed in a calibrated stereo pair is computed via triangulation as:
$$Z = \frac{fB}{d}$$
where $f$ is the focal length, $B$ is the baseline, and $d$ is the measured disparity. Disparity is quantized to integer pixels and corrupted by sensor/algorithmic noise ($\Delta d \geq 1$). The depth uncertainty is obtained by differentiating with respect to $d$:
$$\Delta Z \approx \left| \frac{\partial Z}{\partial d} \right| \Delta d = \frac{fB}{d^2} \Delta d.$$
Substituting $d = fB/Z$ yields the explicit depth error dependence:
$$\Delta Z \approx \frac{Z^2}{fB} \Delta d.$$
From this relation, when $B$ is too small:
- **Amplified Depth Noise:** Disparity $d$ becomes very small, causing the relative quantization error $\Delta d/d$ to dominate. The absolute depth uncertainty $\Delta Z$ grows inversely with $B$ and quadratically with range $Z$, severely degrading depth accuracy at medium to long distances.
- **Poor Depth Resolution:** Fine depth variations may fall below the disparity resolution limit ($\sim 1$ pixel), making it impossible to distinguish depth discontinuities or reconstruct thin structures.
- **Weak Triangulation Geometry:** The intersection angle of the two projection rays becomes too shallow, leading to an ill-conditioned triangulation problem where small image measurement errors translate to large 3D errors.

### When the Baseline is Too Large

While a larger baseline reduces $\Delta Z$ theoretically, it introduces severe geometric and algorithmic limitations:
- **Severe Occlusions:** Large parallax causes significant portions of the scene to be visible in one camera but occluded in the other. This violates the one-to-one correspondence assumption fundamental to stereo matching, creating large unmatched regions and false depth estimates at occlusion boundaries.
- **Reduced Field-of-View Overlap:** As $B$ increases, the overlapping region between the two images shrinks. Beyond a critical baseline, little to no common scene area remains, making stereo reconstruction impossible for most of the view.
- **Excessive Disparity Range:** Disparity scales linearly with $B$. Very large disparities exceed practical search window bounds, drastically increase computational complexity, and violate the small-baseline approximations (e.g., planar patch projection, epipolar line alignment) used in most block-matching and global optimization algorithms.
- **Photometric and Viewpoint Inconsistency:** Large baseline pairs observe the scene from significantly different viewpoints, exacerbating lighting changes, specular reflections, shadows, and surface reflectance variations. These violate photometric consistency assumptions (e.g., SAD, NCC, mutual information), increasing matching ambiguities and false positives.

### Summary
The baseline $B$ must be chosen as a geometric and algorithmic trade-off: sufficiently large to provide disparity above the sensor's noise floor for the target depth range, yet small enough to maintain adequate image overlap, minimize occlusions, and satisfy the geometric/photometric assumptions of the chosen matching pipeline.