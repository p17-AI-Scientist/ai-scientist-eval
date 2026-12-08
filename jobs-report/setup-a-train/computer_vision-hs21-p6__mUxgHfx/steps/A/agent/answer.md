For a candidate displacement \(h\), the tracker minimizes

\[
E(h)=\left[I_0(x+h)-I_1(x)\right]^2
\]

(usually summed over a small local window around \(x\)).

1. **Aperture problem / ambiguous displacement.**  
   The energy may be unchanged, or nearly unchanged, for many values of \(h\). This happens when the local image patch has only one-dimensional structure, e.g. the point lies on a straight edge: motion parallel to the edge produces no intensity change, so only the motion component normal to the edge can be recovered. It also happens in nearly flat regions, where any displacement gives almost the same intensity.

2. **Non-convexity and local minima, especially for large displacements.**  
   The squared-difference cost is generally not convex, so local minimization/gradient descent can get stuck in a wrong local minimum rather than finding the true displacement. This occurs when the point moves farther than the scale of the local texture between frames, when the initial guess is poor, or when the texture is repetitive. A related failure is violation of brightness constancy, e.g. from illumination changes or occlusion, which can also make the minimum correspond to the wrong location.

A **good point to track** has strong, distinctive intensity variation in at least two independent directions: it is a corner/blob rather than a straight edge or a flat region. Equivalently, the local structure tensor should have two large eigenvalues, especially a large smallest eigenvalue, so that the displacement is well constrained and the match is unambiguous.
