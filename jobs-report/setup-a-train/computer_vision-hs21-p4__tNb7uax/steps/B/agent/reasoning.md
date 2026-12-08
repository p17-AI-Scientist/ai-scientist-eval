The user wants me to answer Question B from a Computer Vision exam.

**Question:** Write down the relationship between $\Delta d$ (change of disparity $d$) and $\Delta Z$ (change of depth $Z$) for the standard stereo setup shown in Fig. 1.
**Hint:** Take the derivative of disparity with respect to the depth $\frac{\partial d}{\partial Z}$.

**1. Recall the standard stereo geometry formula:**
From the similar triangles in the provided image (Figure 1), the relationship between depth $Z$, baseline $B$, focal length $f$, and disparity $d$ is:
$$ Z = \frac{f \cdot B}{d} $$

Alternatively, solving for $d$:
$$ d = \frac{f \cdot B}{Z} $$

**2. Follow the hint:**
The hint asks to take the derivative of disparity $d$ with respect to depth $Z$.
Let's differentiate $d = f \cdot B \cdot Z^{-1}$ with respect to $Z$.
$$ \frac{\partial d}{\partial Z} = \frac{\partial}{\partial Z} \left( \frac{f \cdot B}{Z} \right) $$
$$ \frac{\partial d}{\partial Z} = f \cdot B \cdot (-1) \cdot Z^{-2} $$
$$ \frac{\partial d}{\partial Z} = -\frac{f \cdot B}{Z^2} $$

**3. Relate differentials:**
The relationship between small changes $\Delta d$ and $\Delta Z$ is given by the differential:
$$ \Delta d \approx \frac{\partial d}{\partial Z} \Delta Z $$

Substitute the derivative we found:
$$ \Delta d \approx -\frac{f \cdot B}{Z^2} \Delta Z $$

**4. Check if the question asks for $\Delta Z$ in terms of $\Delta d$ or vice versa.**
"Write down the relationship between $\Delta d$ ... and $\Delta Z$".
Usually, in this context, we are interested in how depth error $\Delta Z$ depends on disparity error $\Delta d$.
Let's invert the relationship.
$$ \Delta Z \approx \frac{1}{\frac{\partial d}{\partial Z}} \Delta d $$
$$ \Delta Z \approx -\frac{Z^2}{f \cdot B} \Delta d $$

Let's look at the wording again. "Write down the relationship between $\Delta d$ and $\Delta Z$".
It's safest to provide the derivative expression and then the linear approximation for both directions, or just the derivative expression as requested by the hint. The hint specifically says "take the derivative of disparity with respect to the depth". So the core of the answer should be that derivative. Then express the relationship.

Let's write down the steps clearly.
Step 1: State the fundamental stereo equation relating $Z$ and $d$.
Step 2: Differentiate $d$ with respect to $Z$.
Step 3: State the linear approximation relating the changes.

Equation: $d = \frac{f B}{Z}$
Derivative: $\frac{dd}{dZ} = -\frac{f B}{Z^2}$
Relationship: $\Delta d \approx -\frac{f B}{Z^2} \Delta Z$

Alternatively, solving for $\Delta Z$:
$\Delta Z \approx -\frac{Z^2}{f B} \Delta d$

Both are valid "relationships". I will provide the derivation as requested by the hint and the final linear relationship.

**Drafting the response:**
1.  Start with the standard stereo formula derived from similar triangles in Fig 1:
    $$ d = \frac{f \cdot B}{Z} $$
2.  Differentiate $d$ with respect to $Z$:
    $$ \frac{\partial d}{\partial Z} = \frac{\partial}{\partial Z} \left( \frac{f \cdot B}{Z} \right) = - \frac{f \cdot B}{Z^2} $$
3.  Using the total differential approximation for small changes:
    $$ \Delta d \approx \frac{\partial d}{\partial Z} \Delta Z = - \frac{f \cdot B}{Z^2} \Delta Z $$
4.  Alternatively, express $\Delta Z$ in terms of $\Delta d$:
    $$ \Delta Z \approx - \frac{Z^2}{f \cdot B} \Delta d $$

The question asks for "the relationship". I will present the derivative and the resulting linear approximation.

Let's double check the hint. "Hint: take the derivative of disparity with respect to the depth $\frac{\partial d}{\partial Z}$."
This implies the answer should explicitly show this derivative.

Final structure:
- State formula $d = fB/Z$.
- Compute derivative.
- State relationship $\Delta d \approx (\partial d / \partial Z) \Delta Z$.
- Substitute and simplify.
- Maybe mention the inverse relationship as it's physically more relevant (depth error from disparity error).

Let's stick to the direct interpretation.
Relationship: $\Delta d \approx -\frac{f B}{Z^2} \Delta Z$.
Or $\Delta Z \approx -\frac{Z^2}{f B} \Delta d$.

I will provide the derivation clearly.

$$ d = \frac{f B}{Z} $$
$$ \frac{\partial d}{\partial Z} = -\frac{f B}{Z^2} $$
$$ \Delta d \approx -\frac{f B}{Z^2} \Delta Z $$

This seems complete and rigorous enough for 2 points.

Wait, looking at the previous question (Question A), it asks about problems with baseline.
This question is B.
Okay, proceeding with the solution for B.

One detail: The prompt asks to write the answer to `/app/answers/B.md`.
The output format should be Markdown.

Content:
From the geometry in Figure 1, we have the standard stereo equation relating depth $Z$, baseline $B$, focal length $f$, and disparity $d$:
$$ Z = \frac{f B}{d} \implies d = \frac{f B}{Z} $$

Following the hint, we take the partial derivative of disparity $d$ with respect to depth $Z$:
$$ \frac{\partial d}{\partial Z} = \frac{\partial}{\partial Z} \left( \frac{f B}{Z} \right) = f B \frac{d}{dZ}(Z^{-1}) = -f B Z^{-2} = -\frac{f B}{Z^2} $$

The relationship between small changes $\Delta d$ and $\Delta Z$ is given by the linear approximation:
$$ \Delta d \approx \frac{\partial d}{\partial Z} \Delta Z $$
Substituting the derivative:
$$ \Delta d \approx -\frac{f B}{Z^2} \Delta Z $$

Conversely, the relationship for depth change is:
$$ \Delta Z \approx -\frac{Z^2}{f B} \Delta d $$

I will present the derivative and the final linear relationship. The prompt asks for "the relationship", so providing the differential form is the most rigorous answer.

Let's refine the text to be "exam-like".
"Based on similar triangles..."
"Differentiating..."
"Thus, the relationship is..."

Final check of the question: "Write down the relationship between $\Delta d$ ... and $\Delta Z$".
The derivative is the key step.

The solution is straightforward.
$d = fB/Z$
$dd/dZ = -fB/Z^2$
$\Delta d = (-fB/Z^2) \Delta Z$

Or
$\Delta Z = (-Z^2/fB) \Delta d$

I will write both forms to be safe, focusing on the derivative as requested.

One small thing: Is it partial derivative or total? Since $f$ and $B$ are constants for a stereo rig, it's effectively a total derivative with respect to $Z$, but $\partial$ notation is standard in this context to distinguish variables. The hint uses $\partial$, so I will use $\partial$.

The image shows $Z$ is depth, $f$ is focal length, $B$ is baseline, $d$ is disparity.
Formula is correct.
Derivative is correct.
Linear approximation is correct.

I'm ready to write the answer.
