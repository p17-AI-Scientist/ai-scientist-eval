

### Derivation of the Relationship between $\Delta d$ and $\Delta Z$

**1. Fundamental Stereo Equation**
Based on the geometry shown in Figure 1, the projection of a 3D point onto the image planes forms similar triangles. The ratio of the disparity $d$ to the focal length $f$ is equal to the ratio of the baseline $B$ to the depth $Z$. This yields the standard stereo triangulation equation:
$$ \frac{d}{f} = \frac{B}{Z} \implies d = \frac{fB}{Z} $$
where:
*   $d$ is the disparity,
*   $f$ is the focal length,
*   $B$ is the baseline,
*   $Z$ is the depth.

**2. Differentiation**
To find the relationship between small changes in disparity ($\Delta d$) and depth ($\Delta Z$), we differentiate $d$ with respect to $Z$ as hinted:
$$ \frac{\partial d}{\partial Z} = \frac{\partial}{\partial Z} \left( \frac{fB}{Z} \right) = \frac{\partial}{\partial Z} (fB \cdot Z^{-1}) $$
$$ \frac{\partial d}{\partial Z} = -fB \cdot Z^{-2} = -\frac{fB}{Z^2} $$

**3. Final Relationship**
Using the total differential approximation for small variations, the relationship is:
$$ \Delta d \approx \frac{\partial d}{\partial Z} \Delta Z $$

Substituting the derivative derived above:
$$ \Delta d \approx -\frac{fB}{Z^2} \Delta Z $$

This equation shows that for a fixed depth $Z$ and camera parameters, a change in depth $\Delta Z$ results in a change in disparity $\Delta d$ that is inversely proportional to the square of the depth. Conversely, a fixed disparity measurement error $\Delta d$ leads to a depth error $\Delta Z$ that grows quadratically with depth:
$$ \Delta Z \approx -\frac{Z^2}{fB} \Delta d $$