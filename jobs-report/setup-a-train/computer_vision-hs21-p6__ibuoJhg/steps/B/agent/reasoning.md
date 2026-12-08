The user wants me to answer Question B from a university "Computer Vision" exam on Tracking.

**Question B:**
- Context: Tracking an object that might change appearance (online appearance learning).
- Problem: Drift (tracking the wrong object/background due to gradual model update).
- Goal: Prevent the model from tracking the wrong object.
- Format: Markdown file `/app/answers/B.md`.
- Requirements: Rigorous reasoning, exact content only.

**Analysis:**
The core issue is "model drift" or "update corruption" in appearance models (e.g., in Mean Shift, MIL trackers, KCF, or deep learning trackers with background subtraction).
When learning online (e.g., updating the target template with the new frame's patch), if the tracker drifts slightly, the new sample contains incorrect appearance (background or partial occlusion). If this incorrect sample is used to update the model (positive sample), the model adapts to the drift. This leads to a compounding error loop.

**Strategies to prevent this:**
1. **Thresholding on response/confidence:** Only update the model if the matching response score (e.g., correlation peak, histogram overlap) is above a certain threshold. If the score is low, it indicates a bad match, so don't update.
2. **Learning Rate / Memory / Forgetting Factor:** Use a weighted average for updates where the learning rate is small or decays. Or keep a fixed memory of past samples (background subtraction) so that one bad sample doesn't dominate.
3. **Re-detection / Recovery mechanism:** Compare the current track with a re-detection step (e.g., sliding window search, deep detector). If the distance between the tracked location and the re-detected location is too large, reset the tracker to the re-detected location.
4. **Sample Selection / Quality Control:** Ensure the patch used for updating is of high quality. For example, use the response map to crop a high-confidence sub-region rather than the whole bounding box, or filter out occluded/blurry patches.
5. **Negative Samples:** Include background samples in the model update to prevent the model from overfitting to the drift.

**Structure of the answer:**
- Acknowledge the problem: Model drift caused by the "feedback loop" where incorrect predictions update the appearance model.
- List specific mechanisms to prevent this.
- Explain *why* they work (rigorous reasoning).

**Drafting the content:**
1. **Confidence Thresholding:** The tracker computes a matching score (response). If the peak response is below a threshold, it indicates the current patch is not a reliable match for the target. In this state, the model update should be suspended.
2. **Re-detection / Recovery:** Periodically (or every frame), run a global search (re-detection) over a large area. If the current track's confidence drops, switch to the location found by the re-detector. This resets the drift.
3. **Sample Filtering / Quality Metrics:** When updating, ensure the patch is not occluded or blurry. Use metrics like sharpness or entropy to validate the training sample.
4. **Forgetting Factor / Learning Rate:** Use a small learning rate or a fixed set of historical positive samples so that one erroneous update does not drastically shift the model.

**Refining for the "Rigorous Reasoning" requirement:**
- The drift happens because the update rule $M_{t+1} = (1-\alpha)M_t + \alpha P_{t+1}$ incorporates $P_{t+1}$. If $P_{t+1}$ corresponds to the background (drift), the model adapts to the background.
- To stop this, we need to ensure $P_{t+1}$ is a true positive sample.
- Mechanism 1: The response map $R(x)$ indicates match quality. Use $R_{max} > \tau$ to gate updates.
- Mechanism 2: Global consistency check. $|x_{track} - x_{re-detect}| < \delta$.
- Mechanism 3: Model stability. Use a "background" set or fixed-length memory to maintain a prior.

Let's select the strongest, most standard computer vision answers for this specific question. Usually, "Re-detection" and "Response Thresholding" are the expected key points.

**Detailed Plan for `/app/answers/B.md`:**
- **Introduction**: Briefly state the cause of the problem (positive feedback loop of drift).
- **Solution 1: Response Thresholding**. Explain that the appearance update should only occur when the matching confidence (e.g., peak of correlation map or histogram overlap) exceeds a threshold. Reasoning: This filters out samples that do not resemble the target template.
- **Solution 2: Re-detection / Recovery Mechanism**. Explain using a global search (e.g., sliding window) periodically. If the local tracker fails (low confidence), the global detector resets the state. Reasoning: This breaks the feedback loop by providing an independent source of truth.
- **Solution 3: Model Stability (Learning Rate/Memory)**. Use a fixed memory size for the appearance model or a low learning rate. Reasoning: This prevents the model from quickly forgetting the initial appearance in favor of the drift.
- **Solution 4: Sample Quality Check**. Exclude occluded patches (e.g., based on gradient magnitude or entropy) from the update set.

I will write this in a structured, academic format.

**Constraint Checklist & Confidence Score:**
1. Answer question B? Yes.
2. File path `/app/answers/B.md`? Yes.
3. Markdown format? Yes.
4. Rigorous reasoning? Yes.
5. Only file content? Yes.

Confidence Score: 5/5

**Mental Sandbox Simulation:**
*Input:* Question B.
*Output:* A markdown file explaining thresholding, re-detection, and model stability.
*Reasoning check:* Does thresholding prevent tracking the wrong object? Yes, if the object is lost, the score drops, and the model stops adapting to the background. Does re-detection help? Yes, it resets the position. Does model stability help? Yes, prevents rapid overfitting to noise.
*Formatting:* Use LaTeX for math if applicable (e.g., thresholds, vectors).

Let's refine the "Sample Quality" point. In MIL (Multiple Instance Learning) trackers, they explicitly handle background regions. In correlation filters, they crop the high-response region. I'll stick to the general concepts of confidence gating and re-detection as they are the most fundamental answers to "how to prevent tracking the wrong object when learning online".

One more thing: "What is the characteristic of a good point to track" was the last part of A, but B is self-contained.

Final check on the prompt: "Only this file is graded." "Write your complete answer to `/app/answers/B.md`".

Okay, I will generate the markdown content now.

**Content of B.md:**
1.  **Response Thresholding**: $S(x^*)
