

/ app / answers / B.md

Based on the standard stereo geometry shown in Figure 1, the relationship between depth $Z$, baseline $B$, focal length $f$, and disparity $d$ is derived from similar triangles:

$$ Z = \frac{f \cdot B}{d} $$

Solving for disparity $d$:

$$ d = \frac{f \cdot B}{Z} $$

Following the hint, we take the derivative of disparity $d$ with respect to depth $Z$:

$$ \frac{\partial d}{\partial Z} = \frac{\partial}{\partial Z} \left( \frac{f \cdot B}{Z} \right) = - \frac{f \cdot B}{Z^2} $$

The relationship between small changes $\Delta d$ and $\Delta Z$ is given by the linear approximation (differential):

$$ \Delta d \approx \frac{\partial d}{\partial Z} \Delta Z $$

Substituting the derivative calculated above:

$$ \Delta d \approx - \frac{f \cdot B}{Z^2} \Delta Z $$

Alternatively, expressing the change in depth $\Delta Z$ in terms of the change in disparity $\Delta d$:

$$ \Delta Z \approx - \frac{Z^2}{f \cdot B} \Delta d $$