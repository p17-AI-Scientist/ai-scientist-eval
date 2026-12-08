

Based on the standard pinhole camera model and the geometry shown in Figure 1, the relationship between disparity $d$, baseline $B$, focal length $f$, and depth $Z$ is governed by the similar triangles formed by the optical centers and the image plane:

$$ d = \frac{fB}{Z} $$

To find the relationship between the infinitesimal changes $\Delta d$ and $\Delta Z$, we follow the hint and take the derivative of the disparity equation with respect to the depth $Z$:

$$ \frac{\partial d}{\partial Z} = \frac{\partial}{\partial Z} \left( \frac{fB}{Z} \right) = \frac{\partial}{\partial Z} (fB Z^{-1}) = -fB Z^{-2} = -\frac{fB}{Z^2} $$

Using the total differential approximation $\Delta d \approx \frac{\partial d}{\partial Z} \Delta Z$, the relationship is:

$$ \Delta d \approx -\frac{fB}{Z^2} \Delta Z $$

Conversely, expressing the change in depth $\Delta Z$ as a function of the change in disparity $\Delta d$:

$$ \Delta Z \approx -\frac{Z^2}{fB} \Delta d $$

**Interpretation:**
1.  **Inverse Relationship:** The negative sign indicates that disparity and depth are inversely related; as an object moves further away ($Z$ increases), its disparity ($d$) decreases.
2.  **Quadratic Depth Error:** The magnitude of the depth error $|\Delta Z|$ is proportional to $Z^2$. This implies that depth accuracy degrades quadratically with distance. A fixed disparity error (e.g., $\Delta d = 0.5$ pixels due to quantization or noise) results in a much larger depth error for distant objects than for close objects.
3.  **Baseline Dependence:** Increasing the baseline $B$ linearly reduces the depth error $\Delta Z$, highlighting the trade-off discussed in Question A.