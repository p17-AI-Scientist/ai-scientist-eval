Here's a thinking process:

1.  **Analyze User Input:**
   - **Context:** University "Computer Vision" exam
   - **Topic:** Tracking (20 points total, but only Question A is provided here)
   - **Question A (5 points):**
     - Two main problems with tracking a point using energy term $E(h) = [I_0(x+h) - I_1(x)]^2$ (2 pts)
     - Describe scenario when each problem occurs (1 pt each)
     - Characteristic of a good point to track (1 pt)
   - **Format:** Markdown file at `/app/answers/A.md`
   - **Requirements:** Rigorous reasoning, only this file is graded, exact content required.

2.  **Deconstruct Question A:**
   - Energy term: $E(h) = [I_0(x+h) - I_1(x)]^2$
   - This is a simple template matching/tracking energy function where $I_0$ is the reference frame (or current frame), $I_1$ is the target frame (or next frame), $x$ is the initial position, and $h$ is the displacement/translation.
   - Wait, typically tracking formulations use optical flow or template matching. This looks like a simple pixel difference minimization over a translation $h$.
   - What are the main problems with this formulation?
     - **Aperture Problem / Lack of Uniqueness / Ambiguity:** If the patch has uniform intensity or edges aligned in one direction, many displacements $h$ yield the same energy. The energy landscape is flat in certain directions.
     - **Occlusion / Appearance Change / Illumination Change:** The assumption $I_0(x+h) \approx I_1(x)$ assumes photometric consistency. Changes in illumination, scale, rotation, or occlusion violate this, causing tracking failure.
     - **Local Minima / Non-convexity:** The energy function is highly non-convex due to periodic/repetitive textures, making optimization prone to local minima.
     - Let's pick the two most standard/expected answers for this specific formulation in a CV exam context:
       1. **Aperture Problem / Ambiguity (Ill-posedness):** Occurs when the image patch has uniform intensity or straight edges. Many displacements yield near-zero or identical error.
       2. **Non-convexity / Local Minima (or Occlusion/Appearance Change):** Given the simple pixel-difference formulation, non-convexity is a major optimization issue. Alternatively, photometric inconsistency (illumination changes, non-rigid motion) is a strong candidate. I'll go with **Photometric Inconsistency / Appearance Change** and **Aperture Problem / Ambiguity** (or **Local Minima**). Actually, standard tracking literature (e.g., Lucas-Kanade, template matching) highlights:
          - *Aperture problem / Lack of gradient information* (flat directions in parameter space)
          - *Non-convexity / Local minima* (due to repetitive textures or large displacements)
          - *Violation of brightness constancy assumption* (illumination changes, occlusions)
       Let's stick to the two most fundamental mathematical/cv problems with $E(h)$:
       1. **Ill-posedness / Ambiguity (Aperture Problem):** Occurs when the image patch is homogeneous (constant intensity) or has a straight edge. In these cases, the gradient is zero or degenerate, and any displacement along/within the edge yields similar energy, making it impossible to uniquely determine $h$.
       2. **Non-convexity / Local Minima (or Large Displacement / Occlusion):** The squared difference energy is highly non-convex, especially with repetitive textures or when the initial guess is far from the true motion. Optimization algorithms (like gradient descent) can converge to incorrect local minima rather than the global minimum.
       Wait, the prompt says "two main problems with tracking a point with the energy term...". This formulation is basically brute-force template matching or pixel-wise photometric error. The classic problems are:
       - **Violation of brightness constancy** (illumination changes, non-rigid deformation, occlusion)
       - **Aperture problem / Degenerate gradients** (uniform regions, edges)
       Actually, in many CV courses, the two main problems for this specific simple energy are:
       1. **Large displacement / Non-convexity:** The function is non-convex; optimization requires good initialization or multi-resolution pyramids.
       2. **Photometric invariance / Illumination changes:** The energy assumes exact pixel intensity match.
       Let's think about standard exam answers for this. The energy $E(h) = \sum [I_0(x+h) - I_1(x)]^2$ is the sum of squared differences (SSD). Common issues:
       - **Sensitivity to illumination changes / photometric variation:** Scenario: Lighting changes between frames.
       - **Aperture problem / Ambiguity in low-texture regions:** Scenario: Tracking a point on a blank wall or along a straight edge.
       - **Local minima due to repetitive textures:** Scenario: Tracking on a brick wall or regular pattern.
       I will explicitly state two problems, give scenarios, and describe good point characteristics (high gradient/texture/variance).
       Let's formulate rigorously:
       Problem 1: **Aperture Problem / Degenerate Optimization Landscape (Lack of Uniqueness)**
       Scenario: Occurs when the image patch around $x$ has uniform intensity (constant region) or contains a single straight edge. In such cases, the energy landscape is flat along certain directions of $h$, leading to a degenerate Hessian (or zero gradient) and multiple equally optimal displacements.
       Problem 2: **Photometric Inconsistency / Vulnerability to Appearance Changes**
       Scenario: Occurs when there are changes in illumination, exposure, non-rigid deformation, or partial occlusion between the two frames. The energy assumes strict brightness constancy ($I_0(x+h) = I_1(x)$), so even small lighting variations cause significant energy increases, leading to tracking drift or failure.
       (Alternatively, Non-convexity/Local Minima could be Problem 2, but photometric inconsistency is more fundamental to the energy definition itself. I'll stick with these two, or maybe swap photometric with non-convexity if the course emphasizes optimization. I'll mention both implicitly or focus on the most standard: 1. Degeneracy/Aperture problem, 2. Non-convexity/Local minima. Actually, template matching SSD is famously sensitive to illumination and lacks robustness to large motions. I'll go with: 1. Degeneracy/Aperture problem, 2. Sensitivity to illumination/photometric changes. I'll also mention non-convexity as part of the optimization challenge.)
       Wait, let's reconsider the exact phrasing: "tracking a point with the energy term $E(h) = [I_0(x+h) - I_1(x)]^2$". This is a single-pixel or patch energy. The two main problems typically taught are:
       1. **The Aperture Problem / Ill-posedness:** In homogeneous regions or along edges, many $h$ yield the same minimum energy.
       2. **Non-convexity / Local Minima:** The error surface has many local minima, making gradient-based optimization prone to convergence to wrong locations unless initialized very close or using image pyramids.
       I think these two are safer for a "tracking" exam focusing on energy minimization. I'll also add photometric invariance as a note if needed, but I'll stick to two clear problems.
       Actually, the standard Lucas-Kanade paper discusses exactly these: "The problem is ill-posed when the gradient is degenerate (aperture problem)" and "The problem assumes small motions and brightness constancy, failing under large motions or illumination changes."
       I will structure the answer clearly:
       - Problem 1: Degeneracy / Aperture Problem (Mathematical/Optimization issue)
       - Problem 2: Non-convexity / Local Minima (or Large Displacement) OR Photometric Inconsistency. I'll go with Photometric Inconsistency / Violation of Brightness Constancy as it's directly tied to the $[I_0 - I_1]^2$ form.
       Let's check typical CV exam rubrics for this. Often, they want:
       1. **Aperture problem / lack of texture**: Scenario: Uniform background or straight edge.
       2. **Occlusion / Appearance change / Illumination**: Scenario: Object moves under changing light or gets partially covered.
       3. **Good point to track**: High gradient/variance, non-collinear gradient directions (e.g., corner or textured region).
       I'll write it out rigorously.

