

In stereo vision, the baseline $B$ (distance between the two camera centers) fundamentally governs the measurable disparity $d$ through the triangulation equation $d = \frac{fB}{Z}$, where $f$ is the focal length and $Z$ is the scene depth. Selecting an appropriate baseline requires balancing geometric precision against photometric and visibility constraints.

**Problems when the baseline is too large**
1. **Severe occlusions and visibility loss:** A large viewpoint shift causes parts of the scene visible in one camera to be completely hidden in the other. This violates the completeness assumption of stereo matching and leaves large regions without correspondences.
2. **Photometric and appearance inconsistency:** Large baseline changes induce significant variations in illumination, self-occlusion, and non-Lambertian surface effects (e.g., specular highlights, shadows). These violate the constant brightness/intensity assumption underlying most matching cost functions, leading to erroneous correspondences.
3. **Reduced overlapping field of view:** The two images may share very little common scene content, drastically decreasing the number of reliable features available for triangulation and increasing the reliance on extrapolation.

**Problems when the baseline is too small**
1. **Low disparity magnitude and poor depth precision:** Since $d \propto B$, a small baseline produces very small disparities. Matching noise $\Delta d$ (typically $\sim 0.5\text{--}1$ pixel due to quantization and noise) propagates to depth error via $\Delta Z \approx \frac{Z^2}{fB}\Delta d$. When $B$ is small, $\Delta Z$ becomes excessively large, destroying depth resolution, particularly at moderate to far ranges.
2. **Ill-conditioned triangulation geometry:** The intersection angle between the two projection rays converging on a 3D point becomes very small. This makes triangulation numerically unstable, severely amplifying any minor calibration inaccuracies or sub-pixel matching errors into large 3D position uncertainties.

**Conclusion:** An optimal baseline is chosen such that $B$ is large enough to generate disparities exceeding the matching precision threshold ($d \gtrsim 2\text{--}4$ px) for the target depth range, while remaining small enough to maintain sufficient image overlap and photometric consistency across views.