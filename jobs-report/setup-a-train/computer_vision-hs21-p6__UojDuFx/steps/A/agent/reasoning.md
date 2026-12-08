Here's a thinking process:

1.  **Analyze User Input:**
   - **Course:** Computer Vision (University Exam)
   - **Topic:** Tracking (20 points total, but only Question A is provided)
   - **Question A (5 points):**
     - What are the two main problems with tracking a point with the energy term $E(h) = [I_0(x+h) - I_1(x)]^2$ (2 pts.)?
     - Describe the scenario when each problem occurs (1 pt each).
     - What is the characteristic of a good point to track (1 pt)?
   - **Format:** Markdown file at `/app/answers/A.md`
   - **Constraints:** Rigorous reasoning, only the file content is graded. Reply only with the exact content.

2.  **Deconstruct Question A:**
   - Energy term: $E(h) = [I_0(x+h) - I_1(x)]^2$
     - This is a standard template matching / Lucas-Kanade / optical flow style energy function for tracking a point $x$ from frame 0 to frame 1 with displacement $h$.
     - $I_0$ is the image at time 0, $I_1$ is the image at time 1.
     - We minimize $E(h)$ to find the best match $h$.
   - Two main problems:
     1. **Aperture Problem / Ambiguity / Flat regions:** If the region around $x$ is flat or has uniform intensity (low gradient), the energy function is flat (has many minima or is constant) along certain directions. Small changes in $h$ along edges/flat regions don't change $I_0(x+h)$ much, leading to ambiguous matches.
     2. **Occlusion / Appearance Change / Non-rigid deformation / Large displacements / Out-of-plane rotation / Illumination changes:** The energy function assumes brightness constancy ($I_0(x+h) = I_1(x)$). If there are appearance changes (lighting, texture change, occlusion, non-rigid motion), the assumption breaks down, and the energy function may have false minima or become unbounded. Also, large displacements violate the small motion assumption.
     - Let's refine to the standard two problems in point tracking with this energy:
       1. **Aperture problem / Lack of texture (flat regions or edges):** The gradient is near zero, making the Hessian matrix singular or ill-conditioned, leading to ambiguous solutions.
       2. **Large displacements / Non-rigid motion / Appearance changes:** The local quadratic approximation or small displacement assumption breaks down. Also, occlusion or significant appearance changes violate the brightness constancy assumption.
     - Actually, in classical tracking/Lucas-Kanade, the two main problems are typically:
       1. **The Aperture Problem / Textureless regions:** Points in flat or uniform regions have ambiguous displacements.
       2. **Large displacements / Non-rigid motion / Occlusion:** The assumption of small motion between frames fails, causing local minima far from the true match.
     - Let's stick to standard CV textbook answers:
       1. **Aperture problem / Lack of distinctive texture:** Occurs when the point is in a region with low image gradient (flat area or along a straight edge). The energy function is constant or has a valley along the edge, making the displacement ambiguous.
       2. **Large displacements / Non-rigid deformation / Occlusion:** Occurs when the object moves significantly between frames, or undergoes appearance changes (lighting, shape change, occlusion). The brightness constancy assumption $I_0(x+h) \approx I_1(x)$ breaks down, leading to incorrect matches or divergence.
     - Wait, the question says "tracking a point with the energy term $E(h) = [I_0(x+h) - I_1(x)]^2$". This is specifically about template matching / local optimization. The two classic problems are:
       1. **Ambiguity due to lack of texture (Aperture problem)**
       2. **Large displacements / Non-linearities / Occlusion / Appearance changes**
     - Let's be precise and rigorous.
     - Problem 1: **Aperture Problem / Ambiguity in textureless regions.** Occurs when the image gradient $\nabla I$ around $x$ is small or has a single dominant direction. The energy function $E(h)$ becomes constant or forms a long valley along certain displacement directions, making it impossible to uniquely determine $h$.
     - Problem 2: **Large displacements / Invalid brightness constancy.** Occurs when the true motion $h$ is large, or when the object undergoes significant appearance changes (illumination, non-rigid deformation, occlusion). The assumption that $I_0(x+h) \approx I_1(x)$ breaks down, causing local minima far from the true solution or making the energy function unbounded/ill-posed.
     - Characteristic of a good point to track: **High image gradient / distinctive texture / high corner response.** A good point has a well-conditioned structure tensor (or Hessian of $E$), meaning it has strong gradients in multiple directions (a "corner" or rich local structure). This ensures a unique, stable minimum.

3.  **Structure the Answer:**
   - State Problem 1, describe scenario (1 pt)
   - State Problem 2, describe scenario (1 pt)
   - State characteristic of good point (1 pt)
   - Provide rigorous reasoning/mathematical explanation for each.
   - Format in Markdown.

   Draft:
   **Problem 1: The Aperture Problem / Ambiguity in Textureless Regions**
   *Scenario & Reasoning:* This occurs when the tracked point lies in a region with low or uniform image intensity (a flat area) or along a straight edge. Mathematically, the gradient $\nabla I$ around $x$ is near zero or has only one dominant orientation. In the quadratic approximation of $E(h)$, the Hessian (or structure tensor) $J = \nabla I \nabla I^T$ becomes singular or ill-conditioned. Consequently, $E(h)$ remains nearly constant along directions perpendicular to the edge (or everywhere in flat regions), producing a long valley of minima. This makes the displacement $h$ ambiguous and unstable.

   **Problem 2: Large Displacements and Appearance Changes (Breakdown of Brightness Constancy)**
   *Scenario & Reasoning:* This occurs when the true motion between frames is large, or when the point undergoes non-rigid deformation, occlusion, or significant illumination changes. The energy function implicitly assumes strict brightness constancy ($I_0(x+h) = I_1(x)$) and small motion. When these assumptions fail, $E(h)$ develops false local minima far from the true displacement, or the function becomes unbounded. Optimization based on local derivatives (e.g., Lucas-Kanade) will converge to an incorrect match or diverge entirely.

   **Characteristic of a Good Point to Track:**
   A good point to track must exhibit **rich, multi-directional texture (a "corner" or high-gradient region)**. Mathematically, this means the structure tensor $S = \sum (\nabla I)(\nabla I)^T$ over a local window has two large eigenvalues (or a well-conditioned Hessian of $E$). This guarantees that $E(h)$ has a sharp, unique minimum in all directions, making the displacement estimate stable and robust to noise.

