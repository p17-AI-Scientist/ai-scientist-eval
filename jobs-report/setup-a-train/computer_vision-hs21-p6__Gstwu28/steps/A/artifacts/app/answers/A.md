The tracking problem is to estimate the displacement \(h\) that minimizes

\[
E(h)=[I_0(x+h)-I_1(x)]^2.
\]

The two main problems are:

1. **Aperture problem / motion ambiguity.**  
   For a point on a straight edge or in a nearly homogeneous region, the image intensity changes in only one direction, or not at all. Thus the energy is (nearly) constant for shifts along the edge, so the tangential component of motion is unobservable. Equivalently, the Hessian/structure tensor
   \[
   H=\sum_{\text{patch}} \nabla I \nabla I^T
   \]
   is singular or ill-conditioned. This occurs when the tracked point lies on an edge or in a textureless area.

2. **Local minima / large-displacement failure.**  
   The energy \(E(h)\) is generally non-convex. Gradient-based or linearized matching assumes the displacement is small, since it uses a local approximation of \(I_0(x+h)\). If the object moves too far between frames, or if the image has repetitive texture, the minimization can get stuck in a wrong local minimum or fail to find the correct correspondence. This occurs for large inter-frame motion or ambiguous repeated patterns.

A good point to track is therefore a **corner-like, textured point**: its local neighborhood has significant intensity variation in two independent directions, so the structure tensor has two large eigenvalues. Such a point gives a distinctive and well-conditioned match, unlike a point on an edge or in a uniform region.
