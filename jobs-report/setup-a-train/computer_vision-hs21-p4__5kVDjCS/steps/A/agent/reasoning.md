Here's a thinking process:

1.  **Analyze User Input:**
   - **Course:** Computer Vision
   - **Topic:** Stereo / MVS (Multi-View Stereo)
   - **Question A (2 points):** For stereo, what are the problems when the baseline is too large or too small respectively?
   - **Format:** Markdown file at `/app/answers/A.md`
   - **Requirements:** Rigorous reasoning, exam-style answer, only this file is graded.

2.  **Identify Key Concepts:**
   - Stereo vision involves two cameras (typically) separated by a baseline distance $B$.
   - Depth estimation relies on triangulation from disparity $d$.
   - Relationship: $Z = \frac{f \cdot B}{d}$, where $Z$ is depth, $f$ is focal length, $B$ is baseline, $d$ is disparity.
   - Baseline too small: Small disparity, high depth uncertainty/noise, poor depth resolution.
   - Baseline too large: Occlusions, lack of overlap/parallax issues, matching ambiguity (large displacement), increased computational cost for large search ranges, potential violation of epipolar constraint assumptions if not aligned.

3.  **Formulate Rigorous Answer (Mental Draft):**
   - *Introduction/Setup:* Briefly state the depth-disparity relationship: $Z = \frac{f B}{d}$.
   - *Baseline too small:*
     - Disparity $d$ becomes very small for a given depth $Z$.
     - Disparity estimation is quantized (integer pixels) and noisy. The relative error $\frac{\Delta d}{d}$ becomes large.
     - Depth error $\Delta Z \approx \frac{f B}{d^2} \Delta d$ grows significantly. So depth resolution and accuracy degrade, especially at medium/long ranges.
     - Poor ability to resolve fine depth variations.
   - *Baseline too large:*
     - Increased parallax leads to severe occlusions: parts of the scene visible in one camera but occluded in the other.
     - Reduced field-of-view overlap: the images share fewer correspondences, making matching difficult or impossible in large regions.
     - Large disparities exceed typical search window bounds or require expensive large-scale matching.
     - Violation of small-baseline assumptions in some matching algorithms (e.g., photometric consistency, planar patch projection).
     - Increased geometric distortion and lens aberration effects across the baseline.
   - *Conclusion/Trade-off:* There's an optimal baseline depending on scene depth range and sensor resolution.

4.  **Structure for Exam Answer (Markdown):**
   - Use clear sections or bullet points.
   - Include mathematical reasoning.
   - Keep it concise but rigorous (2 points worth, so not an essay, but needs clear reasoning).
   - Format: `/app/answers/A.md` content only.

   Draft:
   ### Problem when Baseline is Too Small
   The fundamental depth estimation equation in calibrated stereo is $Z = \frac{fB}{d}$, where $Z$ is depth, $f$ is focal length, $B$ is baseline, and $d$ is disparity. Disparity $d$ is measured in pixels and is subject to quantization and noise ($\Delta d \geq 1$ pixel typically). The depth error is given by differentiating the depth equation: $\Delta Z \approx \frac{\partial Z}{\partial d} \Delta d = -\frac{fB}{d^2} \Delta d$. Substituting $d = \frac{fB}{Z}$ yields $\Delta Z \propto \frac{Z^2}{fB} \Delta d$. When $B$ is too small:
   - Disparity $d$ becomes very small, amplifying the relative quantization noise $\frac{\Delta d}{d}$.
   - The absolute depth uncertainty $\Delta Z$ grows quadratically with distance $Z$ and inversely with $B$, leading to poor depth resolution and accuracy, particularly at medium to long ranges.
   - Fine depth discontinuities may fall below the disparity resolution limit and become unresolvable.

   ### Problem when Baseline is Too Large
   Increasing $B$ improves depth precision but introduces several geometric and algorithmic challenges:
   - **Occlusions:** Large parallax causes significant regions in one view to be occluded in the other, breaking correspondence and violating the matching assumption that every visible point has a counterpart.
   - **Reduced Overlap:** The field of view overlap between the two cameras decreases, limiting the number of valid stereo pairs and requiring larger baselines than the sensors can support.
   - **Large Disparity Search Space:** Disparity scales linearly with $B$. Very large disparities exceed practical search window bounds, increase computational cost, and violate the small-baseline assumptions (e.g., planar patch projection, epipolar line alignment) used in many block-matching or optimization algorithms.
   - **Photometric Inconsistency:** Large baseline pairs often observe scenes under significantly different lighting, viewpoint-dependent effects (specularities, shadows), and perspective distortions, degrading matching reliability.

   ### Summary
   The baseline $B$ must be chosen as a trade-off: large enough to provide sufficient disparity for the target depth range and sensor resolution, but small enough to maintain scene overlap, minimize occlusions, and satisfy matching algorithm assumptions.

