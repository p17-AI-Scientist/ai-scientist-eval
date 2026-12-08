

**Problem 1: Degeneracy (The Aperture Problem)**

*Reasoning:* The energy term $E(h)$ is minimized by aligning pixel intensities between frames. Mathematically, optimization relies on the gradient $\nabla I_0$ to form a well-conditioned structure tensor (Hessian approximation) $\mathbf{H} = \nabla I_0 \nabla I_0^\top$. When the image patch lacks sufficient texture, $\nabla I_0 \approx \mathbf{0}$ or points in a single direction, making $\mathbf{H}$ singular or rank-deficient. Consequently, the energy landscape becomes flat in certain directions of $h$, rendering the optimization ill-posed with infinitely many equally optimal displacements.

*Scenario:* This occurs when tracking a point located on a homogeneous region (e.g., a blank wall, sky, or uniformly lit surface) or strictly along a straight edge. The tracker cannot uniquely determine the true motion direction or magnitude because the intensity difference remains nearly constant for a range of displacements along the edge or within the uniform patch.

---

**Problem 2: Photometric Inconsistency (Violation of Brightness Constancy)**

*Reasoning:* The formulation explicitly assumes strict brightness constancy, i.e., $I_0(x+h) \equiv I_1(x)$ for the true geometric displacement $h$. This is a strong and often violated assumption. When pixel intensities change due to factors unrelated to rigid translation, the energy minimum shifts away from the true $h$. The gradient of $E(h)$ becomes biased, causing optimization algorithms to converge to an incorrect displacement, leading to systematic drift or complete tracking failure.

*Scenario:* This occurs when the tracked point moves under changing illumination (e.g., entering/exit shadows, camera exposure adjustments), undergoes non-rigid deformation (e.g., facial expressions, elastic deformation), or experiences partial occlusion. In these cases, the pixel difference $[I_0(x+h) - I_1(x)]^2$ no longer purely reflects geometric motion, breaking the energy minimization objective.

---

**Characteristic of a Good Point to Track**

A good tracking point must exhibit **high spatial intensity variation with non-collinear gradient directions** (typically a corner or a richly textured region). Mathematically, the structure tensor $\mathbf{H} = \sum \nabla I \nabla I^\top$ must be well-conditioned, meaning both of its eigenvalues are significantly non-zero. This ensures: (1) a unique, sharp global minimum in the energy landscape, eliminating the aperture problem; (2) sufficient and stable gradient information for reliable optimization; and (3) higher likelihood of photometric consistency over the tracking interval, as textured regions are less sensitive to minor radiometric variations compared to uniform surfaces.