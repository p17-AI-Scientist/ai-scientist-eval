

```markdown
## Final Prediction Function in AdaBoost

In the AdaBoost ensemble learning algorithm for binary classification, the final prediction function $H(x)$ after $M$ iterations is constructed as a weighted linear combination of all the weak classifiers, followed by a sign operation to yield a discrete class label. The function is defined as:

$$
H(x) = \text{sgn}\left( \sum_{m=1}^{M} \alpha_m h_m(x) \right)
$$

**Explanation of Components:**
\begin{itemize}
    \item $h_m(x)$ is the prediction of the $m$-th weak classifier for the input sample $x$, typically mapping to $\{-1, +1\}$.
    \item $\alpha_m$ is the weight assigned to the $m$-th classifier, reflecting its accuracy or confidence. It is computed during the training iterations based on the weighted classification error of the weak learner.
    \item $\sum_{m=1}^{M} \alpha_m h_m(x)$ aggregates the votes from all weak learners, where more accurate classifiers (higher $\alpha_m$) exert greater influence on the final decision.
    \item $\text{sgn}(\cdot)$ is the sign function, which outputs $+1$ if the sum is positive and $-1$ if the sum is negative, thereby producing the final binary prediction.
\end{itemize}

This weighted voting mechanism ensures that the strong classifier $H(x)$ leverages the collective strength of all weak learners while mitigating the impact of less reliable ones.
```