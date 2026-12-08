The danger is **template drift**: if the online appearance model is updated at every frame, any localization error, occlusion, background pixel, or lighting change can be absorbed into the model. Over time the model may match a nearby background object or an occluder better than the original target.

To prevent this, the appearance model should not be updated blindly. Useful safeguards include:

- **Update only under high confidence.** Accept a new appearance sample only if the tracking score is high and the match is unambiguous, e.g. high normalized correlation, low photometric residual, good feature support, and agreement between multiple cues. Otherwise keep the previous model.
- **Use a conservative learning rate.** Update slowly, e.g.
  \[
  M_{t+1}=(1-\alpha)M_t+\alpha M_t^{\text{obs}},
  \qquad 0<\alpha\ll 1,
  \]
  and possibly decay \(\alpha\) over time. This limits the influence of any single bad frame.
- **Anchor the model to the initial appearance.** Keep a fixed initial template or a slowly changing prior and require the online model to remain close to it, e.g. by adding a regularization term
  \[
  \lambda\,\|M_t-M_0\|^2
  \]
  or by combining a fixed and an adaptive model.
- **Use multiple models or experts.** Maintain several appearance templates with different update rates or feature types and require consensus; if one model drifts, the others can correct it.
- **Include background/negative information.** Train or verify the model against nearby background patches so that an occluder or background object is not accepted as the target.
- **Detect occlusion and outliers.** If the residual or matching score suddenly degrades, suspend updating and rely on motion prediction until the target reappears.
- **Re-detect and verify globally.** Periodically run a detector or global search for the original target and reset the tracker if the adaptive model has drifted too far.
- **Limit the search region and use motion consistency.** Constrain the new location by predicted motion and spatial proximity, so the tracker does not jump to a visually similar but wrong object.

In short, online adaptation should be **gated by confidence, regularized toward a stable prior, and periodically verified or reset**. This prevents positive feedback in which a small tracking error corrupts the appearance model and causes the model to follow the wrong object.
