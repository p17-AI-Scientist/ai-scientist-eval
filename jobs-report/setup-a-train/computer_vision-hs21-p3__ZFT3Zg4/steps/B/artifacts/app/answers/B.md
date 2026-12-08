# Adaptive RANSAC

Let \(M\) be the total number of observations, and let \(e\) be the best inlier ratio found so far.

For a fixed inlier ratio \(e\), the probability that one random subset of size \(N\) consists entirely of inliers is

\[
e^N,
\]

so the probability that it contains at least one outlier is

\[
q(e)=1-e^N.
\]

After \(k\) independently sampled subsets, the probability that every sampled subset contains at least one outlier is

\[
q(e)^k=(1-e^N)^k.
\]

From Question A, the largest integer \(K_{\max}\) such that this probability is still at least \(p\) is

\[
K_{\max}(e)
=
\left\lfloor
\frac{\ln p}{\ln(1-e^N)}
\right\rfloor,
\qquad 0<e<1.
\]

Thus, once the current iteration count satisfies

\[
k>K_{\max}(e),
\]

we have

\[
(1-e^N)^k<p,
\]

so with probability greater than \(1-p\), at least one of the sampled subsets was outlier-free. Equivalently, using the stopping bound

\[
K_{\text{stop}}(e)
=
\left\lceil
\frac{\ln p}{\ln(1-e^N)}
\right\rceil,
\]

one continues while \(k<K_{\text{stop}}(e)\).

Since increasing \(e\) decreases \(1-e^N\), the quantity \(K_{\max}(e)\) is non-increasing as the best inlier ratio improves. Therefore it is safe to recompute \(K_{\max}\) online using the best \(e\) found so far.

## Algorithm

1. Initialize
   \[
   K_{\max}=\infty,\qquad e=0,\qquad k=0,
   \]
   and set \(\text{bestModel}=\varnothing\), \(\text{bestInlierCount}=-1\).

2. While
   \[
   k\le K_{\max}
   \]
   do:

   1. Increment the iteration counter:
      \[
      k\leftarrow k+1.
      \]

   2. Draw a random subset of \(N\) observations uniformly with replacement, and fit a candidate model \(\theta_k\) to this subset.

   3. Compute the inlier set for the candidate model:
      \[
      I_k=\{i:\operatorname{error}(x_i,\theta_k)\le \tau\},
      \]
      where \(\tau\) is the chosen inlier threshold. Let
      \[
      n_k=|I_k|,
      \qquad
      e_k=\frac{n_k}{M}.
      \]

   4. If \(n_k>\text{bestInlierCount}\), update
      \[
      \text{bestModel}\leftarrow\theta_k,
      \qquad
      \text{bestInlierCount}\leftarrow n_k,
      \qquad
      e\leftarrow e_k.
      \]
      Thus \(e\) is always the best inlier ratio found so far.

   5. If \(e>0\), recompute
      \[
      K_{\max}
      =
      \left\lfloor
      \frac{\ln p}{\ln(1-e^N)}
      \right\rfloor.
      \]
      If \(e=1\), then all observations are inliers for the best model, so one may stop immediately, e.g. set \(K_{\max}=0\).

3. Return \(\text{bestModel}\) together with its inlier set.

Equivalently, one may use the continuous stopping bound
\[
K_{\text{stop}}=\left\lceil\frac{\ln p}{\ln(1-e^N)}\right\rceil
\]
and stop when \(k\ge K_{\text{stop}}\). The version above uses the same formula as Question A, where \(K_{\max}\) is the largest iteration count for which the probability of all contaminated samples is still at least \(p\); hence one stops when \(k>K_{\max}\).

For \(e=0\), the expression \(K_{\max}\) is interpreted as \(\infty\), because no positive inlier ratio has yet been found and the required number of iterations is still unknown.
