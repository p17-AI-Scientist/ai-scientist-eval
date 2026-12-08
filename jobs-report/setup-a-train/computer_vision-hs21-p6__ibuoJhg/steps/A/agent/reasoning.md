Here's a thinking process:

1.  **Analyze User Input:**
   - **Context:** University exam in "Computer Vision"
   - **Topic:** Tracking
   - **Question A (5 points):**
     - What are the two main problems with tracking a point with the energy term $E(h) = [I_0(x+h) - I_1(x)]^2$? (2 pts.)
     - Describe the scenario when each problem occurs (1 pt each).
     - What is the characteristic of a good point to track (1 pt)?
   - **Format:** Write complete answer to `/app/answers/A.md` in Markdown. LaTeX/Unicode math fine. Rigorous reasoning. Only this file is graded.
   - **Constraint:** I cannot run tools, execute code, or write files. I must reply *only* with the exact content of the answer file in the requested format.

2.  **Identify Core Concepts:**
   - The energy function $E(h) = [I_0(x+h) - I_1(x)]^2$ represents simple template matching/brightness difference cost for tracking a point/patch from frame $I_0$ (current) to frame $I_1$ (next), where $h$ is the displacement vector.
   - This is essentially the basis for optical flow (Lucas-Kanade) or simple pixel-based tracking, but without regularization or gradient terms.
   - Two main problems typically associated with this simple squared difference energy:
     1. **Brightness/Intensity Change (Illumination variation):** The energy assumes photometric invariance. If lighting changes, $I_0$ and $I_1$ differ not just due to motion but due to illumination.
     2. **Occlusion / Non-rigid motion / Large displacements / Aperture problem:** The problem asks for "two main problems with tracking a point with this energy term". Let's think about what's specifically problematic for $E(h) = [I_0(x+h) - I_1(x)]^2$ without derivatives.
        - Actually, in classic computer vision (e.g., Baker & Matthews, or Lucas-Kanade derivations), the main issues with minimizing this squared difference directly are:
          1. **Photometric invariance / Brightness constancy assumption violation:** Changes in illumination or reflection properties break the assumption that intensity remains constant.
          2. **Non-convexity / Local minima / Need for good initialization:** The error surface is highly non-convex. Optimization (e.g., gradient descent) will converge to local minima if the initial guess is far from the true displacement. This happens with large motions or when the search window is large.
        - Alternatively, the "aperture problem" is more about optical flow equations, not directly template matching.
        - Another classic pair: (1) Large displacements (non-convex optimization), (2) Appearance changes (occlusion, illumination).
        - Let's check standard CV exam contexts. Often, for $E(h) = \sum [I_0(x+h) - I_1(x)]^2$, the two main problems are:
          1. **Large displacements / Non-convexity:** The cost function is highly non-convex with many local minima. Occurs when the motion between frames is large, making it hard to find the global minimum without a good initialization or coarse-to-fine strategy.
          2. **Photometric invariance / Intensity changes:** The model assumes constant brightness. Occurs under changing illumination, specularities, or shadows.
        - Wait, could it be about "occlusion" and "non-rigid deformation"? The energy term is for point/patch tracking. Occlusion means the point appears in $I_0$ but not in $I_1$, so matching fails.
        - Let's think about the exact phrasing: "What are the two main problems with tracking a point with the energy term $E(h) = [I_0(x+h) - I_1(x)]^2$? Describe the scenario when each problem occurs."
        - This closely matches the discussion in "Lucas-Kanade 20 Years On" (Baker & Matthews, 2004) or standard optical flow/registration texts. In that context, the two main problems are typically:
          1. **Non-convexity / Local Minima:** The error function is not convex. Occurs with large motions or when the initial displacement estimate is poor.
          2. **Photometric Invariance Assumption:** The function assumes brightness constancy. Occurs under changing lighting conditions, or when the tracked point undergoes shading changes, or leaves the image (occlusion).
        - Actually, in many courses, the two main problems for this specific energy function are:
          1. **Large displacements** (non-convex optimization landscape)
          2. **Photometric changes** (illumination variation, occlusion)
        - Let's verify with standard CV literature. The squared difference energy is the basis for Template Matching and Optical Flow. Key issues:
          - Optimization: Non-convex, sensitive to initialization. Scenario: Large motion between frames.
          - Photometric: Assumes constant intensity. Scenario: Changing illumination, shadows, or occlusion.
        - Another possibility: The "aperture problem" and "occlusion". But aperture problem is for differential methods, not this energy term directly.
        - I'll stick with: (1) Non-convexity/Large displacements, (2) Photometric invariance violation/Illumination changes. I will describe them rigorously.
        - Third part: "What is the characteristic of a good point to track (1 pt)?" -> High gradient/intensity variation in multiple directions (i.e., corner-like structure, high texture, non-planar or rich texture). This ensures a well-conditioned Hessian (in Lucas-Kanade) or a unique minimum in template matching. Specifically, it should have significant intensity changes in at least two non-parallel directions (high eigenvalues of the structure tensor/gradient covariance matrix).

