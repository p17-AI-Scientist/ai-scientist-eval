

### Final Prediction Function

The final strong classifier $H(x)$ in AdaBoost is constructed by combining all $M$ weak classifiers via a weighted majority vote. The final prediction function is given by:

$$
H(x) = \text{sign}\left( \sum_{m=1}^{M} \alpha_m h_m(x) \right)
$$

**Reasoning:**
- $h_m(x) \in \{-1, +1\}$ represents the binary prediction of the $m$-th weak classifier for input $x$.
- $\alpha_m$ is the coefficient (weight) assigned to the $m$-th classifier, which is monotonically increasing with its accuracy. AdaBoost assigns higher weights to classifiers that achieve lower weighted error rates.
- The term $\sum_{m=1}^{M} \alpha_m h_m(x)$ computes the aggregate confidence score for the positive class. If the weighted sum is positive, the accumulated evidence favors the positive label; if negative, it favors the negative label.
- The $\text{sign}(\cdot)$ function discretizes this continuous score back into the binary decision space: $\text{sign}(z) = 1$ if $z \ge 0$, and $-1$ otherwise. 

This weighted aggregation mechanism ensures that more reliable weak learners dominate the final decision, which is the fundamental principle behind AdaBoost's ability to convert a set of weak learners into a highly accurate strong learner.