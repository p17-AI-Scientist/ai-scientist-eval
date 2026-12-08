# Adaptive RANSAC

Let \(M\) be the total number of observations and \(N\) the minimal subset size. Suppose the best inlier ratio found so far is \(e\). For one random subset of size \(N\), drawn as in Question A,

\[
\Pr(\text{subset contains at least one outlier})=1-e^N.
\]

Thus after \(K\) independent subsets,

\[
\Pr(\text{every sampled subset contains an outlier})=(1-e^N)^K.
\]

By Question A, the largest \(K\) such that this probability is at least \(p\) is

\[
K(e)=\left\lfloor \frac{\log p}{\log(1-e^N)} \right\rfloor .
\]

Since \(0<1-e^N<1\), increasing \(e\) decreases \(K(e)\). Therefore, whenever a better inlier ratio is found, \(K\) can be reduced and the algorithm can stop earlier.

The adaptive RANSAC algorithm is:

1. Initialize
   \[
   K=\infty,\qquad e=0,\qquad k=0,
   \]
   and keep the best model found so far, initially none.

2. While \(k<K\), repeat:

   1. Increment the iteration counter:
      \[
      k\leftarrow k+1.
      \]

   2. Draw a random subset of \(N\) observations. As specified in Question A, use sampling with replacement.

   3. Fit the model to this subset. If the fit is degenerate, discard it and continue.

   4. Count the inliers of the fitted model and compute the new inlier ratio
      \[
      e_{\text{new}}
      =
      \frac{\#\text{inliers}}{M}.
      \]

   5. If \(e_{\text{new}}>e\), update the best inlier ratio and the best model:
      \[
      e\leftarrow e_{\text{new}}.
      \]
      Then recompute the maximum iteration count:
      \[
      K=
      \left\lfloor
      \frac{\log p}{\log(1-e^N)}
      \right\rfloor .
      \]
      If \(e=1\), set \(K=0\) and stop, since the model already explains all observations.

   6. Continue while \(k<K\).

3. Return the best model found, i.e. the model with the largest inlier ratio.

Justification: at any point, using the best inlier ratio \(e\) found so far, the probability that all of the first \(K\) random subsets contain at least one outlier is at least \(p\) exactly when

\[
(1-e^N)^K\ge p,
\]

which gives the displayed formula for \(K(e)\). The adaptive update replaces the unknown true inlier ratio by the best observed value, so \(K\) is recomputed online and the algorithm stops as soon as the current iteration count reaches this bound.