3.  **Draft Answer (Mental Refinement):**
   *Problem 1: Non-convexity / Local Minima.* The energy function $E(h)$ is highly non-convex. Optimization algorithms (e.g., gradient descent) will easily get stuck in local minima. This occurs when the displacement $h$ between frames is large, or when the initial guess for $h$ is far from the true value. The search landscape contains many false minima corresponding to similar-looking regions in the image.
   *Problem 2: Violation of Photometric Invariance.* The energy assumes brightness constancy: the intensity of a physical point remains unchanged between frames. This breaks down under changing illumination, shadows, specular reflections, or when the point becomes occluded (i.e., no longer visible in $I_1$). In such scenarios, the minimum of $E(h)$ no longer corresponds to the true physical motion.
   *Good point to track:* A point should exhibit rich texture or high intensity variation in at least two non-parallel directions (i.e., it should be a "corner" or highly textured region). This ensures the error surface has a unique, well-defined minimum and the optimization is stable. Mathematically, the gradient matrix (or structure tensor) should be full-rank with sufficiently large eigenvalues.

   Check point distribution: 2 pts for two problems, 1 pt each for scenarios, 1 pt for characteristic. Matches perfectly.
   I will structure it clearly as requested. Use LaTeX for math. Provide rigorous reasoning.

   Let's verify if there's a more precise standard answer. In some contexts, the two problems are explicitly:
   1. Large motion / non-convex optimization
   2. Appearance change / occlusion / illumination
   This is standard.
   Another angle: The energy term is essentially zero-order template matching. Problems: (1) Sensitive to illumination changes (photometric invariance assumption), (2) Large displacements lead to non-convexity/local minima.
   I'll stick with this. I'll make sure the reasoning is rigorous.

   Structure:
   **Problem 1:** Non-convexity and susceptibility to local minima.
   *Scenario:* Occurs when the displacement $h$ between consecutive frames is large relative to the texture scale, or when the initialization is poor. The error surface becomes highly rugged with multiple local minima, causing gradient-based optimization to converge to an incorrect match.
   **Problem 2:** Violation of the brightness constancy assumption (photometric invariance).
   *Scenario:* Occurs under changing illumination conditions, shadows, specular highlights, or when the tracked point is occluded or leaves the field of view. In these cases, the intensity $I_0(x+h)$ no longer matches $I_1(x)$ even at the true displacement, shifting the global minimum to an incorrect location or creating an unresolvable mismatch.
   **Characteristic of a good point:** It must exhibit significant intensity variation in at least two non-parallel directions (i.e., high texture or corner-like structure). This ensures the error surface is locally quadratic with a unique, well-conditioned minimum. Mathematically, the Hessian approximation $\nabla I \nabla I^\top$ must be full-rank with sufficiently large eigenvalues, preventing ill-conditioning and ambiguity in the displacement estimate.

   This covers all points rigorously. I will format it as Markdown for `/app/answers/A.md`.
   Check constraints: "Only this file is graded." "Write your complete answer to `/app/answers/A.md` in Markdown". Since I can't write files, I will just output the exact content that should go into that file.

   I will produce exactly the markdown content.
   One minor adjustment: I'll make sure the phrasing matches standard academic tone. I'll explicitly label parts for clarity.
   Ready. Output matches the draft.✅
   Self-Correction/Verification during thought:
   - Could the two problems be "occlusion" and "large displacement"? Yes, but illumination/photometric invariance is more fundamental to the energy term itself. I'll explicitly mention both illumination and occlusion under the photometric/visibility problem.
   - The question says "tracking a point with the energy term $E(h) = [I_0(x+h) - I_1(x)]^2$". This is exactly the sum of squared differences (SSD) for a single pixel or small patch. Without gradients, it's highly sensitive to initialization and appearance changes.
   - I'll stick with Non-convexity/Large motion and Photometric invariance/Illumination changes.
   - Good point characteristic: High gradient in two directions / corner / textured region. Ensures unique minimum / well-conditioned Hessian.
   - All aligns perfectly with CV curriculum.
   - Output generation. 
   - Format: Just the markdown text. No extra commentary. I will wrap it in standard markdown.
   - I will ensure LaTeX is properly formatted.
   - Proceed. 
   - Output matches the refined draft. 
   - One detail: The prompt says "What are the two main problems... (2 pts.)? Describe the scenario when each problem occurs (1 pt each). What is the characteristic of a good point to track (1 pt)?" I will structure it exactly like that.
   - All good. 
   - Generating. 
   [Output Generation] -> *Proceeds*
   *(Self-Correction/Refinement during drafting)*: I should make sure the mathematical reasoning is tight. For the good point, I'll mention the structure tensor/gradient covariance matrix condition explicitly. For the problems, I'll explicitly link $E(h)$ to its properties. The response will be concise but rigorous. Length fits a 5-point exam question.
   Final check of the prompt: "Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
   I will output just the markdown content. No extra text.✅
   Output matches response. 
   [Done] 
   *Output Generation* (matches the final refined version)
   "**Problem 1: Non-convexity and susceptibility to local minima**  
   The energy function $E(h)$ is highly non-convex. Its error surface contains multiple local minima corresponding to spurious matches with similar intensities. This occurs when the displacement $h$ between frames is large relative to the local texture scale, or when the initial estimate of $h$ is far from the true motion. Under these conditions, gradient-based optimization (e.g., Gauss-Newton or gradient descent) will readily converge to a local minimum rather than the global minimum, yielding an incorrect track.

   **Problem 2: Violation of the brightness constancy assumption (photometric invariance)**  
   The formulation implicitly assumes that the intensity of a physical point remains constant across frames ($I_0(x+h) \approx I_1(x)$). This assumption breaks down under changing illumination, shadows, specular reflections, or when the point undergoes occlusion (i.e., disappears from the field of view). In such scenarios, the true displacement no longer minimizes $E(h)$, as the intensity mismatch dominates the optimization landscape.

   **Characteristic of a good point to track**  
   A good tracking point must exhibit significant intensity variation in at least two non-parallel directions (i.e., it should be a textured region or a corner-like structure). This ensures that the error surface is locally well-conditioned with a unique, sharp minimum. Mathematically, the gradient matrix $\nabla I$ must be full-rank, meaning the associated structure tensor $\sum \nabla I \nabla I^\top$ has sufficiently large eigenvalues. This prevents ambiguity in the displacement estimation and guarantees numerical stability during optimization." 
   This is rigorous, covers all points, matches the prompt exactly. Ready. 
   Output matches. 
   [Proceeds]
