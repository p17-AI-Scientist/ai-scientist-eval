The user wants me to solve Question B from a Computer Vision exam.

**Question Analysis:**
- Topic: Stereo / MVS.
- Goal: Find the relationship between $\Delta d$ (change in disparity) and $\Delta Z$ (change in depth).
- Hint: Take the derivative of disparity with respect to depth $\frac{\partial d}{\partial Z}$.
- Figure 1 shows the standard stereo geometry:
    - $Z$: Depth (distance from camera plane to the 3D point).
    - $f$: Focal length.
    - $B$: Baseline (distance between the two camera centers).
    - $d$: Disparity (difference in image coordinates of the same point).

**Derivation Steps:**
1.  **Identify the fundamental stereo equation:**
    From similar triangles in the stereo geometry diagram:
    The triangle formed by the baseline $B$ and the point $P$ is similar to the triangle formed by the disparity $d$ and the focal length $f$.
    Wait, let's look at the standard derivation.
    Let the 3D point be $(X, Y, Z)$.
    Left camera center at $(0, 0, 0)$. Right camera center at $(B, 0, 0)$.
    Projection on left image plane: $x_L = f \frac{X}{Z}$.
    Projection on right image plane: $x_R = f \frac{X - B}{Z}$.
    Disparity $d = x_L - x_R = f \frac{X}{Z} - f \frac{X - B}{Z} = f \frac{B}{Z}$.
    So, the fundamental equation is:
    $$d = \frac{fB}{Z}$$

2.  **Calculate the derivative $\frac{\partial d}{\partial Z}$:**
    $$d(Z) = fB \cdot Z^{-1}$$
    $$\frac{\partial d}{\partial Z} = -fB \cdot Z^{-2} = -\frac{fB}{Z^2}$$

3.  **Relate $\Delta d$ and $\Delta Z$:**
    Using the total differential approximation for small changes:
    $$\Delta d \approx \frac{\partial d}{\partial Z} \Delta Z$$
    $$\Delta d \approx -\frac{fB}{Z^2} \Delta Z$$

    Alternatively, the question might just ask for the magnitude or the relationship formula.
    Let's express $\Delta Z$ in terms of $\Delta d$ as well, as that's often what's meant by "relationship between change in disparity and change in depth" in terms of error propagation.
    From $\Delta d = -\frac{fB}{Z^2} \Delta Z$, we have:
    $$\Delta Z \approx -\frac{Z^2}{fB} \Delta d$$

    Let's re-read carefully: "Write down the relationship between $\Delta d$ ... and $\Delta Z$ ... Hint: take the derivative ...".
    So I should start with $d = fB/Z$, differentiate, and write the differential form.

    Let's write out the steps clearly.
    1. Start with the stereo formula: $d = \frac{fB}{Z}$.
    2. Differentiate with respect to $Z$: $\frac{dd}{dZ} = -\frac{fB}{Z^2}$.
    3. Form the differential relationship: $dd = -\frac{fB}{Z^2} dZ$.
    4. Approximate for small changes: $\Delta d \approx -\frac{fB}{Z^2} \Delta Z$.

    This seems sufficient and rigorous.

    Let's double check the figure to ensure standard notation.
    Figure 1 shows $Z$ as depth, $f$ as focal length, $B$ as baseline, $d$ as disparity.
    The triangles shown are the projection geometry.
    The standard similar triangle relation is $\frac{B}{Z} = \frac{d}{f}$.
    Therefore $d = \frac{fB}{Z}$.

    The derivative calculation is straightforward.
    $d = fB Z^{-1}$
    $\frac{dd}{dZ} = -fB Z^{-2} = -\frac{fB}{Z^2}$.

    So the relationship is $\Delta d = -\frac{fB}{Z^2} \Delta Z$.

    I will format this as a Markdown file.

    **Structure of the answer:**
    1. State the fundamental stereo equation derived from similar triangles.
    2. Perform the differentiation as hinted.
    3. Write the final differential relationship.
    4. (Optional but good) Invert it to show depth uncertainty $\Delta Z$ as a function of disparity error $\Delta d$, as this is the practical interpretation. The question asks for relationship between $\Delta d$ and $\Delta Z$, so the direct differential form is the primary answer.

    Let's refine the "rigorous reasoning".
    - Mention similar triangles from Fig 1.
    - State $d = fB/Z$.
    - Apply calculus.
    - Conclude with the formula.

    Final check of the question: "Write down the relationship between $\Delta d$ (change of disparity $d$) and $\Delta Z$ (change of depth $Z$)".
    It doesn't ask for $\Delta Z$ in terms of $\Delta d$ specifically, just the relationship.
    So $\Delta d \approx -\frac{fB}{Z^2} \Delta Z$ is the direct answer.

    I will provide the derivation clearly.

    **Step 1:** From the geometry in Fig. 1 (similar triangles), we have the relationship:
    $$ \frac{d}{f} = \frac{B}{Z} \implies d = \frac{fB}{Z} $$

    **Step 2:** Differentiate $d$ with respect to $Z$:
    $$ \frac{\partial d}{\partial Z} = \frac{\partial}{\partial Z} (fB Z^{-1}) = -fB Z^{-2} = -\frac{fB}{Z^2} $$

    **Step 3:** For small changes, the relationship between the differentials is:
    $$ \Delta d \approx \frac{\partial d}{\partial Z} \Delta Z $$
    $$ \Delta d \approx -\frac{fB}{Z^2} \Delta Z $$

    This looks complete.
