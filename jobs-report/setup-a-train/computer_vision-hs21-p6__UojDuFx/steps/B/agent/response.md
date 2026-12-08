

To prevent the appearance model from gradually tracking the wrong object—a phenomenon known as **model drift**—the online learning process must be explicitly constrained and validated. The following mechanisms are standard for mitigating this issue:

1. **Confidence-Based Adaptive Updating (Thresholding):**
   Instead of updating the appearance model at every frame unconditionally, restrict updates to frames where the tracking confidence metric (e.g., classifier response score, peak-to-sidelobe ratio of the response map, or matching similarity) exceeds a high threshold. This ensures that only high-quality, unambiguous observations of the true target contribute to the model. Frames with low confidence (indicating potential occlusion, motion blur, or background clutter) are excluded from the update step, preventing incorrect samples from corrupting the appearance representation.

2. **Explicit Negative Sampling (Hard Negatives):**
   Online models (e.g., online SVMs, adaptive feature extractors, or Siamese trackers) tend to drift toward the current tracking region, which inevitably contains background. By actively sampling and training on negative examples—specifically "hard negatives" from the immediate vicinity of the target—the model learns a sharper discriminative boundary. This forces the model to reject background textures and maintain its focus on the true target, counteracting the natural tendency of gradient-based updates to converge toward the current bounding box rather than the object itself.

3. **Model Re-initialization and Template Pooling:**
   Implement a failure detection mechanism: if the tracking confidence falls below a critical threshold for $N$ consecutive frames, trigger a re-initialization. This can be done by discarding the current drifting model and reverting to the appearance model from the first frame, or by maintaining a pool of high-confidence historical templates and reverting to the best-matching one. This "hard reset" prevents the compounding of errors and resets the model to a known good state.

4. **Robust Statistical Estimators:**
   When incorporating new observations into the model's global statistics (e.g., mean, covariance, or prototype vectors), avoid simple exponential moving averages which are sensitive to outliers. Use robust estimators such as median filtering, outlier rejection via Mahalanobis distance, or robust covariance estimation (e.g., Minimum Covariance Determinant). These methods ensure that temporary mismatches or partial occlusions do not significantly skew the learned distribution, maintaining long-term stability against drift.