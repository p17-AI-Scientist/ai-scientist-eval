To prevent an online appearance model from drifting onto the wrong object, the update must be **conservative, verified, and anchored to stable evidence**. The key danger is a self-training feedback loop: if the model updates from a slightly wrong match, later updates reinforce that error, so the tracker gradually follows background or another object.

Ways to prevent this:

1. **Use a conservative update rule.**  
   Do not replace the model completely at every frame. Instead use a slow exponential update, e.g.
   \[
   \theta_t=(1-\alpha)\theta_{t-1}+\alpha\,\theta_t^{\text{new}},
   \qquad \alpha\ll 1,
   \]
   and only update when the tracker is confident. If confidence is low, keep the old model:
   \[
   \theta_t=\theta_{t-1}.
   \]

2. **Keep a stable reference template.**  
   Maintain an initial or long-term appearance model in addition to the adaptive one. Match against both, or regularize the adaptive model toward the reference:
   \[
   \theta_t=\arg\min_\theta \bigl(\text{match loss}(\theta,I_t)
   +\lambda\|\theta-\theta_{\text{ref}}\|^2\bigr).
   \]
   This prevents gradual drift onto arbitrary background.

3. **Validate updates with confidence and consistency checks.**  
   Update only if the best match has a strong score, a clear margin over competing locations, and agrees with a motion model or predicted location. Reject updates with high residual, ambiguous matches, or sudden appearance changes.

4. **Use robust loss and outlier rejection.**  
   Model appearance with robust statistics or mixtures so that a few corrupted pixels or partial occlusions do not dominate the update. Only update from pixels/regions consistent with the current model.

5. **Use short-term and long-term memories.**  
   A fast short-term model adapts to pose/illumination, while a slow long-term model detects drift. If the short-term model disagrees strongly with the long-term model, stop updating or re-detect the target.

6. **Train discriminatively against the background.**  
   Include negative examples from the surrounding region so the model learns what distinguishes the target from background. This makes it harder for the model to drift onto nearby clutter.

7. **Detect drift and allow rollback/reset.**  
   Monitor the matching score over time. A sudden or sustained drop indicates probable drift or occlusion; then freeze the model, search over multiple hypotheses, or reset to the last reliable snapshot.

In short: update the appearance model slowly, only under high-confidence and motion-consistent matches, while keeping a fixed reference template and negative/background evidence so that the model cannot freely reinforce its own mistakes.
