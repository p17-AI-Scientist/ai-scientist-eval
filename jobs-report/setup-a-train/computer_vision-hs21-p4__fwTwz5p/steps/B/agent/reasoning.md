The user wants me to answer Question B from a Computer Vision exam.

**1. Analyze the input:**
*   **Topic:** Stereo / MVS.
*   **Question:** Derive the relationship between $\Delta d$ (change in disparity) and $\Delta Z$ (change in depth) for a standard stereo setup.
*   **Hint:** Take the derivative of disparity with respect to depth $\frac{\partial d}{\partial Z}$.
*   **Figure:** Figure 1 shows the geometry.
    *   $Z$: Depth (distance from camera plane to the point).
    *   $f$: Focal length.
    *   $B$: Baseline (distance between the two camera centers).
    *   $d$: Disparity (shift in image coordinates).
*   **Output format:** Markdown file at `/app/answers/B.md`.

**2. Formulate the physics/geometry:**
*   The fundamental equation of stereo vision relates depth $Z$, baseline $B$, focal length $f$, and disparity $d$.
*   Looking at similar triangles in the provided figure (or standard pinhole camera model):
    *   Triangle 1: Formed by the baseline $B$ and the point in space at depth $Z$. Height is $Z$, base is $B$.
    *   Triangle 2: Formed by the optical axis and the image plane. Actually, let's look at the similar triangles formed by the projection.
    *   Consider the triangle formed by the two camera centers and the 3D point. The height is $Z$ and the base is $B$.
    *   Consider the similar triangle formed at the image plane. The height is the focal length $f$. The base is the disparity $d$.
    *   Wait, let's look at the standard derivation.
    *   Let the 3D point be $P = (X, Y, Z)$.
    *   Left camera center at $(0, 0, 0)$. Image point $x_L = f \frac{X}{Z}$.
    *   Right camera center at $(B, 0, 0)$. Image point $x_R = f \frac{X-B}{Z}$.
    *   Disparity $d = x_L - x_R = f \frac{X}{Z} - f \frac{X-B}{Z} = f \frac{B}{Z}$.
    *   So, $d = \frac{fB}{Z}$.

**3. Perform the differentiation as requested:**
*   Equation: $d = \frac{fB}{Z} = fB Z^{-1}$.
*   Differentiate with respect to $Z$:
    $$ \frac{\partial d}{\partial Z} = fB (-1) Z^{-2} = -\frac{fB}{Z^2} $$
*   The question asks for the relationship between $\Delta d$ and $\Delta Z$. This implies a differential relationship or an approximation for small changes.
    $$ \Delta d \approx \frac{\partial d}{\partial Z} \Delta Z $$
    $$ \Delta d \approx -\frac{fB}{Z^2} \Delta Z $$
*   Alternatively, express $\Delta Z$ in terms of $\Delta d$:
    $$ \Delta Z \approx -\frac{Z^2}{fB} \Delta d $$
    Since $d = fB/Z$, we can substitute $fB = dZ$.
    $$ \Delta Z \approx -\frac{Z^2}{dZ} \Delta d = -\frac{Z}{d} \Delta d $$
    Or usually, we care about the magnitude of the error.
    $$ |\Delta Z| = \frac{Z^2}{fB} |\Delta d| $$

**4. Structure the answer:**
*   Start with the fundamental stereo equation relating $d, Z, f, B$.
*   Show the derivative calculation clearly as hinted.
*   State the final relationship between the differentials $\Delta d$ and $\Delta Z$.
*   Explain the negative sign (inverse relationship: as depth increases, disparity decreases).
*   Discuss the magnitude implication (depth error grows quadratically with depth $Z$).

**Drafting the content:**
*   **Step 1:** Define the standard stereo equation derived from similar triangles.
    $$ d = \frac{fB}{Z} $$
*   **Step 2:** Differentiate with respect to $Z$.
    $$ \frac{\partial d}{\partial Z} = \frac{\partial}{\partial Z} \left( \frac{fB}{Z} \right) = -\frac{fB}{Z^2} $$
*   **Step 3:** Relate the changes.
    $$ \Delta d \approx -\frac{fB}{Z^2} \Delta Z $$
*   **Step 4:** Rearrange to solve for $\Delta Z$ (often more useful for depth accuracy analysis).
    $$ \Delta Z \approx -\frac{Z^2}{fB} \Delta d $$
    Substitute $fB = dZ$:
    $$ \Delta Z \approx -\frac{Z}{d} \Delta d $$

The prompt asks for "the relationship between $\Delta d$ and $\Delta Z$". I will provide the differential form derived directly.

**Refining the explanation:**
*   State the formula $d = \frac{fB}{Z}$.
*   Apply the derivative hint.
*   Result: $\Delta d \approx -\frac{fB}{Z^2} \Delta Z$.
*   Also useful: $\Delta Z \approx -\frac{Z^2}{fB} \Delta d$.
*   Mention that $\Delta d$ is usually small integer pixel errors (e.g., 0.5 pixels), while $\Delta Z$ represents the depth uncertainty. The quadratic term $Z^2$ shows that depth accuracy degrades rapidly for far objects.

**Final check of the question:** "Write down the relationship between $\Delta d$ ... and $\Delta Z$".
I will provide the equation connecting them.

$$ \Delta d = -\frac{fB}{Z^2} \Delta Z $$

Or perhaps solving for $\Delta Z$ is better? "Relationship between A and B" is symmetric. I'll provide both forms to be safe and rigorous.

Let's write it out.

**Answer B.md:**
Based on the standard pinhole camera model and similar triangles shown in Figure 1, the relationship between disparity $d$, baseline $B$, focal length $f$, and depth $Z$ is:
$$ d = \frac{fB}{Z} $$

To find the relationship between the changes $\Delta d$ and $\Delta Z$, we take the derivative of $d$ with respect to $Z$:
$$ \frac{\partial d}{\partial Z} = \frac{\partial}{\partial Z} \left( fB Z^{-1} \right) = -fB Z^{-2} = -\frac{fB}{Z^2} $$

Using the differential approximation $\Delta d \approx \frac{\partial d}{\partial Z} \Delta Z$, we get:
$$ \Delta d \approx -\frac{fB}{Z^2} \Delta Z $$

Alternatively, solving for the change in depth $\Delta Z$:
$$ \Delta Z \approx -\frac{Z^2}{fB} \Delta d $$

Substituting $fB = dZ$ into the equation for $\Delta Z$, we can also express it as:
$$ \Delta Z \approx -\frac{Z}{d} \Delta d $$

**Key implications:**
1.  **Inverse Relationship:** The negative sign indicates that as depth $Z$ increases, disparity $d$ decreases.
2.  **Depth Sensitivity:** The term $\frac{Z^2}{fB}$ indicates that the depth error $\Delta Z$ grows quadratically with distance $Z$. This means stereo vision is very accurate for close objects but loses precision rapidly for distant objects.
3.  **Discrete Pixel Error:** Since matching algorithms typically have a precision limited to a fraction of a pixel (e.g., $\Delta d \approx 0.5$ px), the resulting depth error is determined by the scale factor $\frac{Z^2}{fB}$.

This looks complete and rigorous.

One final check on the figure labels.
$Z$ is depth.
$f$ is focal length.
$B$ is baseline.
$d$ is disparity.
The equation $d = fB/Z$ is standard.
The derivative is correct.
The approximation is standard for small changes.

I will formulate the final output now.
