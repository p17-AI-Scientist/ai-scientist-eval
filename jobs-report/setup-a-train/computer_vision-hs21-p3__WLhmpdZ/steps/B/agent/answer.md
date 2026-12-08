# Answer to Question B

Let \(e\) denote the best inlier ratio found so far, i.e. the largest fraction of observations that are inliers to any fitted model. For the current value of \(e\), the probability that one randomly drawn subset of size \(N\) contains at least one outlier is

\[
1-e^N.
\]

Hence, after \(k\) independent random subsets, the probability that every sampled subset contains at least one outlier is

\[
(1-e^N)^k.
\]

From Question A, the maximum integer number of iterations for which this probability is still at least \(p\) is

\[
K(e)=
\left\lfloor
\frac{\log p}{\log(1-e^N)}
\right\rfloor,
\qquad 0<e<1.
\]

As \(e\) increases, \(1-e^N\) increases, so \(\log(1-e^N)\) becomes less negative and \(K(e)\) decreases. Thus, whenever a newly fitted model improves the best inlier ratio \(e\), we can recompute \(K\) online and reduce the remaining number of iterations.

### Adaptive RANSAC algorithm

1. Initialize
   \[
   K=\infty,\qquad e=0,\qquad k=0,
   \]
   and keep the best model \(M^*\) and its inlier count empty/undefined.

2. While \(k<K\), do:
   1. Increment the iteration counter:
      \[
      k \leftarrow k+1.
      \]
   2. Draw a random subset of \(N\) observations. As stated in Question A, sampling may be assumed to be with replacement.
   3. Fit a model \(M\) to this subset.
   4. Classify all observations as inliers or outliers with respect to \(M\), and compute the candidate inlier ratio
      \[
      e_{\text{new}}=
      \frac{\#\{\text{inliers to }M\}}{\#\{\text{all observations}\}}.
      \]
   5. If \(e_{\text{new}}>e\), update the best model and best inlier ratio:
      \[
      M^*\leftarrow M,\qquad e\leftarrow e_{\text{new}}.
      \]
      Then recompute the maximum allowed number of iterations:
      \[
      K\leftarrow
      \left\lfloor
      \frac{\log p}{\log(1-e^N)}
      \right\rfloor.
      \]
      Special cases:
      - If \(e=0\), then every subset contains an outlier with probability \(1\), so \(K=\infty\).
      - If \(e=1\), then every subset is all-inlier with probability \(1\), so for any \(p>0\) the stated condition can hold only for \(K=0\); stop.
   6. If \(e_{\text{new}}\le e\), leave \(e\), \(M^*\), and \(K\) unchanged.

3. Stop when
   \[
   k\ge K
   \]
   or when \(K=0\). Return the best model \(M^*\) found so far.

In short, the algorithm uses the current best inlier ratio \(e\) to estimate how many further RANSAC iterations are justified. When a better model is found, \(e\) increases, \(K\) decreases, and the algorithm may terminate sooner.
