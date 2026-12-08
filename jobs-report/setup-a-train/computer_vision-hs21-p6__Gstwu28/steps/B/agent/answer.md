**Answer.** Online appearance learning can cause **model drift**: if an update is made when the tracker is slightly misaligned, partially occluded, or includes background, the model starts to treat the wrong pixels as part of the target. The next frame is then matched against this corrupted model, and the error accumulates.

To prevent tracking the wrong object, the appearance model should **not be updated blindly** on every frame. Useful safeguards are:

1. **Conservative updates:** update only when tracking confidence is high, or use a small learning rate:
   \[
   M_t = (1-\alpha)M_{t-1} + \alpha M_{\text{new}},
   \qquad 0<\alpha\ll 1.
   \]
   This limits the influence of any single possibly erroneous observation.

2. **Keep a fixed reference/anchor model:** retain the initial target template or a set of reliable exemplars and require the online model to remain consistent with it. Large divergence from the anchor is a sign of drift; the update can then be rejected or the tracker reinitialized.

3. **Use negative/background examples:** train or update with both target and surrounding background samples, so the model learns what is not the target. This prevents gradual absorption of background into the target model.

4. **Detect occlusion/failure and freeze learning:** if the confidence score drops, the target is occluded, or the motion is inconsistent with the predicted trajectory, stop updating until the target is reliably re-detected.

5. **Validate the update:** update only if the new observation is consistent with the current model and with motion/context predictions. More advanced trackers keep short-term and long-term models, ensembles, or multiple hypotheses and select the most consistent one.

In short, online learning must be **regularized toward the original target and gated by confidence/consistency checks**, rather than allowing unconstrained self-training on every frame. This prevents the model from slowly adapting to background or to a nearby wrong object.