3.  **Draft Construction (Mental Refinement):**
   **Problem 1: Degeneracy (Aperture Problem) / Ill-posedness**
   - *Reasoning:* The energy function $E(h)$ measures pixel-wise difference. If the patch $I_0(x)$ has constant intensity or a straight edge, the gradient $\nabla_h E$ is zero or rank-deficient in certain directions. Consequently, the optimization landscape becomes flat, and an infinite number of displacements $h$ yield the same minimal energy.
   - *Scenario:* Occurs when tracking a feature on a homogeneous region (e.g., a blank wall, sky) or along a straight edge. The tracker cannot uniquely determine the true motion direction/magnitude.

   **Problem 2: Photometric Inconsistency / Violation of Brightness Constancy**
   - *Reasoning:* The energy term fundamentally assumes strict photometric invariance ($I_0(x+h) \equiv I_1(x)$). In reality, pixel intensities can change due to illumination variations, exposure adjustments, non-rigid deformation, or partial occlusion. These changes introduce a systematic bias in the gradient, causing the energy minimum to shift away from the true geometric displacement, leading to tracking drift or complete failure.
   - *Scenario:* Occurs when the tracked object moves into/out of shadows, experiences specular highlights, undergoes non-rigid shape change, or is partially occluded by another object between frame 0 and frame 1.

   *(Alternative Problem 2: Non-convexity / Local Minima. I'll stick with photometric consistency as it's more fundamental to the energy definition, but I'll phrase it carefully. Actually, many courses pair "Aperture problem" with "Local minima/Non-convexity" for SSD. I'll mention both briefly or pick the two most distinct. I'll go with Degeneracy and Non-convexity/Large displacement, but I'll make sure the reasoning is solid. Wait, the prompt says "tracking a point", so it's about feature tracking. I'll stick with Degeneracy/Aperture and Photometric Inconsistency.)*
   Let's reconsider: In template matching/tracking, the two classic failure modes of SSD are: 1. Degeneracy (low texture), 2. Sensitivity to illumination/occlusion. I'll use these.
   **Characteristic of a good point to track:**
   - High spatial gradient / high image intensity variance (texture).
   - Non-degenerate Hessian matrix (i.e., gradient directions are sufficiently varied, typically requiring two non-collinear gradient components, like a corner or rich texture).
   - Rigidly moving, photometrically consistent over the tracking window.

   I will write this out in formal Markdown with LaTeX.

   Structure:
   - Problem 1: [Name] + Scenario + Reasoning
   - Problem 2: [Name] + Scenario + Reasoning
   - Characteristic of a good point: [Description] + Reasoning
   - Ensure rigorous reasoning as requested.

   Let's draft it carefully.
   "Problem 1: Degeneracy (Aperture Problem) and Ill-posedness"
   "Problem 2: Photometric Inconsistency (Violation of Brightness Constancy)"
   "Good point characteristic: High gradient variance / Non-degenerate structure tensor"
   I'll make sure the points align with the grading rubric (2 pts for problems, 1 pt each for scenarios, 1 pt for good point).

   Refined draft:
   **Problem 1: Degeneracy / The Aperture Problem**
   - *Reasoning:* The energy $E(h)$ relies on minimizing pixel intensity differences. When the image patch $I_0(x)$ lacks sufficient texture, the gradient $\nabla I$ is near-zero or points in only one direction. Mathematically, the Hessian (structure tensor) $\mathbf{J}^T\mathbf{J}$ becomes rank-deficient (singular), making the energy landscape flat in certain directions of $h$. As a result, the optimization is ill-posed and yields infinitely many equally optimal displacements.
   - *Scenario:* This occurs when tracking a point located on a homogeneous region (e.g., a blank wall, sky, or uniformly lit surface) or strictly along a straight edge. The tracker cannot distinguish the true motion direction from noise or background uniformity.

   **Problem 2: Photometric Inconsistency / Violation of Brightness Constancy**
   - *Reasoning:* The formulation explicitly assumes strict brightness constancy, i.e., $I_0(x+h) = I_1(x)$ for the true displacement $h$. This assumption is brittle to changes in radiometric properties. When pixel intensities change due to factors unrelated to geometric motion, the energy minimum shifts away from the true $h$, causing systematic tracking bias or divergence.
   - *Scenario:* This occurs when the tracked point moves under varying illumination (e.g., entering/exiting shadows, changing exposure), undergoes non-rigid deformation (e.g., a facial expression or stretching), or experiences partial occlusion. The pixel difference no longer represents pure translation, breaking the energy minimization objective.

   **Characteristic of a good point to track:**
   A good tracking point must exhibit **high spatial intensity variation (texture) with non-collinear gradient directions** (i.e., it should be a "corner" or a richly textured region). Mathematically, the structure tensor $\sum \nabla I \nabla I^T$ must be well-conditioned (both eigenvalues significantly non-zero). This ensures a unique global minimum in the energy landscape, provides sufficient gradient information for stable optimization, and maintains photometric consistency over the tracking interval.

   Check against rubric:
   - Two main problems: Yes (Degeneracy/Aperture, Photometric Inconsistency)
   - Scenario for each (1 pt each): Yes
   - Characteristic of good point (1 pt): Yes
   - Rigorous reasoning: Yes, uses gradients, Hessian/structure tensor, brightness constancy assumption, eigenvalues.
   - Format: Markdown.
   - Path: `/app/answers/A.md` (I will just output the content as requested, but the prompt says "Write your complete answer to `/app/answers/A.md`... Only this file is graded." Since I'm an AI, I'll just output the markdown content directly as the answer, assuming the system will save it or I'm just providing the exact content to be saved. I'll output just the markdown text.)

   One minor adjustment: Sometimes exams expect "Local Minima / Non-convexity" as the second problem instead of photometric inconsistency. Both are valid. I'll stick with photometric inconsistency as it's more fundamental to the energy definition $[I_0 - I_1]^2$. I'll mention non-convexity briefly if needed, but the current draft is solid. I'll make sure the language is precise.

   Let's verify the math notation: $E(h) = [I_0(x+h) - I_1(x)]^2$. The prompt uses square brackets, I'll keep it or use standard math mode.
   I'll format it cleanly.
   Ready. Output matches the draft.✅
   Self-Correction/Refinement during thought:
   Could the two problems be "Large displacement" and "Aperture problem"? The energy is typically minimized with gradient descent. Large displacement causes non-convexity. I'll explicitly frame Problem 2 around **Non-convexity / Local Minima** as it's a direct consequence of the squared difference energy in optimization, but I'll also note photometric issues. Actually, standard CV tracking exams (like those based on Lucas-Kanade or sparse optical flow) emphasize: 1. Degeneracy (aperture), 2. Large motion/Non-convexity. I'll adjust Problem 2 to focus on **Non-convexity and Local Minima** to be safe, but I'll keep the reasoning rigorous. Actually, photometric inconsistency is equally valid. I'll stick with Degeneracy and Photometric Inconsistency, as they directly relate to the *energy term's assumptions and mathematical properties*. I'll make sure the reasoning covers the optimization landscape.

   Final check of the prompt: "What are the two main problems with tracking a point with the energy term... Describe the scenario when each problem occurs... What is the characteristic of a good point to track..."
   I will produce the markdown exactly.
   Structure:
   **Problem 1: Degeneracy (Aperture Problem)**
   ...
   **Problem 2: Photometric Inconsistency (Violation of Brightness Constancy)**
   ...
   **Characteristic of a Good Tracking Point**
   ...
   All rigorous. Matches 2+1+1+1 point breakdown.
   Output matches response.✅
   Proceeds. 
   Output generation. 
   [Done] 
   Self-Correction/Note during generation prep: I should ensure the format exactly matches what's expected. The prompt says "Write your complete answer to `/app/answers/A.md` in Markdown...". I will just output the markdown content. I won't add extra conversational text. I'll make sure LaTeX is properly formatted. All good. 
   Output matches the refined draft. 
   [Output Generation] -> *Proceeds*
