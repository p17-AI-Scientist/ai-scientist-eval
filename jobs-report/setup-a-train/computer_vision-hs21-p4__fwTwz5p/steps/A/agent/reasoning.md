Here's a thinking process:

1.  **Understand User Input:**
   - **Context:** University "Computer Vision" exam.
   - **Topic:** Stereo / MVS (Multi-View Stereo).
   - **Question A (2 points):** "For stereo, what are the problems when the baseline is too large or too small respectively?"
   - **Submission Format:** Write complete answer to `/app/answers/A.md` in Markdown. Give rigorous reasoning. Only this file is graded.
   - **Constraint:** I cannot run tools, execute code, or write files. I must reply *only* with the exact content of the answer file.

2.  **Analyze the Question:**
   - **Topic:** Stereo vision baseline.
   - **Two parts:** 
     - Problems when baseline is too large.
     - Problems when baseline is too small.
   - **Points:** 2 points total (likely 1 for each, or proportional).
   - **Requirements:** Rigorous reasoning, exam-style answer, Markdown format.

3.  **Brainstorming - Baseline too large:**
   - *Occlusions:* Objects visible in one camera may be completely occluded in the other, making correspondence impossible in those regions.
   - *Appearance change:* Significant viewpoint changes cause drastic changes in illumination, texture, and object appearance (non-Lambertian effects, self-occlusion), breaking photometric consistency assumptions.
   - *Matching ambiguity:* Fewer overlapping textures/features are visible, leading to large unmatchable regions.
   - *Computational/Practical:* Requires larger search range in disparity space, increasing computation and potential for errors.
   - *Geometric:* Epipolar geometry becomes extreme, requiring careful rectification and potentially losing field of view overlap.

4.  **Brainstorming - Baseline too small:**
   - *Disparity precision:* Disparity $d = fB/Z$. Small $B$ means small $d$ for a given depth $Z$. Disparity differences between adjacent depth levels become very small.
   - *Sensitivity to noise:* Pixel-level matching errors (e.g., 1 pixel) translate to huge depth errors when $B$ is small. Depth error $\Delta Z \approx Z^2 \Delta d / (fB)$.
   - *Poor depth resolution:* Inability to resolve fine depth differences, especially at longer ranges.
   - *Degenerate geometry:* Near-planar scene or collinear cameras can lead to ill-conditioned triangulation.

5.  **Structure the Answer:**
   - Introduction/Definition: Briefly define baseline and its role in stereo geometry ($d = fB/Z$).
   - Baseline too large: List problems with reasoning.
   - Baseline too small: List problems with reasoning.
   - Conclusion/Trade-off: Briefly mention the optimal baseline depends on scene scale and required depth accuracy.
   - Use LaTeX/Unicode for math.
   - Keep it concise but rigorous, as expected for a 2-point exam question.

6.  **Draft the Content (Mental Refinement):**
   *(Baseline too large)*
   - **Severe occlusions:** A large baseline creates significant viewpoint disparity, causing parts of the scene visible in one image to be completely hidden in the other. This breaks the completeness assumption and leaves large unmatchable regions.
   - **Photometric/texture inconsistency:** Large viewpoint changes induce non-Lambertian effects, specular highlights, and illumination changes. The assumption of constant brightness/intensity across views is violated, making pixel-wise or block-wise matching unreliable.
   - **Reduced overlapping field of view:** The images may share very little common content, limiting the number of correspondences available for reconstruction.

   *(Baseline too small)*
   - **Low disparity magnitude and sensitivity to noise:** Disparity is given by $d = \frac{fB}{Z}$, where $f$ is focal length, $B$ is baseline, and $Z$ is depth. A small $B$ yields small disparities. Matching errors of even 0.5–1 pixel translate into large depth errors via error propagation: $\Delta Z \approx \frac{Z^2}{fB} \Delta d$. Thus, depth resolution deteriorates rapidly, especially at larger distances.
   - **Ill-conditioned triangulation:** With a small baseline, the epipolar lines are nearly parallel, and the intersection angle between the two rays from the cameras is very small. This leads to numerical instability and poor geometric accuracy in 3D reconstruction.

   *(Trade-off)*
   - In practice, the baseline must be chosen such that $B$ is large enough to produce measurable disparities ($d \gtrsim 2\text{--}4$ pixels) for the target depth range, but small enough to maintain sufficient image overlap and photometric consistency.

