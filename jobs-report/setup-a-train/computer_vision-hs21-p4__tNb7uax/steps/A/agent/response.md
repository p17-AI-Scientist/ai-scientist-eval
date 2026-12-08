

# Question A: Stereo Baseline Problems

In stereo vision, the baseline $B$ is the distance between the optical centers of the two cameras. The depth $Z$ of a 3D point is recovered via triangulation based on the disparity $d$ (the horizontal pixel shift between corresponding points) using the standard formula:

$$ Z = \frac{f \cdot B}{d} $$

where $f$ is the camera focal length. Selecting the baseline involves a critical trade-off between depth precision and the availability of matching features.

## 1. Problems when the baseline is too small

The primary problem with a small baseline is **high depth uncertainty** and **poor depth resolution**, particularly for distant objects.

### Reasoning
1. **Small Disparities:** Since disparity is directly proportional to the baseline ($d = \frac{f \cdot B}{Z}$), a small baseline results in very small disparity values for a given depth $Z$.
2. **Error Propagation:** The accuracy of depth estimation depends heavily on the ability to measure disparity precisely. The error in depth $\Delta Z$ resulting from a disparity error $\Delta d$ (limited by sensor resolution and matching accuracy, e.g., 0.5 pixels) is derived by differentiating the depth equation with respect to $d$:
   $$ \Delta Z \approx \left| \frac{\partial Z}{\partial d} \right| \Delta d = \frac{f \cdot B}{d^2} \Delta d $$
   Substituting $d = \frac{f \cdot B}{Z}$ into the equation, we obtain the depth error in terms of depth:
   $$ \Delta Z \approx \frac{Z^2}{f \cdot B} \Delta d $$
   This demonstrates that the depth error is inversely proportional to the baseline $B$. As $B$ becomes very small, the amplification factor $\frac{Z^2}{f \cdot B}$ becomes extremely large.
3. **Conclusion:** Even a sub-pixel error in disparity estimation leads to a massive, unacceptable error in the calculated depth $Z$. Consequently, stereo systems with small baselines cannot accurately reconstruct the 3D structure of far-away objects.

## 2. Problems when the baseline is too large

The primary problems with a large baseline are **reduced image overlap** and **severe occlusions**, which make correspondence matching difficult or impossible in many regions.

### Reasoning
1. **Reduced Overlap:** A large baseline implies a significant physical separation between camera viewpoints. This causes the fields of view of the two cameras to diverge, significantly reducing the common overlap area. Features that are visible in one image may be completely outside the frame of the other.
2. **Occlusions:** Large baseline parallax causes significant viewpoint changes. Objects close to the cameras can occlude background regions that are visible in one view but not the other. These occluded areas result in missing depth data and violate the uniqueness and ordering constraints typically used in stereo matching algorithms.
3. **Appearance Changes:** The large change in viewpoint can lead to significant changes in lighting, self-occlusion, and texture appearance between the left and right images. This makes standard photometric matching costs (like Sum of Absolute Differences or Normalized Cross-Correlation) unreliable.
4. **Epipolar Geometry Constraints:** The epipoles move inward towards the center of the image plane. The disparity range required for matching increases dramatically across the image. This makes the search space for correspondences computationally expensive and prone to false matches due to the vast geometric distortion between views.

## Summary

- **Baseline too small:** Low disparity $\implies$ High depth error $\Delta Z$, poor resolution for far objects.
- **Baseline too large:** Low overlap / high occlusion $\implies$ Missing correspondences, reduced reconstruction coverage, and appearance inconsistencies.