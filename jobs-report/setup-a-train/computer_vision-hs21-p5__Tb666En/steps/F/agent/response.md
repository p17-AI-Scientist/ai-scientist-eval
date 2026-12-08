

The final prediction function $H(x)$ of AdaBoost for a binary classification problem is formed by taking a weighted majority vote of all $M$ weak classifiers. Assuming the training labels are encoded as $y \in \{-1, +1\}$ and each weak classifier outputs predictions $h_m(x) \in \{-1, +1\}$, the final strong classifier is:

$$ H(x) = \text{sign}\left( \sum_{m=1}^M \alpha_m h_m(x) \right) $$

where the sign function is defined as:
$$ \text{sign}(z) = \begin{cases} 1 & \text{if } z \ge 0 \\ -1 & \text{if } z < 0 \end{cases} $$

**Rigorous Reasoning:**
1. **Weighted Summation:** Each weak classifier $h_m(x)$ contributes to the final decision proportionally to its accuracy. The weight $\alpha_m$ is computed during training (typically $\alpha_m = \frac{1}{2}\ln\frac{1-\epsilon_m}{\epsilon_m}$, where $\epsilon_m$ is the weighted error rate of $h_m$). Classifiers with lower error rates obtain larger $\alpha_m$, ensuring they dominate the ensemble.
2. **Aggregation:** The term $\sum_{m=1}^M \alpha_m h_m(x)$ accumulates the votes across all weak learners. A positive sum indicates a majority of weighted votes favor the $+1$ class, while a negative sum favors the $-1$ class.
3. **Sign Mapping:** The $\text{sign}$ function projects the continuous aggregated score back into the discrete label space $\{-1, +1\}$, yielding the final predicted class $\hat{y}$. 
*(Note: If the problem originally uses label encoding $\{0, 1\}$, the decision boundary remains identical, yielding $1$ when $\sum \alpha_m h_m(x) \ge 0$ and $0$ otherwise.)*