4.  **Check against constraints:**
   - 2 pts for two main problems
   - 1 pt each for scenario
   - 1 pt for characteristic
   - Total 5 pts
   - Format: Markdown
   - Rigorous reasoning
   - Only the file content
   - Matches standard CV curriculum (Szeliski, Forsyth & Ponce, etc.)
   - The energy function given is a direct pixel-wise squared difference. In practice, it's minimized over a window, but the question implies local point tracking. The analysis holds.
   - I'll make sure the formatting matches exactly what's requested. I'll output just the markdown content.

   One minor adjustment: Make sure the mathematical notation is precise. Use $\nabla I$, structure tensor, eigenvalues, etc.
   The question says "tracking a point with the energy term $E(h) = [I_0(x+h) - I_1(x)]^2$". This is actually the error for a single pixel, but usually tracking uses a window sum: $E(h) = \sum_{u \in \mathcal{W}} [I_0(x+u+h) - I_1(x+u)]^2$. However, even for a single pixel, the aperture problem applies. I'll mention the local window implicitly or explicitly, as is standard. I'll stick to the single-pixel interpretation but note the gradient/structure tensor over a neighborhood is what's used in practice, or just analyze the energy surface directly.
   Actually, for a single pixel, if $\nabla I = 0$, $E$ is constant. If $\nabla I \neq 0$, $E$ is a 1D valley along edges. So aperture problem is still valid.
   I'll phrase it carefully.

   Let's draft it out carefully.
   Structure:
   - Problem 1: ...
   - Scenario: ...
   - Problem 2: ...
   - Scenario: ...
   - Good point characteristic: ...
   All with rigorous reasoning.

   Check points distribution: 2 pts for identifying two problems, 1 pt each for scenario, 1 pt for characteristic. Total 5.
   I will write it concisely but rigorously.

   Draft:
   **Problem 1: Ambiguity due to the Aperture Problem (Lack of Texture)**
   *Scenario:* This occurs when the tracked point resides in a region of low or uniform image intensity (a flat surface) or along a straight, uniform edge. 
   *Reasoning:* The energy function measures intensity mismatch. If the local image gradient $\nabla I(x)$ is zero or confined to a single direction, the function $E(h)$ remains nearly constant along displacement directions perpendicular to the gradient (or everywhere in flat regions). This creates a long, flat valley of minima in the energy landscape, making the displacement $h$ fundamentally ambiguous and highly sensitive to noise.

   **Problem 2: Large Displacements and Appearance Changes (Breakdown of Brightness Constancy)**
   *Scenario:* This occurs when the object moves significantly between frames, undergoes non-rigid deformation, experiences occlusion, or suffers from illumination changes.
   *Reasoning:* The energy term implicitly assumes strict brightness constancy ($I_0(x+h) \approx I_1(x)$) and typically relies on a local linearization (small-motion assumption). When true motion is large or appearance changes occur, the assumption $I_0(x+h) = I_1(x)$ no longer holds. Consequently, $E(h)$ develops spurious local minima far from the true displacement, or the energy surface becomes unbounded, causing gradient-based optimizers to converge to incorrect matches or diverge.

   **Characteristic of a Good Point to Track**
   A good point must exhibit **strong, multi-directional intensity variation (a "corner" or rich local structure)**. Mathematically, this means the structure tensor $S = \sum_{u \in \mathcal{W}} \nabla I(u) \nabla I(u)^\top$ (or the Hessian of $E$ with respect to $h$) has two large, comparable eigenvalues and a high condition number. This guarantees that $E(h)$ has a sharp, unique, and well-conditioned minimum, ensuring stable and robust displacement estimation.

   This covers everything rigorously. Matches standard CV exam expectations. I will output exactly this markdown. No extra text. Format as requested.
   One thing: The prompt says "Only this file is graded." and "Reply only with the exact content of the answer file". I will output just the markdown text.
   I'll ensure LaTeX formatting is consistent.
   Ready.✅
   Output matches draft.✅
   Proceeds. 
   Self-Correction/Refinement during thought: 
   Should I explicitly mention the Hessian of E? Yes, it's good for rigor. The Hessian of E w.r.t h is approximately $2 (\nabla I \nabla I^T)$. Its eigenvalues determine stability. I'll keep it concise.
   The question says "tracking a point with the energy term...". I'll stick to the analysis.
   All good. Output matches. 
   Generating. 
   [Output Generation] -> *Proceeds*
   *(Self-Correction/Verification during drafting)*: 
   Check point distribution: 2 pts for two problems, 1 pt each scenario, 1 pt characteristic. My answer clearly separates them.
   Mathematical rigor: Uses gradient, structure tensor, eigenvalues, energy landscape properties. Matches university level.
   Format: Markdown.
   Constraint: "Reply only with the exact content of the answer file". I will output just the markdown content without any conversational filler.
   All set. 
   Output matches the draft.✅
   [Final Check of the Prompt]: "Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
   I will output the markdown content directly.
   Done. 
   Output Generation. 
   *(Proceeds)*
