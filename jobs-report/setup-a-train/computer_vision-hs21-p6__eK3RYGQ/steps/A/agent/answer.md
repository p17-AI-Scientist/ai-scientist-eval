### Question A

The cost
\[
E(h)=\bigl[I_0(x+h)-I_1(x)\bigr]^2
\]
is a one-point sum-of-squared-differences / brightness-constancy matching term. Its two main problems are:

1. **Aperture problem / motion ambiguity.**  
   A single point does not observe enough local image structure to determine the full 2D displacement. If the local neighborhood is edge-like or nearly uniform, translations along the edge or along an iso-intensity contour leave the intensity almost unchanged, so \(E(h)\) has a flat valley and many \(h\) are nearly equally good. This occurs when the point lies on a straight edge, a line, or a textureless region; then only the motion component normal to the edge is observable.

2. **Non-convexity and wrong local minima.**  
   The energy is nonlinear and can have multiple minima. If the displacement is large compared with the basin of attraction of the initialization (fast motion, low frame rate), or if the texture is repetitive/ambiguous, local minimization can lock onto the wrong match. This occurs for large inter-frame motion or periodic patterns such as repeated windows or checkerboards. Over long sequences, small matching errors can also accumulate as drift.

A **good point to track** is therefore a distinctive, highly textured point—ideally a corner with intensity gradients in two independent directions. Equivalently, the local structure tensor should have two sufficiently large eigenvalues, so the SSD cost has a sharp, well-localized minimum and both components of \(h\) are observable. Points on edges or in uniform regions are poor choices.  

*(Occlusion or illumination change can also violate brightness constancy, but the feature-selection criterion above addresses the geometric ambiguity.)*