7.  **Check against Requirements:**
   - Format: Markdown.
   - Location: `/app/answers/A.md` (I will just output the content as requested, noting the path isn't literally written by me, but the prompt says "Write your complete answer to `/app/answers/A.md`... Reply only with the exact content of the answer file").
   - Rigorous reasoning: Yes, includes mathematical relation $d=fB/Z$, error propagation, occlusion, photometric consistency, geometric conditioning.
   - Points: 2 points, so conciseness is key but must cover both aspects thoroughly.
   - Only the file content should be returned.

   I will structure it clearly with headings or bullet points, use LaTeX math, and ensure it reads like an exam answer.

   Draft:
   In stereo vision, the baseline $B$ (distance between camera centers) directly determines the measurable disparity $d$ via the fundamental relation $d = \frac{fB}{Z}$, where $f$ is the focal length and $Z$ is the scene depth. The choice of $B$ involves a critical trade-off:

   **Baseline too large**
   1. **Severe occlusions:** A large viewpoint shift causes objects or surface patches visible in one image to become completely hidden in the other. This violates the completeness assumption and creates large unmatched regions.
   2. **Photometric and appearance inconsistency:** Large baseline changes induce significant changes in illumination, self-occlusion, and non-Lambertian reflectance (specularities, shadows). These violate the constant brightness/intensity assumption used in most matching algorithms, leading to incorrect correspondences.
   3. **Reduced overlapping field of view:** The two images may share very little common scene content, severely limiting the number of available features for triangulation.

   **Baseline too small**
   1. **Low disparity magnitude and poor depth precision:** Since $d \propto B$, a small baseline yields very small disparities. Matching noise $\Delta d$ (typically $\sim 0.5\text{--}1$ pixel) propagates to depth error as $\Delta Z \approx \frac{Z^2}{fB}\Delta d$. When $B$ is small, $\Delta Z$ becomes prohibitively large, destroying depth resolution, especially at moderate to far ranges.
   2. **Ill-conditioned triangulation geometry:** The triangulation angle between the two rays converging on a point becomes very small. This makes the intersection numerically unstable and amplifies any minor calibration or sub-pixel matching errors, leading to degenerate or noisy 3D points.

   **Conclusion:** An optimal baseline must balance these extremes: it must be large enough to generate disparities exceeding the matching precision threshold ($d \gtrsim 2\text{--}4$ px) for the target depth range, yet small enough to preserve substantial image overlap and photometric consistency across views.

8.  **Final Verification:**
   - Matches exam style? Yes.
   - Covers both "too large" and "too small"? Yes.
   - Rigorous reasoning? Yes, includes equations, error propagation, geometric/photometric assumptions.
   - Markdown format? Yes.
   - Only outputs the file content? Yes.
   - Ready. Output matches draft.✅
   I will produce exactly this text. No extra greetings or explanations. Just the markdown content. All constraints met.✅
   One minor thing: The prompt says "Write your complete answer to `/app/answers/A.md` in Markdown". I will just output the markdown content. The path is just instruction context. I'll output the raw markdown.
   All good.✅
   Proceeds. 
   Output matches the draft. 
   Self-Correction/Refinement during thought: 
   Should I explicitly format it as a single markdown document? Yes.
   Check math formatting: `d = \frac{fB}{Z}` is fine.
   Check rigor: Mentions constant brightness assumption, completeness assumption, error propagation formula, triangulation angle. This is solid for a 2-point question.
   I will output exactly the drafted text.✅
   Output generation. 
   [Done] 
   *Self-Correction/Verification during generation prep*: 
   The prompt says "Only this file is graded." and "Reply only with the exact content of the answer file". I will strictly output just the markdown text. No extra words.
   All set. 
   Output matches response. 
   [Proceeds]