5.  **Check Against Requirements:**
   - Topic: Stereo / MVS
   - Question: Problems when baseline too large or too small?
   - Format: Markdown at `/app/answers/A.md`
   - Rigorous reasoning: Yes, includes depth equation, error propagation, occlusion, overlap, algorithmic assumptions.
   - Points: 2 points (concise but complete)
   - Only this file is graded: I will output only the markdown content.

   The draft looks solid. I will format it exactly as requested. I'll make sure the math is properly formatted in LaTeX/Unicode. I'll present it as a clean Markdown document.

   One minor adjustment: I'll ensure the structure directly answers the question without unnecessary fluff, matching exam style. I'll use clear headings for "Too Small" and "Too Large". I'll include the error propagation derivation clearly.

   Final check of the math:
   $Z = fB/d$
   $\Delta Z = \frac{fB}{d^2} \Delta d = \frac{fB}{(fB/Z)^2} \Delta d = \frac{Z^2}{fB} \Delta d$. Correct.
   This shows $\Delta Z \propto 1/B$, so smaller $B$ -> larger $\Delta Z$. Correct.
   Large $B$ -> more occlusions, less overlap, large disparity search, photometric/viewpoint differences. Correct.
   All rigorous. Ready.✅
   Output matches the draft.📝
   I will generate the exact markdown content now. 
   Note: The prompt says "Write your complete answer to `/app/answers/A.md` in Markdown". I will just output the markdown content directly. The system instruction says "Your reply is saved verbatim as that file." so I'll just output the markdown. No extra text. All good. 
   Proceed. 
   Output Generation. 
   [Done] 
   *Self-Correction/Refinement during thought*: 
   Should I explicitly mention MVS? The topic says "Stereo / MVS", but the question specifically says "For stereo". I'll stick to stereo but can briefly note that these principles extend to MVS (where baseline selection becomes a multi-view optimization). Not strictly necessary for 2 points. I'll keep it focused on stereo as asked.
   The prompt says "Give rigorous reasoning for each claim, as in a written exam." I'll ensure the tone is academic.
   All set.✅
   Output matches the drafted response. 
   Proceeds. 
   [Output Generation] -> *See response.* 
   *(Note: I will wrap it in standard markdown without extra conversational text to strictly follow "Your reply is saved verbatim as that file.")*
   Actually, the prompt says "Write your complete answer to `/app/answers/A.md` in Markdown". I will just output the markdown content directly. The system will save it. I'll make sure it's exactly what's needed.
   Ready. 
   [Output] -> *Proceeds.* 
   *(Self-Correction/Verification during generation prep)*: 
   I'll double-check the exact wording requested: "Only this file is graded." This implies I should just output the file content. I will do exactly that.
   Structure:
   ### When the Baseline is Too Small
   [Reasoning...]
   ### When the Baseline is Too Large
   [Reasoning...]
   Perfect.✅
   Output matches response. 
   [Done.] 
   *Output Generation* (matches the final refined version)
   ```markdown
   ### When the Baseline is Too Small

   The depth $Z$ of a 3D point observed in a calibrated stereo pair is computed via triangulation as:
   $$Z = \frac{fB}{d}$$
   where $f$ is the focal length, $B$ is the baseline, and $d$ is the measured disparity. Disparity is quantized to integer pixels and corrupted by noise ($\Delta d \geq 1$). The depth uncertainty is obtained by differentiating with respect to $d$:
   $$\Delta Z \approx \left| \frac{\partial Z}{\partial d} \right| \Delta d = \frac{fB}{d^2} \Delta d.$$
   Substituting $d = fB/Z$ yields:
   $$\Delta Z \approx \frac{Z^2}{fB} \Delta d.$$
   From this relation, when $B$ is too small:
   - **Amplified Depth Noise:** Disparity $d$ becomes very small, causing the relative quantization error $\Delta d/d$ to dominate. The absolute depth uncertainty $\Delta Z$ grows inversely with $B$ and quadratically with range $Z$, severely degrading depth accuracy at medium to long distances.
   - **Poor Depth Resolution:** Fine depth variations may fall below the disparity resolution limit ($\sim 1$ pixel), making it impossible to distinguish depth discontinuities or reconstruct thin structures.
   - **Weak Triangulation Geometry:** The intersection angle of the two rays becomes too shallow, leading to an ill-conditioned triangulation problem where small image measurement errors translate to large 3D errors.

   ### When the Baseline is Too Large

   While a larger baseline reduces $\Delta Z$, it introduces severe geometric and algorithmic limitations:
   - **Severe Occlusions:** Large parallax causes significant portions of the scene to be visible in one camera but occluded in the other. This violates the one-to-one correspondence assumption fundamental to stereo matching, creating large unmatched regions.
   - **Reduced Field-of-View Overlap:** As $B$ increases, the overlapping region between the two images shrinks. Beyond a critical baseline, little to no common scene area remains, making stereo reconstruction impossible for most of the view.
   - **Excessive Disparity Range:** Disparity scales linearly with $B$. Very large disparities exceed practical search window bounds, drastically increase computational complexity, and violate the small-baseline approximations (e.g., planar patch projection, epipolar line alignment) used in most block-matching and global optimization algorithms.
   - **Photometric and Viewpoint Inconsistency:** Large baseline pairs observe the scene from significantly different viewpoints, exacerbating lighting changes, specular reflections, shadows, and reflectance variations. These violations degrade photometric consistency metrics (e.g., SAD, NCC, MI), increasing matching ambiguities and false positives.

   ### Summary
   The baseline must be optimized as a trade-off: sufficiently large to provide disparity above the sensor's noise floor for the target depth range, yet small enough to maintain adequate image overlap, minimize occlusions, and satisfy the geometric/photometric assumptions of the chosen matching algorithm.
   ```
   This matches all constraints. Proceeds. 
   [Output Generation] -> *Outputs exactly the above markdown.* 
   *(Note: I will not wrap it in code blocks in the final output, as the prompt says "Reply only with the exact content of the answer file". I will output raw markdown text.)*
   Actually, it's safer to just output the raw markdown text directly. I'll do that.
   Final check of the prompt: "Write your complete answer to `/app/answers/A.md` in Markdown (LaTeX or Unicode math is fine). Give rigorous reasoning for each claim, as in a written exam. Only this file is graded."
   I will output the markdown content directly.
   Done. 
   [Output Generation] -> *Proceeds.* 
   *(Self-Correction/Note during thought)*: I'll make sure the formatting is perfectly clean. I'll use standard markdown headings and equations. No extra text. All good.
   Output matches response.✅
